"""Collect every public Steam user review for an app, then reconcile the counts from the corpus.

Standard library only. Run with Python 3.9 or newer:

    python3 -I steam_reviews.py collect <appid> <outdir> [--store-language english]
    python3 -I steam_reviews.py summarize <outdir> [--store-language english]
    python3 -I steam_reviews.py cards <appid> <outdir> [--language english] [--limit 8]

`collect` makes one pass with every language and purchase type, so language, year and playtime
splits come from one deduplicated corpus. Purchase splits come from separate filtered summaries,
because the per-review `steam_purchase` flag cannot make them. A long run saves `partial.json` in
<outdir> as it goes; run the same command again after a failure and it resumes from there.
"""
import argparse
import collections
import datetime
import json
import statistics
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ENDPOINT = 'https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/?input_json='
# The endpoint reads `languages` (an array). A singular `language` key is ignored silently.
BASE_INPUT = {'filter': 1, 'languages': ['all'], 'review_type': 0, 'purchase_type': 1,
              'num_per_page': 100, 'filter_offtopic_activity': 0}
SMALL_SAMPLE = 50


def http_get(url, timeout=60):
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return json.load(response)


def call(params, fetch, retries, sleep, log):
    url = ENDPOINT + urllib.parse.quote(json.dumps(params))
    for attempt in range(retries):
        try:
            return fetch(url)['response']
        except Exception as error:  # network resets and truncated bodies are common on long runs
            log.append(f'attempt {attempt + 1}: {type(error).__name__}')
            sleep(min(60, 3 * (attempt + 1)))
    raise RuntimeError(f'gave up after {retries} attempts; resume from cursor {params["cursor"]!r}')


def purchase_filters(appid, fetch, retries, sleep, log, store_language):
    """Steam-purchase subtotals from the endpoint's own filter.

    `purchase_type` 3 (also the default) counts reviewers who bought on Steam, 2 counts every other
    licence (keys, gifts, free-to-play licences) and 1 counts all. The per-review `steam_purchase`
    flag is true for every review of a free-to-play game, so it cannot make this split.
    """
    out = {}
    for name, ptype, languages in (('steam_all_languages', 3, ['all']), ('not_steam_all_languages', 2, ['all']),
                                   ('steam_store_language', 3, [store_language]),
                                   ('every_purchase_store_language', 1, [store_language])):
        params = {**BASE_INPUT, 'appid': int(appid), 'purchase_type': ptype, 'languages': languages,
                  'num_per_page': 0, 'cursor': '*'}
        summary = call(params, fetch, retries, sleep, log).get('query_summary') or {}
        out[name] = {'reviews': summary.get('total_reviews'), 'positive': summary.get('total_positive'),
                     'languages': languages, 'purchase_type': ptype}
    return out


def collect(appid, fetch=http_get, retries=12, sleep=time.sleep, pause=1.2, cursor='*', store_language='english',
            checkpoint=None, checkpoint_every=25):
    """Page through every review. Returns (meta, reviews). Stops on an empty page or a repeated cursor.

    With `checkpoint` (a path), progress is saved every `checkpoint_every` pages and when a page
    or the purchase totals fail, and an existing checkpoint is resumed instead of starting again. A checkpoint from
    another app is refused, so two games' reviews never end up in one corpus.
    """
    params = {**BASE_INPUT, 'appid': int(appid)}
    seen, log = {}, []
    summary, pages, stop, resumed_from = None, 0, 'unknown', None
    checkpoint = Path(checkpoint) if checkpoint else None
    if checkpoint and checkpoint.exists():
        saved = json.loads(checkpoint.read_text())
        if saved.get('appid') != int(appid):
            raise ValueError(f'{checkpoint} belongs to app {saved.get("appid")}, not {appid}; '
                             'use another output folder, or remove the file to start again')
        cursor = resumed_from = saved['cursor']
        seen, pages, summary, log = saved['reviews'], saved['pages'], saved['query_summary'], saved['retries']
    cursors = {cursor}

    def save():
        if checkpoint:
            # Write then rename, so a run killed mid-save keeps the previous checkpoint intact.
            tmp = checkpoint.with_suffix('.tmp')
            tmp.write_text(json.dumps({'appid': int(appid), 'cursor': cursor, 'pages': pages, 'query_summary': summary,
                                       'retries': log, 'reviews': seen}))
            tmp.replace(checkpoint)
    while True:
        try:
            response = call({**params, 'cursor': cursor}, fetch, retries, sleep, log)
        except RuntimeError:
            save()
            raise
        pages += 1
        if summary is None:
            summary = response.get('query_summary')
        batch = response.get('reviews') or []
        if not batch:
            stop = 'empty page'
            break
        for review in batch:
            seen[review['recommendationid']] = review
        nxt = response.get('cursor')
        if not nxt or nxt in cursors:
            stop = 'repeated cursor'
            break
        cursors.add(nxt)
        cursor = nxt
        if pages % checkpoint_every == 0:
            save()
        sleep(pause)
    try:
        filters = purchase_filters(appid, fetch, retries, sleep, log, store_language)
    except RuntimeError as error:
        save()
        again = 'run the same command again to finish' if checkpoint else 'nothing was saved without a checkpoint'
        raise RuntimeError(f'every page was read but the purchase totals failed; {again}') from error
    meta = {
        'appid': int(appid),
        'snapshot_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'input': {k: v for k, v in params.items() if k != 'appid'},
        'query_summary': summary,
        'pages': pages,
        'unique_reviews': len(seen),
        'stop_reason': stop,
        'resumed_from': resumed_from,
        'purchase_filters': filters,
        'retries': log,
    }
    return meta, list(seen.values())


def pct(positive, total):
    return round(100 * positive / total, 1) if total else None


def tally(reviews):
    return {'reviews': len(reviews), 'positive': sum(r['voted_up'] for r in reviews),
            'percent_positive': pct(sum(r['voted_up'] for r in reviews), len(reviews))}


def from_filter(entry):
    if not entry or entry.get('reviews') is None:
        return None
    return {'reviews': entry['reviews'], 'positive': entry['positive'],
            'percent_positive': pct(entry['positive'], entry['reviews'])}


def summarize(meta, reviews, store_language='english'):
    flagged = [r for r in reviews if r.get('steam_purchase')]
    filters = meta.get('purchase_filters') or {}
    languages = collections.Counter(r['language'] for r in reviews)
    years = collections.defaultdict(list)
    for review in reviews:
        year = datetime.datetime.fromtimestamp(review['timestamp_created'], datetime.timezone.utc).year
        years[year].append(review)
    # Steam omits playtime_at_review on some reviews (seen on large live-service games).
    hours = {label: [r['author']['playtime_at_review'] / 60 for r in reviews
                     if r['voted_up'] is up and r.get('author', {}).get('playtime_at_review') is not None]
             for label, up in (('positive', True), ('negative', False))}
    reported = (meta.get('query_summary') or {}).get('total_reviews')
    return {
        'appid': meta['appid'],
        'snapshot_utc': meta['snapshot_utc'],
        # Cite the corpus with this line; raw downloads and their folders are temporary.
        'provenance': f"steam_reviews.py collect {meta['appid']}, snapshot {meta['snapshot_utc']}",
        'collection': {'unique_reviews': len(reviews), 'reported_total': reported,
                       'coverage_percent': pct(len(reviews), reported), 'stop_reason': meta['stop_reason'],
                       'pages': meta['pages'], 'retries': len(meta['retries'])},
        'all_reviews': tally(reviews),
        # Purchase splits come from the endpoint's filter; the per-review flag is kept only as a cross-check.
        'steam_purchases': from_filter(filters.get('steam_all_languages')),
        'not_steam_purchases': from_filter(filters.get('not_steam_all_languages')),
        'store_language': {'language': store_language,
                           'steam_purchases': from_filter(filters.get('steam_store_language')),
                           'every_purchase_type': tally([r for r in reviews if r['language'] == store_language])},
        'steam_purchase_flag': {**tally(flagged), 'received_for_free': sum(bool(r.get('received_for_free')) for r in reviews)},
        'flag_disagrees_with_filter': bool(filters.get('steam_all_languages'))
        and abs(len(flagged) - (filters['steam_all_languages']['reviews'] or 0)) > max(5, 0.02 * len(reviews)),
        'by_language': {lang: tally([r for r in reviews if r['language'] == lang])
                        for lang, _ in languages.most_common(8)},
        'by_year': {str(y): tally(rs) for y, rs in sorted(years.items())},
        'median_hours_at_review': {k: round(statistics.median(v), 1) if v else None for k, v in hours.items()},
    }


def render(summary):
    def row(label, t, source):
        if t is None:
            return f'| {label} | not collected | | | {source} |'
        share = 'counts only' if t['reviews'] < SMALL_SAMPLE else f"{t['percent_positive']}%"
        return f"| {label} | {t['reviews']:,} | {t['positive']:,} | {share} | {source} |"
    c = summary['collection']
    lang = summary['store_language']
    name = lang['language']
    lines = [
        f"Snapshot {summary['snapshot_utc']}: {c['unique_reviews']:,} unique reviews of {c['reported_total']} "
        f"reported ({c['coverage_percent']}%), stop: {c['stop_reason']}, pages {c['pages']}, retries {c['retries']}.",
        f"Cite as: {summary['provenance']} (never a local folder path).",
        '', '| scope | reviews | positive | share | source |', '|---|---|---|---|---|',
        row('All reviews, all languages', summary['all_reviews'], 'corpus'),
        row('Bought on Steam, all languages', summary['steam_purchases'], 'purchase_type 3'),
        row('Other licences (keys, gifts, free-to-play)', summary['not_steam_purchases'], 'purchase_type 2'),
        row(f'{name}, bought on Steam', lang['steam_purchases'], 'purchase_type 3'),
        row(f'{name}, every purchase type', lang['every_purchase_type'], 'corpus'),
        '',
        'Compare the store page with the row that matches its scope: the store can show the visitor-language '
        'figure, and for some games that counts every purchase type.',
    ]
    if summary['flag_disagrees_with_filter']:
        lines.append('The per-review steam_purchase flag disagrees with the purchase filter (typical of '
                     'free-to-play games, where every review carries the flag). Use the filter rows.')
    lines.append('Languages: ' + ', '.join(f"{k} {v['reviews']} ({v['percent_positive']}%)"
                                          for k, v in summary['by_language'].items()))
    lines.append('By year: ' + ', '.join(f"{y} {v['reviews']} ({v['percent_positive']}%)"
                                         for y, v in summary['by_year'].items()))
    return '\n'.join(lines)


def cards(appid, reviews, language='english', limit=8):
    """Most recent substantive cards per sentiment, with the public URL that cites each one."""
    pool = sorted((r for r in reviews if r['language'] == language), key=lambda r: -r['timestamp_created'])
    out = []

    def hours(review):  # Steam omits playtime_at_review on some reviews
        minutes = review['author'].get('playtime_at_review')
        return None if minutes is None else round(minutes / 60, 1)
    for up in (True, False):
        picked = [r for r in pool if r['voted_up'] is up and len(r['review'].split()) >= 8][:limit]
        # The purchase fields let a reader state the cards' scope; on a free-to-play game every
        # review carries steam_purchase, so the flag cannot narrow cards to buyers there.
        out += [{'sentiment': 'positive' if up else 'negative', 'recommendationid': r['recommendationid'],
                 'steam_purchase': bool(r.get('steam_purchase')), 'received_for_free': bool(r.get('received_for_free')),
                 'hours_at_review': hours(r),
                 'url': f"https://steamcommunity.com/profiles/{r['author']['steamid']}/recommended/{appid}/",
                 'text': r['review'][:420]} for r in picked]
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('collect'); p.add_argument('appid'); p.add_argument('outdir')
    p.add_argument('--store-language', default='english')
    p = sub.add_parser('summarize'); p.add_argument('outdir'); p.add_argument('--store-language', default='english')
    p = sub.add_parser('cards'); p.add_argument('appid'); p.add_argument('outdir')
    p.add_argument('--language', default='english'); p.add_argument('--limit', type=int, default=8)
    args = parser.parse_args(argv)
    out = Path(args.outdir)
    if args.command == 'collect':
        out.mkdir(parents=True, exist_ok=True)
        partial = out / 'partial.json'
        meta, reviews = collect(args.appid, store_language=args.store_language, checkpoint=partial)
        (out / 'reviews.json').write_text(json.dumps(reviews))
        (out / 'collection.json').write_text(json.dumps(meta, indent=1))
        partial.unlink(missing_ok=True)
        print(json.dumps({k: meta[k] for k in ('unique_reviews', 'stop_reason', 'pages')}))
        return 0
    meta = json.loads((out / 'collection.json').read_text())
    reviews = json.loads((out / 'reviews.json').read_text())
    if args.command == 'summarize':
        summary = summarize(meta, reviews, args.store_language)
        (out / 'summary.json').write_text(json.dumps(summary, indent=1))
        print(render(summary))
    else:
        if meta['appid'] != int(args.appid):  # the cards' links are built from the app id
            raise ValueError(f'{out} holds reviews of app {meta["appid"]}, not {args.appid}')
        print(json.dumps(cards(args.appid, reviews, args.language, args.limit), indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())

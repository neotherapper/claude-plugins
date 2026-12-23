"""Offline tests for game-research's Steam review collector (no network)."""
import json
import sys
import unittest
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                       / 'plugins' / 'game-development' / 'skills' / 'game-research' / 'scripts'))
import steam_reviews as sr  # noqa: E402


def review(rid, lang='english', up=True, steam=True, ts=1_700_000_000, hours=2, free=False, words=10):
    return {'recommendationid': str(rid), 'language': lang, 'voted_up': up, 'steam_purchase': steam,
            'received_for_free': free, 'timestamp_created': ts, 'review': ' '.join(['word'] * words),
            'author': {'steamid': f'7656{rid}', 'playtime_at_review': hours * 60}}


class FakeSteam:
    """Serves pages keyed by cursor and records every input_json it receives."""

    def __init__(self, pages, failures=0, summaries=None):
        self.pages, self.failures, self.inputs = pages, failures, []
        self.summaries = summaries or {}

    def __call__(self, url):
        params = json.loads(urllib.parse.unquote(url.split('input_json=', 1)[1]))
        self.inputs.append(params)
        if self.failures:
            self.failures -= 1
            raise ConnectionResetError('reset')
        if params['num_per_page'] == 0:  # a purchase-filter summary request
            key = (params['purchase_type'], params['languages'][0])
            total, positive = self.summaries.get(key, (0, 0))
            return {'response': {'query_summary': {'total_reviews': total, 'total_positive': positive}}}
        return {'response': self.pages[params['cursor']]}


def run(fake, **kw):
    return sr.collect(42, fetch=fake, sleep=lambda s: None, **kw)


class Collect(unittest.TestCase):
    def test_pages_to_empty_page_and_dedupes(self):
        fake = FakeSteam({
            '*': {'query_summary': {'total_reviews': 3}, 'reviews': [review(1), review(2)], 'cursor': 'B'},
            'B': {'reviews': [review(2), review(3)], 'cursor': 'C'},
            'C': {'reviews': [], 'cursor': 'C'},
        })
        meta, reviews = run(fake)
        self.assertEqual(meta['unique_reviews'], 3)
        self.assertEqual(meta['stop_reason'], 'empty page')
        self.assertEqual(meta['query_summary'], {'total_reviews': 3})
        self.assertEqual(sorted(r['recommendationid'] for r in reviews), ['1', '2', '3'])

    def test_stops_on_repeated_cursor(self):
        fake = FakeSteam({'*': {'reviews': [review(1)], 'cursor': 'A'},
                          'A': {'reviews': [review(2)], 'cursor': 'A'}})
        meta, _ = run(fake)
        self.assertEqual(meta['stop_reason'], 'repeated cursor')
        self.assertEqual(meta['pages'], 2)

    def test_sends_languages_array_and_all_purchase_types(self):
        fake = FakeSteam({'*': {'reviews': []}})
        run(fake)
        sent = fake.inputs[0]
        self.assertEqual(sent['languages'], ['all'])
        self.assertNotIn('language', sent)
        self.assertEqual(sent['purchase_type'], 1)
        self.assertEqual(sent['review_type'], 0)

    def test_purchase_split_comes_from_the_filter(self):
        fake = FakeSteam({'*': {'reviews': []}}, summaries={(3, 'all'): (34, 26), (2, 'all'): (2887, 2493),
                                                         (3, 'english'): (28, 21), (1, 'english'): (2177, 1850)})
        meta, _ = run(fake)
        f = meta['purchase_filters']
        self.assertEqual(f['steam_all_languages']['reviews'], 34)
        self.assertEqual(f['not_steam_all_languages']['reviews'], 2887)
        self.assertEqual(f['steam_store_language']['reviews'], 28)

    def test_retries_then_records_attempts(self):
        fake = FakeSteam({'*': {'reviews': []}}, failures=2)
        meta, _ = run(fake)
        self.assertEqual(len(meta['retries']), 2)

    def test_gives_up_with_resume_cursor(self):
        fake = FakeSteam({'*': {'reviews': []}}, failures=5)
        with self.assertRaisesRegex(RuntimeError, "resume from cursor '\\*'"):
            run(fake, retries=3)

    def test_checkpoint_lets_a_failed_run_resume_without_refetching(self):
        import tempfile
        pages = {'*': {'query_summary': {'total_reviews': 4}, 'reviews': [review(1), review(2)], 'cursor': 'B'},
                 'B': {'reviews': [review(3)], 'cursor': 'C'},
                 'C': {'reviews': [review(4)], 'cursor': 'D'},
                 'D': {'reviews': []}}

        class DiesAtC(FakeSteam):
            def __call__(self, url):
                if '"cursor": "C"' in urllib.parse.unquote(url):
                    raise ConnectionResetError('reset')
                return super().__call__(url)

        with tempfile.TemporaryDirectory() as tmp:
            checkpoint = Path(tmp) / 'partial.json'
            with self.assertRaises(RuntimeError):
                run(DiesAtC(pages), retries=1, checkpoint=checkpoint, checkpoint_every=1)
            self.assertTrue(checkpoint.exists())
            fake = FakeSteam(pages)
            meta, reviews = run(fake, checkpoint=checkpoint, checkpoint_every=1)
        self.assertEqual(sorted(r['recommendationid'] for r in reviews), ['1', '2', '3', '4'])
        self.assertEqual(meta['query_summary'], {'total_reviews': 4})
        self.assertEqual(meta['resumed_from'], 'C')
        page_cursors = [p['cursor'] for p in fake.inputs if p['num_per_page'] != 0]
        self.assertEqual(page_cursors, ['C', 'D'])

    def test_checkpoint_of_another_app_is_refused_and_kept(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            checkpoint = Path(tmp) / 'partial.json'
            with self.assertRaises(RuntimeError):
                run(FakeSteam({}, failures=1), retries=1, checkpoint=checkpoint)
            before = checkpoint.read_text()
            fake = FakeSteam({'*': {'reviews': []}})
            with self.assertRaisesRegex(ValueError, 'app 42, not 999'):
                sr.collect(999, fetch=fake, sleep=lambda s: None, checkpoint=checkpoint)
            self.assertEqual(fake.inputs, [])
            self.assertEqual(checkpoint.read_text(), before)

    def test_failed_purchase_totals_keep_the_pages_already_read(self):
        import tempfile
        pages = {'*': {'query_summary': {'total_reviews': 2}, 'reviews': [review(1)], 'cursor': 'B'},
                 'B': {'reviews': [review(2)], 'cursor': 'C'},
                 'C': {'reviews': []}}

        class NoTotals(FakeSteam):
            def __call__(self, url):
                if '"num_per_page": 0' in urllib.parse.unquote(url):
                    raise ConnectionResetError('reset')
                return super().__call__(url)

        with tempfile.TemporaryDirectory() as tmp:
            checkpoint = Path(tmp) / 'partial.json'
            with self.assertRaisesRegex(RuntimeError, 'every page was read.*run the same command again'):
                run(NoTotals(pages), retries=1, checkpoint=checkpoint)
            fake = FakeSteam(pages, summaries={(3, 'all'): (2, 2)})
            meta, reviews = run(fake, checkpoint=checkpoint)
        self.assertEqual(sorted(r['recommendationid'] for r in reviews), ['1', '2'])
        self.assertEqual(meta['purchase_filters']['steam_all_languages']['reviews'], 2)
        self.assertEqual([p['cursor'] for p in fake.inputs if p['num_per_page'] != 0], ['C'])


class Commands(unittest.TestCase):
    def test_cards_refuse_a_folder_that_holds_another_app(self):
        import contextlib
        import io
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'collection.json').write_text(json.dumps({'appid': 42}))
            (Path(tmp) / 'reviews.json').write_text(json.dumps([review(1)]))
            out = io.StringIO()
            with contextlib.redirect_stdout(out), self.assertRaisesRegex(ValueError, 'app 42, not 999'):
                sr.main(['cards', '999', tmp])
            self.assertEqual(out.getvalue(), '')
            with contextlib.redirect_stdout(out):
                sr.main(['cards', '42', tmp])
        self.assertTrue(json.loads(out.getvalue())[0]['url'].endswith('/recommended/42/'))


class Summarize(unittest.TestCase):
    @staticmethod
    def meta(steam, other, steam_lang, total=6):
        filters = {'steam_all_languages': {'reviews': steam[0], 'positive': steam[1]},
                   'not_steam_all_languages': {'reviews': other[0], 'positive': other[1]},
                   'steam_store_language': {'reviews': steam_lang[0], 'positive': steam_lang[1]}}
        return {'appid': 42, 'snapshot_utc': '2026-12-10T00:00:00+00:00', 'query_summary': {'total_reviews': total},
                'pages': 1, 'stop_reason': 'empty page', 'retries': [], 'purchase_filters': filters}

    def test_purchase_rows_use_the_filter_and_language_rows_use_the_corpus(self):
        reviews = [review(1), review(2, up=False), review(3, lang='russian'),
                   review(4, steam=False, free=True), review(5, steam=False, up=False), review(6, lang='german')]
        s = sr.summarize(self.meta((4, 3), (2, 1), (2, 1)), reviews)
        self.assertEqual(s['all_reviews']['reviews'], 6)
        self.assertEqual(s['steam_purchases']['reviews'], 4)
        self.assertEqual(s['store_language']['steam_purchases']['reviews'], 2)
        self.assertEqual(s['store_language']['every_purchase_type']['reviews'], 4)
        self.assertEqual(s['steam_purchase_flag']['received_for_free'], 1)
        self.assertFalse(s['flag_disagrees_with_filter'])
        self.assertEqual(s['collection']['coverage_percent'], 100.0)

    def test_reviews_without_playtime_are_skipped_in_hours(self):
        no_playtime = review(2)
        del no_playtime['author']['playtime_at_review']
        s = sr.summarize(self.meta((2, 2), (0, 0), (2, 2), total=2), [review(1, hours=4), no_playtime])
        self.assertEqual(s['all_reviews']['reviews'], 2)
        self.assertIn('median_hours_at_review', s)

    def test_free_to_play_flag_disagreement_is_reported_and_small_rows_show_counts(self):
        reviews = [review(i, up=i % 2 == 0) for i in range(1, 41)]  # every review carries the flag
        s = sr.summarize(self.meta((3, 2), (37, 18), (3, 2), total=40), reviews)
        self.assertTrue(s['flag_disagrees_with_filter'])
        text = sr.render(s)
        self.assertIn('counts only', text)
        self.assertIn('free-to-play', text)
        self.assertIn('purchase_type 3', text)

    def test_cards_skip_short_reviews_and_cite_profile_urls(self):
        reviews = [review(1, ts=2), review(2, ts=3, words=2), review(3, up=False, ts=1), review(4, lang='german')]
        picked = sr.cards(42, reviews)
        self.assertEqual([c['recommendationid'] for c in picked], ['1', '3'])
        self.assertTrue(picked[0]['url'].endswith('/recommended/42/'))

    def test_cards_keep_reviews_without_playtime(self):
        no_playtime = review(1)
        del no_playtime['author']['playtime_at_review']
        picked = sr.cards(42, [no_playtime, review(2, hours=3)])
        self.assertEqual({c['recommendationid']: c['hours_at_review'] for c in picked}, {'1': None, '2': 3.0})

    def test_cards_state_their_purchase_scope(self):
        picked = sr.cards(42, [review(1, steam=False, free=True), review(2)])
        self.assertEqual([(c['steam_purchase'], c['received_for_free']) for c in picked], [(False, True), (True, False)])

    def test_summary_carries_a_citable_provenance_line(self):
        s = sr.summarize(self.meta((1, 1), (0, 0), (1, 1), total=1), [review(1)])
        self.assertEqual(s['provenance'], 'steam_reviews.py collect 42, snapshot 2026-12-10T00:00:00+00:00')
        self.assertIn('Cite as: steam_reviews.py collect 42', sr.render(s))


if __name__ == '__main__':
    unittest.main()

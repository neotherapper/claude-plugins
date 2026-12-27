# Guides, studies and facts

Open this for a field guide, a competitor analysis, a feature comparison, a review analysis, a playtest report, research on a new idea, a genre or a category, or a score or ranking of ideas.

A **guide** is about one product. A **study** answers a question about a genre, a category or a way to earn. Both can be any page or file. What the overview site needs is one small record that says where it is.

## Before you start

1. Read what exists: for a product `node <checker>/bin/hq.mjs about <name>`; for a genre or category the records whose names start with it, in `documents/` of the plans copy and of the `local_lists` folder. A newer study may answer the question already.
2. For rivals run `node <checker>/bin/hq.mjs rivals`. It names the genres and categories that have rivals. Then run it with the one that fits. It lists every rival that one of the user's products already faces. Add what is missing. Do not research the same rival again unless its row is older than 90 days.
3. For data about apps, games, video, demand, companies or a country, read the file named by `sources` in the settings before you search the web. If a row fits, use it. If it says do not use, stop. If a script fails, say so: a source that fails is not an empty answer.

## Each thing has one home

| What | Home |
|---|---|
| Goal, roadmap, decisions, questions | `PLAN.md`. A product without a plan: `waiting` in its record |
| Features and their state | One table: the product's own `data/features.csv`, or the table that the record names |
| Rivals | One table per product, in the same way. The site joins them, so a shared rival is never copied to another product |
| People and stories | `USERS.md` |
| Screens, rosters, balance trials, playtests | The guide |
| What is true for a whole genre or category | A study |
| One fact about a platform or a place that pays (a fee, a rule, how long a payout takes) | The playbook of that platform: `about` names it for each product that runs there. Give the page and the day. No playbook for that platform: say so in your answer, and put the fact into the product's plan. Has the product a way to earn at that place, in any state (`money <product>` lists them), write it there too: the rule in `needs`, the payout in `pays_from` or `pays_out`, with `source` and `checked=<day>` |
| One fact about one product | Its plan, in the row or line that rests on it |
| Many rows, raw pages | Outside the repository, and the study says where |
| Sales and income | The numbers folder, nowhere else |

Something that has a home already gets a link in your page, not a second copy.

## Research on a new idea

"Research competitors for a sleep tracker", for something that is not a product yet. The result is one product folder with stage `idea`, so every idea looks the same and can be compared.

1. `open <slug>`. If the plans copy has this product already, go to "Update a plan" in SKILL.md.
2. Write three files as in `references/plan-format.md`:
   - `data/competitors.csv`: the rivals, each with a link, a price and the day you read it.
   - `MARKET.md`: what they do well, what users complain about, what is free.
   - `PLAN.md`: one page with `stage: idea`. It says who would pay, the closest rival, a reason to choose this one or "No reason yet to choose this", and the cheapest test as `next`.
3. Check and save. No record in `documents/` and no entry in the product list: the folder is enough.
4. Answer with the rivals, what to learn from them, your judgement and where it was saved. Many rivals are a fact to write down, not a verdict. For a game, follow "Research" in `references/game.md`. End with: "Saved as an idea. Nothing is built now."

## A score or a ranking of ideas

For the result of `evaluate`, of any other skill that scores or ranks ideas, and of your own comparison. A score card alone, a session page or a file in the current project does not show on the overview site.

**One idea with a verdict**

1. `open <slug>`. Where the other skill says `ideas/<slug>/`, use that folder in the work folder. Leave out its lists under `ideas/_registry/`: `save` does not carry them.
2. Write the three files of "Research on a new idea" from what the score already holds. Do no new research. A rival that only the score names is written as "named by the score, not checked", in `MARKET.md`; `competitors.csv` then has only its first line. An unknown price is "price not set".
3. In `PLAN.md` the verdict, the score with its scale and the main reason are a row under Decisions. Link the score card if there is a file. `next` is the cheapest test, with the result that would change the verdict. The score gives a pass mark but no stop line: less than the pass mark means stop.
4. Put the choice in `waiting_on_owner`, with the choices Go, Park and Drop. It then stands on Today with buttons. A verdict is advice: the user decides. No answer means the idea stays as it is.
5. Check and save.

**Many ideas in one ranking**

1. Keep one table with a row for each idea: name, verdict, score, hours, closest rival, reason, and the test that would change the verdict. Save it outside the repository, beside the study, not only inside a page or an archive.
2. Write or correct one record of type `Study`. Its answer says how many ideas were judged, the first three in order with verdict and test, and what moved since last time. Give a score its scale: scores of two studies do not compare.
3. Name the table in the record under `ideas`: `{file, columns: {idea: ..., verdict: ..., score: ...}}`, with any of `idea`, `verdict`, `score`, `hours`, `rival`, `reason` and `test`. The site then lists every idea with its verdict.
4. The order changes later: correct the table and the record in the same session.
5. Only an idea that the user wants to test gets its own folder. Do not make one for every row.

## Make a guide

1. Keep the parts that only this product has. For plan, rivals and people, link to the product's page.
2. Save the file in the `docs` folder of the product's code, so it is kept with the code. A session's own folder is lost with the computer: use it only when the product has no code yet. Put `field-guide`, `roadmap`, `scorecard` or `north-star` in the file name: the site finds unlisted guides by these words. Give the parts anchors.
3. Write the record `documents/<slug>--<short-name>.md` in a work folder (`open <slug>`). The format is in `<checker>/FORMATS.md`, under "documents".
4. Check and save, as for a plan.
5. **Later, when you change the guide:** correct its record (description, parts, open questions), then run `node <checker>/bin/hq.mjs seen <record>`. The site lists guides that changed after their record.

A playtest report says who played (a person, a bot, the maker), how many, and what they did. A bot shows whether a game works and where it is too hard. It does not show whether it is fun.

## Make a study

1. Write the question and the decision it serves in one line. No decision: ask the user what it is for.
2. Collect facts, one claim per row, in `facts.csv` beside the study:
   `id,topic,subject,attribute,claim,value,unit,scope,source_url,source_title,quote,says,opened,published,read_on,recheck_on,status,replaces,limits`
   - `quote`: the exact words on the page, under 15 words.
   - `says`: `official`, `measured`, `vendor`, `third_party` or `estimate`.
   - `opened`: `page` if you opened it, `snippet` if you only saw a search result. A decision never rests on a snippet.
3. Run the quote check that the settings name (`facts_check`). It finds the quotes. It does not show that a claim is right.
4. For each fact that a decision rests on, a second reader who did not write it opens the page and says whether it supports the claim.
5. Write the page in this order: the answer, how sure, what changed since the last study, scope, buyers, products and rivals, features, prices, what users say, rules, gaps, files. Mark what is your own judgement.
6. Write a record of type `Study` with a section `## The answer` of at most five sentences.
7. A study that helps every product on a platform, such as how to get users on Telegram, names it in `platforms`. `about` then shows it with each product that runs there or plans to.
8. If it replaces an older study, set `status: deprecated` and `superseded_by` there the same day.

Reviews and forum posts: count how many you read and from where. Quote briefly, without names. Some sites forbid scripts: the list of sources says which.

## A category page

The site makes it from the records and tables. Do not write one by hand. To improve it, correct a table or a study.

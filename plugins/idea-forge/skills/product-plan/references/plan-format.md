# Plan files: fields, sections and one example

Open this before you write or change `PLAN.md`, `USERS.md`, `MARKET.md` or `competitors.csv`.

## Where the files sit

Inside the work folder:

```text
ideas/<slug>/PLAN.md
ideas/<slug>/USERS.md
ideas/<slug>/MARKET.md
ideas/<slug>/data/competitors.csv
ideas/<slug>/research/
experiments/<slug>--<short-name>.md
```

`<slug>` is the product's permanent ID: lowercase letters, digits and single hyphens. Keep the one it already has. Never write or edit an `index.md`: the script makes the lists.

## Every Markdown file

The header needs `type`, `title` and `description` (one line, 160 characters at most). Put quotes around dates and around any value that contains `: `.

| Optional field | Meaning |
|---|---|
| `stale_after` | Check again from this day. Take it from a known date (see SKILL.md), never invent one |
| `generated` | `{by, at}`: who last changed the content. `by` is `claude-code/product-plan` or `codex/product-plan`; `at` is the output of `date -u +%Y-%m-%dT%H:%M:%SZ` |
| `verified` | `[{by, at}]`: who checked it. `by: human:owner` only after the user says so. `at` is when they checked: take it before your first edit, and take `generated.at` after your last one |
| `status` | `draft`, `stable` or `deprecated`. This is the life of the document, not of the product. With `deprecated`, add `superseded_by` and say so in the first line |

## PLAN.md

`type: Plan`. Keep it to one page: about 60 lines, never over 200.

| Field | Required | Allowed values |
|---|---|---|
| `kind` | yes | `app`, `game`, `youtube` |
| `platform` | yes | `{built: [...], planned: [...]}`, both lists, from `web`, `installable-web`, `telegram-bot`, `telegram-mini-app`, `iphone`, `android`, `desktop`, `steam`, `itch`, `youtube`, `other` |
| `stage` | yes | `idea`, `planned`, `building`, `live`, `parked`, `stopped`. A new plan is `planned`; `idea` if the user is only considering it, or asked only for research |
| `who_pays` | yes | One line: who pays, or who the money comes from |
| `north_star` | from `planned` on | `{measure, target, by}`, or `{experiment: <slug>--<short-name>}` |
| `genre` | games | `tower-defence`, `strategy`, `action`, `survival`, `management`, `tactics-rpg`, `puzzle`, `card`, `casual`, `story` |
| `subgenre`, `parent` | no | Free text for the finer genre; the launcher the game sits in |
| `next` | no, but always fill it | One step that can be done this week |
| `waiting_on_owner` | no | A list of `{id, ask, choices, since}`. `id`, `ask` and `since` are required. `id`: lowercase letters, digits and hyphens, used once in the plan. Each choice is one line of text, in quotes if it holds `: `. Optional: `stops`, `suggest`, `because`, `compare`, see below |
| `gate` | no | The experiment that decides, as `<slug>--<short-name>` |
| `url`, `check_url`, `code`, `channels`, `ideas` | no | Address; an address that the server itself answers, or a list of them; code folder, relative to the folder that holds the user's projects; list of channels; list of related idea slugs |

`gate` and `north_star.experiment` must name an experiment file that exists. Without one, use `{measure, target, by}` and no `gate`.

Never write `stage` into `status`.

**A question the user can answer in one look.** The overview site shows five questions a day, in the order of what they stop. Ask only what an agent cannot decide: a guess that is easy to change is your decision, marked "our guess".

- `stops`: `money` (a way to earn stays closed), `broken` (something users meet is broken or unsafe), `work` (the next step cannot go on; also when the line is missing) or `nothing` (nice to know).
- `suggest`: the choice you would take, word for word as in `choices`, and `because`: one sentence with the reason. Leave both out when you have no reason.
- `compare`: up to four product slugs when the question is which product to choose. The site then shows them side by side.

**Sections, all five, in this order:**

1. `## The promise`: what it is, for whom, why someone would pay. Then two lines:
   - `Closest rival:` the rival hardest to beat (usually the simplest or cheapest), with a link, the date you read it, and one thing its own page does not offer on your platform and this product will, or `No reason yet to choose this`. If you could not search, write `Closest rival: rivals not checked yet`.
   - `Could earn by:` what people pay for, a first price (our guess, based on the rivals' prices) and when you ask for it. A rival's price used as the base has its link and date; without web search, write "our guess, rivals' prices not checked". Money with no price: see SKILL.md step 4.
2. `## Roadmap`: one `### Stage name` per stage, each with a `Done when:` line and tick boxes. All ticked means done, the first unfinished stage is now, the rest are later. No percentages, no dates.
3. `## Decisions`: a table with decision, why, date. A replaced decision stays, marked as replaced. One row holds the goal: where the number comes from, which result makes you stop or change, and what reaching it would earn, from the price and the target, or "earns nothing yet".
4. `## Rules we don't break`
5. `## Risks`: what could stop it, and what we do about it.

## USERS.md

`type: Users`. Sections: `## People` (one `###` per person with `Wants`, `Stopped by`, `Find them`, `Based on`), `## Journey`, `## Stories` (a table). `Based on` names the evidence, or says `our guess`. In the table, `When` is `now`, `next` or `later`; `State` is `done`, `building` or `not started`. A journey step with no story shows as a gap, which is fine.

## MARKET.md

`type: Market`. Sections: `## Ways to earn` (best first), `## Channels`, `## Complaints we can answer`, `## How people find us`, `## What we must not claim`. Every price, fee and rival fact has a source and the date it was checked.

## data/competitors.csv

The first seven columns are `name,url,kind,price,price_note,closeness,checked`, then one column per feature. A feature cell is `yes`, `part`, `no` or `unknown`. `url` is the source and `checked` is the day you read it; no row without a date. Use `close`, `medium` or `far` for `closeness`. Put quotes around a cell that holds a comma.

## Example: Bread Timer

Bread Timer, its rivals, prices and dates are all invented. Copy the shape only. Never copy a fact, name, number or price from here into a real plan.

`ideas/bread-timer/PLAN.md`

```markdown
---
type: Plan
title: Bread Timer
description: "Tells home bakers when to start so the bread is ready for dinner."
kind: app
platform: {built: [], planned: [web]}
stage: planned
who_pays: "Weekend bakers who bake for a meal at a set time (our guess)"
north_star: {measure: "bakers who use it on two weekends", target: 25, by: "2027-04-30"}
next: "Ask five weekend bakers to show how they time a bake"
waiting_on_owner:
  - id: paid-part
    ask: "Which part should people pay for: own recipes or step reminders?"
    choices: ["Own recipes", "Step reminders"]
    since: "2027-01-05"
    stops: money
    suggest: "Step reminders"
    because: "Both rivals give recipes away, neither has reminders"
channels: [baking-forums]
stale_after: "2027-04-05"
generated: {by: claude-code/product-plan, at: "2027-01-05T10:00:00Z"}
---

## The promise

You say when you want to eat. Bread Timer says when to start and when to do each step.
It is for people who bake at the weekend and work the times out on paper today.
They would pay to stop eating late (our guess).

Closest rival: Crumb Clock (https://crumb-clock.example.com, read 2027-01-05), free. By its own page it only counts forward from the start; its page does not mention counting back from dinner.

Could earn by: 3 EUR once to save your own recipes, asked before we build that (our guess; Proof Alarm asks 3 EUR once (https://proof-alarm.example.com, read 2027-01-05), Crumb Clock is free).

## Roadmap

### One recipe

Done when: a baker gets a start time and every step time for one white loaf.

- [ ] Ask five weekend bakers how they time a bake; if four of five are happy with paper, stop
- [ ] Draw the one screen
- [ ] Build it for the web

### First payment

Done when: every baker who came back has been asked to pay 3 EUR once for own recipes. If nobody pays, stop or change what is sold.

- [ ] Show what saving your own recipes will do
- [ ] Ask for the payment before building it, and say openly that it is not there yet, and refund them if it does not come

### Own recipes

Done when: a baker saves their own steps and uses them the next weekend.

- [ ] Add and edit steps
- [ ] Remind at each step

## Decisions

| Decision | Why | Date |
|---|---|---|
| Web first (our guess) | A link is the quickest way to try it | 2027-01-05 |
| Goal: 25 bakers use it on two weekends by 30 April (our guess) | One person can reach about five bakers in each of five baking groups. Fewer than 10 means stop or change. 25 bakers at 3 EUR each is 75 EUR at most: it shows interest, it is no income yet | 2027-01-05 |

## Rules we don't break

- No account needed to get a start time (our guess).
- The times work without a connection (our guess).

## Risks

| What could stop it | What we do |
|---|---|
| Paper is good enough | Ask bakers before building |
| A warm kitchen makes the times wrong | Say the times are a guide and let the baker move a step |
```

`ideas/bread-timer/USERS.md`

```markdown
---
type: Users
title: Bread Timer people
description: "Who bakes, what they want and what stops them."
---

## People

### The Saturday baker

- Wants: bread on the table at seven
- Stopped by: adding up hours backwards and getting it wrong
- Find them: home baking forums
- Based on: our guess

## Journey

Arrives > First value > Comes back > Pays

## Stories

| Step | Story | When | State | Done when |
|---|---|---|---|---|
| First value | See when to start | now | not started | A start time shows without sign-in |
| Comes back | Reuse last weekend's recipe | next | not started | The last recipe opens first |
```

`ideas/bread-timer/MARKET.md`

```markdown
---
type: Market
title: Bread Timer market
description: "Rivals, ways to earn and where to find bakers."
---

## Ways to earn

1. 3 EUR once to save your own recipes (our guess).
2. Nothing else until someone has paid.

## Channels

- Home baking forums, where the rules allow a link (our guess).

## Complaints we can answer

- "It counts from the start, but I care when we eat." Invented review of Crumb Clock, https://crumb-clock.example.com/reviews, read 2027-01-05.

## How people find us

- A search for when to start bread for dinner (our guess).

## What we must not claim

- That the bread will be ready at an exact minute.
```

`ideas/bread-timer/data/competitors.csv`

```csv
name,url,kind,price,price_note,closeness,checked,counts_back,own_recipes,works_offline
Crumb Clock,https://crumb-clock.example.com,app,0,"free, shows adverts",close,2027-01-05,no,no,unknown
Proof Alarm,https://proof-alarm.example.com,app,3,"one payment, EUR",medium,2027-01-05,part,yes,yes
Oven Diary,https://oven-diary.example.com,website,0,free,far,2027-01-05,no,no,no
```

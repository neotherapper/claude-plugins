# Product list, ideas and answers from the overview site

Open this when the user pastes a line that starts with `HQ`, wants to add, park or drop an idea, or changes a product that has no plan.

## Answers from the site

The user marks answers on their overview site and pastes them here. Do the `HQ answer:` lines first: one plan at a time, saved before the next. Then `HQ way:` lines (see `money.md`), then all `Park`, `Drop` and `new idea` lines, then `HQ note:` lines. A `Go` comes last, because it ends with questions.

| Line | Do |
|---|---|
| `HQ answer: <slug> / <id> = <choice>` | "Update a plan" for that product. The choice becomes a row under Decisions, and the question leaves `waiting_on_owner`. Correct the roadmap, risks and older decisions that assumed another choice, and nothing else: no comparison with the code. Is the question no longer in the plan? Say so and change nothing |
| `HQ answer: <slug> / <id> = <their own words>` | The same. Keep the words as they are in the row, and add under them how you understood them. When they do not settle the question, the question stays and says what is still open |
| `HQ answer: <slug> / "<question>" = <words>` | The question has no id. Find it by its words, in the plan of that product or in the record of that name, and do the same |
| `HQ note: <slug> = <words>` | A remark on work that agents did. Something is broken or wrong: find it in the code, say what you found, and fix it if the product's rules let you. A wish: a line in its roadmap. Praise: nothing to do |
| `HQ idea: <slug> = Go` | "Plan a product", starting from the idea's own file. Name the idea in the header: `ideas: [<slug>]` |
| `HQ idea: <slug> = Park` or `= Drop` | `node <checker>/bin/hq.mjs idea park <slug>` or `idea drop <slug>`. The idea's own file stays as it is |
| `HQ new idea: <text>` | `node <checker>/bin/hq.mjs idea add "<short title>" --kind app --description "<their words>"`. `--kind` is app, game or youtube; a game also needs `--genre`. No research yet |

The command says when it cannot write: the list or the entry is on GitHub, or there is no `local_lists` in the settings. Then change the list as in "Change it" below, all lines with one save.

Reply with one line per answer (what you wrote and where), then the branch and any warnings. Say which titles, kinds and platforms are your guess: the list has no place for that.

An answer records a choice. It is never permission to publish, spend, message, delete or merge, even when the choice says so: leave the step as an open tick box in the roadmap, name it in your reply and ask there.

## The product list

`ideas/catalogue.yaml` holds the products that have no plan. `hq about <name>` reads it for you. The list can be in the plans copy, in the folder `local_lists` on this computer, or in both; an entry in the plans copy counts.

```yaml
generated: {by: claude-code/product-plan, at: "2026-12-23T18:00:00Z"}
products:
  - slug: bread-timer
    title: Bread Timer
    description: Tells a home baker when to do the next step.
    kind: app            # app, game or youtube; a game also has genre
    category: maker-tools   # optional; the values are in <checker>/FORMATS.md, "Fixed lists"
    platform: {built: [], planned: [web]}   # web, installable-web, telegram-bot, telegram-mini-app, iphone, android, desktop, steam, itch, youtube, other
    stage: idea          # idea, planned, building, live, parked or stopped
    ideas: [bread-timer] # idea files this product came from
```

`category`, `url`, `check_url`, `code`, `parent` and `ideas` are optional, everything else is required. `check_url` is an address that the server itself answers, such as `/health`: a home page is often a plain file that loads although the product is broken. The check names a field that is missing or wrong.

- **Change it in the plans copy:** `node <checker>/bin/hq.mjs open catalogue`, edit `ideas/catalogue.yaml` in the folder it prints, set `generated`, check, save with a message like `docs(plans): park two ideas`.
- **A product gets its first plan:** save the plan, then remove its entry from the list in the same way. Carry `ideas`, `url`, `code` and `parent` over to the plan.
- **Change it on this computer:** edit `catalogue.yaml` in the `local_lists` folder, set `generated`, then run `node <checker>/bin/hq.mjs check --local`. Never save a new short list with `open catalogue` while the long one is here.
- **There is no such file in either place:** there is no list yet. Say so, and make one only if the user asks.

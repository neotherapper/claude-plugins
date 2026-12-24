# Product list, ideas and answers from the overview site

Open this when the user pastes a line that starts with `HQ`, wants to add, park or drop an idea, or changes a product that has no plan.

## Answers from the site

The user marks answers on their overview site and pastes them here. Do the `HQ answer:` lines first: one plan at a time, saved before the next. Then put all `Park`, `Drop` and `new idea` lines into the product list with one save. A `Go` comes last, because it ends with questions.

| Line | Do |
|---|---|
| `HQ answer: <slug> / <id> = <choice>` | "Update a plan" for that product. The choice becomes a row under Decisions, and the question leaves `waiting_on_owner`. Correct the roadmap, risks and older decisions that assumed another choice, and nothing else: no comparison with the code. Is the question no longer in the plan? Say so and change nothing |
| `HQ idea: <slug> = Go` | "Plan a product", starting from the idea's own file. Name the idea in the header: `ideas: [<slug>]` |
| `HQ idea: <slug> = Park` or `= Drop` | Add an entry to the product list with stage `parked` or `stopped`, the idea's slug as its slug, and `ideas: [<slug>]`. Title and description come from the idea's own file, which stays as it is, also in `drafts/` |
| `HQ new idea: <text>` | Add an entry to the product list with stage `idea`. Make a short title, and a slug from it. No research yet |

Reply with one line per answer (what you wrote and where), then the branch and any warnings. Say which titles, kinds and platforms are your guess: the list has no place for that.

An answer records a choice. It is never permission to publish, spend, message, delete or merge, even when the choice says so: leave the step as an open tick box in the roadmap, name it in your reply and ask there.

## The product list

`ideas/catalogue.yaml` holds the products that have no plan. Read it for such a product's slug, stage, address and code folder.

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

`category`, `url`, `code`, `parent` and `ideas` are optional, everything else is required. The check names a field that is missing or wrong.

- **Change it:** `node <checker>/bin/hq.mjs open catalogue`, edit `ideas/catalogue.yaml` in the folder it prints, set `generated`, check, save with a message like `docs(plans): park two ideas`.
- **A product gets its first plan:** save the plan, then remove its entry from the list in the same way. Carry `ideas`, `url`, `code` and `parent` over to the plan.
- **There is no such file in the plans copy:** there is no list yet. Say so, and make one only if the user asks.

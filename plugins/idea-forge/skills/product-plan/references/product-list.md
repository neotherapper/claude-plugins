# Product list, ideas and answers from the overview site

Open this when the user pastes a line that starts with `HQ`, wants to add, park or drop an idea, or changes a product that has no plan.

## Answers from the site

The user marks answers on their overview site and pastes them here. Take one line at a time, and save each product before the next.

| Line | Do |
|---|---|
| `HQ answer: <slug> / <id> = <choice>` | "Update a plan" for that product. The choice becomes a row under Decisions, and the question leaves `waiting_on_owner`. Is the question no longer in the plan? Say so and change nothing |
| `HQ idea: <slug> = Go` | "Plan a product", starting from the idea's own file. Name the idea in the header: `ideas: [<slug>]` |
| `HQ idea: <slug> = Park` or `= Drop` | Add an entry to the product list with stage `parked` or `stopped` and `ideas: [<slug>]`. The idea's own file stays as it is |
| `HQ new idea: <text>` | Add an entry to the product list with stage `idea`. No research yet |

Several `Park`, `Drop` and `new idea` lines go into one save. End with one line per answer: what you wrote and where.

An answer records a choice. It is never permission to publish, spend, message, delete or merge, even when the choice says so: name that step and ask here.

## The product list

`ideas/catalogue.yaml` holds the products that have no plan. Read it for such a product's slug, stage, address and code folder.

```yaml
generated: {by: claude-code/product-plan, at: "2026-12-23T18:00:00Z"}
products:
  - slug: bread-timer
    title: Bread Timer
    description: Tells a home baker when to do the next step.
    kind: app            # app, game or youtube; a game also has genre
    platform: {built: [], planned: [web]}
    stage: idea          # idea, planned, building, live, parked or stopped
    ideas: [bread-timer] # idea files this product came from
```

`url`, `code` and `parent` are optional. The check names a field that is missing or wrong.

- **Change it:** `node <checker>/bin/hq.mjs open catalogue`, edit `ideas/catalogue.yaml` in the folder it prints, set `generated`, check, save.
- **A product gets its first plan:** save the plan, then remove its entry from the list in the same way. Carry `ideas`, `url`, `code` and `parent` over to the plan.
- **There is no such file in the plans copy:** there is no list yet. Say so, and make one only if the user asks.

# Idea Forge

> Business idea pipeline and product plans. Surface opportunity gaps, evaluate viability, and keep one plan for each product.

Idea Forge guides you through finding and validating business ideas, from domain research to a scored card with a BET / BUILD / PIVOT / KILL verdict. It then keeps one short plan for each app, game or YouTube channel you work on.

## Commands

| Command | What it does |
|---------|-------------|
| `/idea-forge:generate` | Surface 3-5 evaluator-ready idea seeds from domain research |
| `/idea-forge:evaluate` | Score one idea through a 5-agent research pipeline and produce a verdict |
| `/idea-forge:product-plan` | Write a one-page product plan, ask up to three questions, and keep it up to date. Also files field guides, rivals and studies beside it |

## Quick start

```
# 1. Generate ideas from a domain you've been researching
/idea-forge:generate

# 2. Evaluate a specific idea (seed or inline description)
/idea-forge:evaluate

# 3. Plan the product you chose
Plan this app: a timer that tells home bakers when to start
```

## What you get

### Generate

Produces a seeds file at `ideas/_registry/idea-seeds-{domain}-{YYYY-MM-DD}-run-N.md` with 3-5 evaluated ideas, each pre-scored on market gap, evidence quality, and differentiation.

### Evaluate

Runs 5 parallel research agents (market, competition, data, distribution, customer-voice) plus a competitor deep-dive, scores the idea across 13 weighted criteria, runs a critic pass, and produces:

```
ideas/{slug}/
├── scored-card-v{N}.md     — final verdict: BET / BUILD / PIVOT / KILL (N = evaluation version)
└── research/v{N}/
    ├── market.md
    ├── competition.md
    ├── data.md
    ├── distribution.md
    ├── customer-voice.md
    ├── competitor-profiles.md
    ├── scoring.md
    └── critic.md
```

Re-evaluating an idea writes the next version, so earlier evidence is kept. Research agents read `skills/evaluate/references/tool-status.md` first for broken CLIs and their substitutes.

### Product plan

One page first: the promise, who pays, a roadmap with "done when", the closest rival and a step for this week. It stops there for your answer, with at most three questions. Then it researches, runs three critical reviews and adds only the files a decision needs.

Say "update the plan for …", "new experiment for …", "close the experiment …" or "what needs me".

It reads private settings from `~/.config/idea-forge/config.yaml` (or `$IDEA_FORGE_CONFIG`). Without them it asks where plans should go, keeps no figures and follows the format by hand. Checking, locking experiments and saving use a separate `hq` script that the settings point to; it is not part of this plugin.

## Verdict scale

| Verdict | Weighted score |
|---------|---------------|
| BET | > 75% |
| BUILD | 55–75% |
| PIVOT | 40–55% |
| KILL | < 40% |

## Business model lenses

The scoring rubric adapts to the idea's model type: directory, e-commerce, SaaS, marketplace, content, or tool-site.

## Requirements

- Claude Code with plugin support, or Codex
- For `product-plan` checks and saving: Node 22 or newer and the `hq` script
- No external services required (file-based by default)
- Optional: a research CLI for the research agents

## Contributing

Found a bug or want to add a feature? Open an issue or PR on [GitHub](https://github.com/neotherapper/claude-plugins).
Contributor docs live in `docs/plugins/idea-forge/` in the repo.

# Games

Open this when `kind` is `game`. A game needs `genre` in its header.

## Files, and when

| File | When |
|---|---|
| `PLAN.md` | Always, first and alone |
| `design.md` | Before building the core loop, and whenever it changes |
| `USERS.md` | Before designing screens and the first minute |
| `MARKET.md`, `data/competitors.csv` | Before a price is fixed, an advert deal or a store page |
| `experiments/…` | First one: do players start a second round by themselves? |

`design.md` has the header `type: Design`, `title`, `description`, and covers: core loop; genre and what its players expect; session length; what makes it ours; difficulty; art direction; test kit.

## What to build it with

Choose on the first page and write the choice under Decisions, marked "our guess" until the user agrees. Look at:

- What the maker already uses in other games.
- Whether it must run in a browser or on a phone.
- What the chosen store or portal forbids.

## Research

- The three closest games: core loop, price, platform, last update, and what players complain about.
- The simplest or free alternative counts as a rival.
- **Learn from rivals; do not drop an idea because of them.** A game like it, out or only announced, says nothing about whether it is fun or well made. For each one write what it does well and what it does badly in fun, graphics and mechanics, and what ours could do better.
- `Closest rival:` in the plan names the point in fun, graphics or mechanics where ours should win. Before anyone has played ours, call it a guess and make it the first experiment.
- The conventions below, checked against those games. Break one on purpose or not at all.
- The rules and fees of the portal or store, on its own pages, with the date.

## Conventions and test kit, by genre

Put only the tests for this genre in `design.md`. A puzzle has no battle test.

| `genre` | Players expect | Test kit |
|---|---|---|
| `tower-defence` | See the path before placing; sell or upgrade; wave preview; speed control | No single tower wins every wave; each wave has an answer the player can afford; a loss shows what leaked |
| `strategy` | Readable unit roles and counters; a choice that matters each minute | No dominant opening; computer opponent at each difficulty; full match length |
| `action` | Instant response to input; fair, visible danger; fast restart | Frame rate on the weakest target device; time from death to play; each control on touch and keys |
| `survival` | Rising pressure; scarce resources; a run that tells a story | Survival time of a new and a practised player; no safe spot that lasts forever; resources cannot lock the run |
| `management` | Clear cause and effect; numbers that can be inspected; save and resume | Long run with no runaway money or dead end; every warning has an action |
| `tactics-rpg` | Turn order and odds shown before acting; party growth | Each fight winnable with the expected party; no useless class; save survives an update |
| `puzzle` | One rule learned at a time; undo; no time pressure unless chosen | Every level solved; daily puzzle has one answer; hint never breaks the solve |
| `card` | Readable card text; short turns; some luck, visibly | Many simulated matches for a card or side that always wins |
| `casual` | Play in seconds without reading; short rounds | First-time player succeeds in the first round; works one-handed on a phone |
| `story` | Choices that are remembered; save anywhere; skip read text | Every branch reaches an end; no lost flag; text fits on the smallest screen |

## Usual mistakes

- Content, menus and progression before one round is fun.
- Building online play first. In the first stage, test the core idea with what exists already: paper, an existing game or one shared screen.
- Multiplayer in the first version that nobody asked for: online play needs players at once, servers and moderation. If the user asked for it, keep it and ask: same device or online?
- Planning art that one person cannot make or buy in a consistent style.
- Testing only with its maker, who already knows the rules.
- Phone as a target, never tried on a real phone.
- No plan for the first hundred players.

# Game Development

Seven skills for agents researching existing games and building or maintaining original games. For playable builds, they use the game’s existing engine, commands, replays and diagnostic tools.

| Skill | Use it for | What to expect |
|---|---|---|
| `game-research` | Game dossiers, competitor and mechanics research, art and production, player reviews, sales and launch promotion | A cited dossier with feature coverage, review methodology, commercial metrics and a dated campaign timeline. |
| `game-production` | Prototype, vertical slice, core rules, release candidate, game monetization, save/replay compatibility or a shipped-game hotfix | A bounded playable task, a build with acceptance evidence, or a release and recovery decision. |
| `game-architecture` | Codebase structure, shared modules, simulation and presentation, ECS, or save, replay and multiplayer boundaries | A state and dependency map, a module boundary with real consumers, and compatibility checks. |
| `game-performance` | Recurring hitches, frame pacing, input delay and GPU or loading cost | A measured repro, a profile of the likely cause, and a matched comparison with device, backend and raw timings. |
| `game-rendering` | Shaders, textures, lighting, VFX and Blender asset QA | A matched in-game A/B, runtime import checks, and a shared runner for game-owned asset QA adapters. |
| `game-ui` | HUD, controls, menus, tactical previews, telegraphs and combat feedback | Matched in-game evidence showing what a player can read and what happens when they act. |
| `game-playtest` | Gameplay smoke tests, regression checks and structured playtests | Real-input verification, replay or state evidence, and a clear account of failures and remaining coverage. |

## Claude Code

Install from the marketplace:

```text
/plugin marketplace add neotherapper/claude-plugins
/plugin install game-development@neotherapper-plugins
```

For a local checkout, run `claude --plugin-dir /path/to/claude-plugins/plugins/game-development` from the game’s project directory. In Claude Code, invoke `/game-development:game-research`, `/game-development:game-production`, `/game-development:game-architecture`, `/game-development:game-performance`, `/game-development:game-ui`, `/game-development:game-playtest`, or `/game-development:game-rendering`. You can also describe the task directly.

## Codex

Use the same marketplace:

```bash
codex plugin marketplace add neotherapper/claude-plugins
codex plugin add game-development@neotherapper-plugins
```

To use a development checkout, pass its absolute path to `codex plugin marketplace add` in place of the GitHub source. Start a new chat in the game repository after installation. For a skills-only installation, copy the skill folders with:

```bash
npx skills@latest add neotherapper/claude-plugins \
  --skill game-research --skill game-production --skill game-architecture --skill game-performance --skill game-rendering --skill game-ui --skill game-playtest -a codex --copy -y
```

Use one installation route per client. Standalone skill folders share plain names. If the target already has another `game-playtest` such as OpenAI Game Studio’s, use the native marketplace install to keep both under their plugin names.

When two clients give different instructions, compare the installed version and resolved source. Use `claude plugin list --json` and `codex plugin list --marketplace neotherapper-plugins --json`. A marketplace configured from a checkout follows that checkout. Check its revision against the release you intend to use. Discovery, a recorded skill read, and a verified game result are separate checks.

## Pick the lead skill

For a game task that crosses skills, begin with the requested proof. Use rendering for a visual fix, UI for the player's decision, playtest for real-input or replay acceptance, and performance for a timing claim. Add another skill or its evidence when the task has a second deliverable. Within each skill, open the supporting reference for the current case.

## Try it

- “Research The Riftbreaker. Inventory its features, break down its art and tech, analyse player reviews, and trace sales and promotion back to dated sources.”
- “Plan a vertical slice for this original tactics game and define the evidence for the first candidate build.”
- “Two of our games load models through the same module. Which code should move, and how do we prove both games still load?”
- “Compare paid models for this game, then define how we’d test one unlock and handle a refund.”
- “Find why this floor shimmers in a camera pan. Test one fix at gameplay zoom and check the graphics cost.”
- “Find the repeating hitch in this combat replay. Compare raw frame times on the same device before and after the fix.”
- “Make it clear which tile this unit can reach and what will happen when I commit. Verify a canceled action as well.”
- “Play the first encounter through real input. Verify pause and retry, then attach the shortest repro for any failure.”

Start from the game’s own engine and diagnostics. When the task needs command or API guidance, use the matching vendor tool or skill for the installed version. The game supplies its scenarios, controls, build and test commands, target hardware and budgets. See the [research and comparable skills](https://github.com/neotherapper/claude-plugins/blob/main/docs/research/game-development-plugin/README.md).

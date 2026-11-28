# Game Development

Three skills for agents working on playable games. They use the game’s existing engine, build commands, replays and browser or engine tools.

| Skill | Use it for | What to expect |
|---|---|---|
| `game-performance` | Recurring hitches, frame pacing, input delay and GPU or loading cost | A measured repro, a profile of the likely cause, and a matched comparison with device, backend and raw timings. |
| `game-ui` | HUD, controls, menus, tactical previews, telegraphs and combat feedback | Matched in-game evidence showing what a player can read and what happens when they act. |
| `game-playtest` | Gameplay smoke tests, regression checks and structured playtests | Real-input verification, replay or state evidence, and a clear account of failures and remaining coverage. |

## Claude Code

Install from the marketplace:

```text
/plugin marketplace add neotherapper/claude-plugins
/plugin install game-development@neotherapper-plugins
```

For a local checkout, run `claude --plugin-dir /path/to/claude-plugins/plugins/game-development` from the game’s project directory. In Claude Code, invoke `/game-development:game-performance`, `/game-development:game-ui`, or `/game-development:game-playtest`, or describe the task directly.

## Codex

Use the same marketplace:

```bash
codex plugin marketplace add neotherapper/claude-plugins
codex plugin add game-development@neotherapper-plugins
```

To use a development checkout, pass its absolute path to `codex plugin marketplace add` in place of the GitHub source. Start a new chat in the game repository after installation. For a skills-only installation, copy all three skill folders with:

```bash
npx skills@latest add neotherapper/claude-plugins \
  --skill game-performance --skill game-ui --skill game-playtest -a codex --copy -y
```

Use one installation route per client. If OpenAI Game Studio is already in use, native plugin installation keeps its `game-playtest` distinct from this plugin’s skill.

## Try it

- “Find the repeating hitch in this combat replay. Compare raw frame times on the same device before and after the fix.”
- “Make it clear which tile this unit can reach and what will happen when I commit. Verify a canceled action as well.”
- “Play the first encounter through real input. Verify pause and retry, then attach the shortest repro for any failure.”

Game repositories supply their own scenario names, supported controls, target hardware and budgets. See the [research and comparable skills](../../docs/research/game-development-plugin/README.md).

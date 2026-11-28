# Game-development plugin v0.1

Give agents working on existing games three entry points for diagnosing frame performance, changing or reviewing game UI, and verifying playable behavior. The approved first version uses the existing game commands, fixtures and browser or engine tools. [Research and comparisons](../../research/game-development-plugin/README.md)

## Package

- Register `game-development` in `neotherapper-plugins`.
- Put `game-performance`, `game-ui`, and `game-playtest` under the plugin’s `skills/`. Keep each skill and its local references usable as an individual copy.
- Use the existing Claude-compatible marketplace and manifest for native Claude Code and Codex installation. Reuse the repository’s skill sync and copy paths for other clients.
- Game repositories retain their own scenario names, commands, rules, input support and device budgets. The plugin provides workflows and evidence formats.

## Acceptance

| Request | Expected skill and output |
|---|---|
| Diagnose a hitch that returns every few frames in a browser game | Performance. A measured repro, an identified subsystem, a matched A/B with raw frame work and callback timings, and device/backend proof. |
| Make it clearer which cells a unit can reach before committing a tactics move | UI. A cue and state contract, a before/after view at play zoom, and a real-input check through the outcome. |
| Verify the first encounter and the pause/retry flow from a fixed build | Playtest. Real input through a playable checkpoint, a reproducible issue or explicit result, and a record of which devices and human observations were available. |

Run the marketplace validator, canonical skill sync, portability check and copied installation check. Confirm the current Claude Code and Codex loaders discover all three skills. Gameplay device and human tests are evidence gathered by the installed skills when given an actual game task.

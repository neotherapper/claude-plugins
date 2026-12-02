---
name: game-playtest
description: Verify a playable game build through real input and repeatable scenarios. Use for gameplay smoke tests, regression or acceptance checks, replay verification, and structured playtests of controls, recovery, balance or feel. Report observed outcomes, evidence, failures and untested paths.
---

# Game playtest

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

1. **Select a build and a player task.** Read the game’s instructions and find the owning run and test commands, ready signal, supported inputs and available replays. Pin the build, scenario and starting state. Name the relevant player action and expected result in observable terms.
2. **Play through the real route.** Reach the first actionable state, perform the central verb, and observe an outcome. Exercise pause, retry, save/load, Undo or focus recovery when the task touches it. Use the project’s browser or engine automation and actual input events. Fixture hooks can stage a state or read the result. Record which actions used ordinary game entry and input, fixture or command injection, and replay playback. Replay and injection exercise different paths from live keyboard, pointer, touch or controller input.
3. **Capture state plus presentation.** Compare consequential state at the same event or tick. Inspect gameplay images for Canvas or WebGL and capture motion for effects, aiming or timing. For paired builds, multiple cameras or a staged clock, use [matched captures](references/matched-captures.md).
4. **Separate scripted checks and human observations.** A scripted pass verifies timing, controls, rules and visible state. For clarity, balance or feel, observe an available human reviewer attempting one concrete task from the same state. Record what they did and understood, or mark human feedback pending. Label hardware and emulation. Use [test cases and reporting](references/test-matrix.md) for divergence, saves, purchases, audio or [several games in one run](references/test-matrix.md#several-games-in-one-run).
5. **Close the evidence loop.** Put issues in order of player impact with the smallest reliable repro and the expected and actual outcome. Include a build ID, commands and artifacts. On a fix task, rerun the failing scenario after editing. On a review task, return findings and the tested scope. When project tooling or the target device is unavailable, name the blocked check and use a project-supported fallback if one exists. Continue independent checks and report remaining coverage.

Choose checks based on the requested change and current game behavior. Claims about smoothness need a timing run on the relevant hardware. Claims about feel need a human observation.

An available local model can group or extract findings from captured notes. A verified free coding route can suggest missing cases from a bounded log or fixture. Check each retained finding against its source and keep model suggestions out of the observed results until the scenario runs.

# Reuse and compatibility checks

## Choose an owner

| Candidate | Move when | Keep with the game |
|---|---|---|
| Grid math, geometry, path search, RNG | Units, topology, invalid input and tie outcomes match. The implementation and version can be tested in isolation. | Move costs, ability rules, seed derivation, draw ordering and game-specific numeric assumptions. |
| Asset decoding, caches, rendering instrumentation | A shared dependency and lifecycle contract exist. Test actual inputs and resource disposal through each consumer. | Scene assembly, branded materials, budgets and readiness policy that differs by game. |
| Input, audio, persistence or network adapters | Platform mechanics and lifetime are shared while policies are supplied by the caller. | Remapping, timing, audio priorities, access policies and gameplay rules. |
| Replay harness, save envelope, test scenarios | Storage or harness behavior can be tested without importing either game's rules. | Save data schema, semantic migration, command vocabulary and supported rulesets. |
| Combat, effects, progression, economy or modding | A real game family shares the same mechanics and versioning policy. | Divergent rules, content, balance, feedback and boss or encounter logic. |

Record the dependency from each call site to the proposed capability, which caller handles failure and disposal, and the evidence each needs. Move one behavior-preserving unit first. Reuse an engine or library when its supported feature set and dependencies satisfy the same contract. Check code and asset rights independently before incorporating external material.

## Keep compatibility explicit

- Version persisted state, replay commands, and the simulation or content contract independently when they can change independently. Include the initial seed or RNG state, ordered inputs and any required content version. Define what happens when a required content identifier is removed.
- A save migration produces a valid state for the current rules. A replay may instead need the previous rules and RNG algorithm to preserve outcomes. Test every promised legacy version with an existing fixture. Keep schema, logical state, defaults, and expected outcomes visible.
- Compare stable hashes or canonical state at checkpoints with the same initial state and commands. Define entity and tie ordering explicitly. Exclude render, audio, clock and other transient data from the authoritative hash. On divergence report the first different tick and inspect relevant state. Verify the browser/Node/OS targets actually claimed by the game.
- Test restart and save/load at supported checkpoints, including in-flight states such as a mid-wave save. Where callers can retry or fail partway, test retry and write failure or rollback before advancing to the next change. Test the smallest affected browser or device path for adapters.

Example review prompt: “The same model decoder is imported by two games. Trace both loaders, enumerate supported assets and lifecycle assumptions, then propose a move with a fixture and one boot path per consumer.”

For versioned content identifiers and loader behavior, see Mindustry and Cataclysm's migration examples. [Mindustry SaveVersion](https://github.com/Anuken/Mindustry/blob/master/core/src/mindustry/io/SaveVersion.java) · [Cataclysm content migration](https://github.com/CleverRaven/Cataclysm-DDA/blob/master/doc/JSON/OBSOLETION_AND_MIGRATION.md)

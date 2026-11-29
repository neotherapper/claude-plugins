# Architecture choices

Choose how the game owns state and organizes behavior independently from how it draws and stores that state. Document the direction of dependencies and the meaning of a unit of progress.

| Situation | Starting architecture | Decision evidence |
|---|---|---|
| Small scene-driven action, narrative or puzzle | Engine scenes, prefabs or node composition for presentation. Keep rules that need tests in ordinary functions, resources or focused components. | Verify scene load and unload ownership, dependency injection and a player round. |
| Turn-based tactics, management or puzzles | Validated commands advance a game-owned state. Expose the same rules for previews, AI and play. Keep animations and timers outside turn authority. | Compare predicted and committed outcomes with the same input, including rejection and tie order. |
| Real-time defence and simulation | Separate simulation time from rendering. Process ordered commands and systems on fixed ticks when timing must replay. Let the view interpolate published state. | Replay the same inputs across supported presentation rates and reject or handle long gaps according to the game's policy. Bound catch-up work and measure tick duration. |
| Dense entities with repeated hot work | Profile a matched game state. Try a narrow data-layout or scheduling change first, such as packed arrays, stable queries or less frequent updates. Adopt ECS when its query model and tooling suit the workload. | Measure tick cost, memory and p95/p99 frame pacing. Test schedule ordering, additions and removals, and compare outcomes against the old implementation. |
| Browser worker or native job system | Move a bounded workload with a clear owner across the boundary. Establish message order, buffer ownership, disposal and backpressure. | Measure input-to-result, transfer or clone cost, steady and peak memory, and worker restart or cancellation through the actual browser. |
| Networked play | Choose authority and replication before transport. Server snapshots suit many client/server games. Lockstep suits small command streams with proven deterministic peers. Rollback needs cheap state restore and resimulation. | Exercise late or reordered input, duplicate messages, disconnect and rejoin, and version mismatch. Verify server validation where the server owns decisions. |

## Implementation examples

- Godot recommends configuring independent scenes and explaining their dependencies. Use the owning scene to connect collaborators. [Godot scene organization](https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html)
- OpenRA shares actors, traits and rules across related RTS mods. Factorio documents synchronized command handling and desync evidence. Apply the game-family and deterministic-tick ideas where the requirements match. [OpenRA modding guide](https://github.com/OpenRA/OpenRA/wiki/Modding-Guide) · [Factorio desync guide](https://wiki.factorio.com/Desynchronization)
- Fixed steps and interpolation are independent of storage choices. In browsers, background tabs can suspend animation callbacks. Apply an explicit pause or resync policy instead of accidentally running an unbounded backlog. [Fixed timestep](https://gafferongames.com/post/fix_your_timestep/) · [Browser animation frame](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)
- See GGPO for the input prediction and state save/load needed for rollback. Confirm that the game can replay predicted work without repeating committed sound, progress, or other external side effects. [GGPO](https://github.com/pond3r/ggpo)

## When a language model is part of a game feature

Put model calls at a presentation or authoring boundary. If accepted model output influences a rule, treat it as untrusted input to an explicit command or content validator. Give the game a deterministic default for unavailable models, unsupported locales, timeouts and rejected output. Persist the accepted content and any required versions for replays instead of assuming repeated inference is identical. Check inference latency and memory outside the authoritative tick. [Apple guided game content](https://developer.apple.com/documentation/foundationmodels/generate-dynamic-game-content-with-guided-generation-and-tools)

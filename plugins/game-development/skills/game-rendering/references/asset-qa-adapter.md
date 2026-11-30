# Implement a game adapter for asset QA

Export a default object from a game-owned Node ESM module. The shared runner invokes `configure(values)` from the game’s working directory. Use `parseArgs` option descriptors for additional flags and keep the adapter import free of side effects.

| Configuration member | Contract |
|---|---|
| `shipped`, `validator` | The production GLB path and the pinned Khronos validator module exposing `validateBytes`. |
| `makeCandidate(baseline)` | Return an object containing `bytes` and a short description of the default demo edit. A caller-supplied candidate bypasses this hook. |
| `makeBroken(candidate)` | Return GLB bytes that remain valid but violate one known game contract. |
| `blenderArgs`, `checkOffline(staged)` | Supply optional Blender profile flags. Inspect each named variant's raw `blend` and `validator` findings and throw on unaccepted results. Return optional receipt details. |
| `open(context)` | Return the runtime hooks below. The context provides `out`, `values`, the staged variants, `sha256(bytes)`, `report(name, value)` and `run(program, args, log, options)`. Release partly opened resources if setup fails. |
| `afterPass(out, receipt)` | Optional follow-up such as a review-token benchmark. The renderer has already closed and the machine receipt has been written. |

Each staged variant provides `file`, `bytes`, `sha256`, `triangles`, `validator` and `blend`. The runner verifies glTF errors and input hashes. Game-specific exceptions such as mutually exclusive geometry branches belong in `checkOffline`.

| Runtime hook | Contract |
|---|---|
| `probe(name, entry)` | Load the provided bytes through the actual game loader and return runtime evidence. Implement the same binding check for the broken variant. Keep this hook free of image requests. |
| `isExpectedFailure(error)` | Match the specific missing binding or asset-contract error. A renderer, timeout or startup error must fail the run. |
| `compare(approved, proposed)` | Assert gameplay and asset parity and return named receipt details. |
| `capture(name, entry, expected)` | Capture each valid variant and check it against its expected frame or pose. Return the image paths and camera/pose evidence the composer needs. |
| `sheet(before, after)`, `close()` | Assemble the matched capture sheet and return its absolute path using the `sheet` key. Tear down the browser and server in `close`. |

Use the existing game fixture, material checks and captured-frame comparison. Extract consistent output and process handling into the runner while keeping presentation, engine details and gameplay assertions in the game.

# Diagnosing and measuring game performance

## Pick the next probe

| Symptom | Probe |
|---|---|
| A spike recurs at a predictable interval | Index the slow frames, then profile callbacks with similar cadences. Measure work under the costly callback. Check layout reads after DOM writes, repeated asset/cache setup, synchronous uploads, and work scheduled by tick counts. |
| Frame time rises with crowds | Compare simulation time, entity updates, render submission, draws and GPU passes on matched state. A held pose can help isolate rendering if the visible workload remains comparable. |
| Cost rises with resolution or effects | Change internal render scale at the same camera and gameplay state. Inspect the command or GPU pass capture if the result points to pixel work. Use a separate capture run so inspection overhead stays out of timing. |
| The first shot, spell, scene switch or resume stalls | Compare first and repeated use. Distinguish a fresh browser or graphics context from warm network cache. Record when input became available and check decode, upload, compilation and simulation markers. |
| Pan or motion looks jagged at steady frame intervals | Track screen position or camera transforms alongside render and simulation ticks. Distinguish pose stepping and damping from frame scheduling, material shimmer, and shadow instability. |

## Report the clocks explicitly

- **Frame-start interval** measures the gap between actual callbacks or frame starts. On the web, record whether it comes from callback entry time or the `requestAnimationFrame` timestamp. Neither establishes physical presentation time.
- **App work** is elapsed time for the scoped update and render submission. Record exactly what was timed. Keep GPU execution in its own column and state how queries were collected and invalid measurements rejected.
- **Late frames** use the project’s threshold and report the counted intervals and denominator. Compare the same sample window, active cadence, and workload. At 60 Hz the nominal interval is about 16.67 ms. Long Animation Frames can help diagnose major stalls but Chrome’s 50 ms threshold misses shorter game hitches.
- **Input response** can measure the browser or engine event through the first submitted frame showing the change. Label this an app-side proxy. Physical input-to-display time requires its own measurement.

## Check whether smoothing adds delay

Keep the same inputs and simulation events. Compare continuous pose motion at the game’s supported caps and on an irregular callback schedule. For a change to interpolation, record the age of the rendered pose and app-side time to the first submitted frame that acknowledges input. Keep discrete impacts and other authority on their existing tick and check pause, scene changes or replay seeks where relevant. Record the actual observed cadence for hardware runs.

For portable exports, keep one row per frame with run ID, frame or event index and interval, work and GPU durations in milliseconds where available. Keep a missing interval or unsupported GPU measurement empty and retain sample counts per metric. Break late-frame streaks between runs and use the same percentile method for baseline and candidate.

## Check burst and recovery phases

Compare the same scenario in its quiet, hardest and recovery phases. Keep deterministic work counts such as active entities, updates, allocations or draw submissions with each phase's timing tails. If changing update cadence or putting inactive work to sleep, assert equivalent authoritative outcomes when entities wake, become blocked or return after a transition. Hold power mode and pacing stable. Record battery or thermal state where available. For GPU timers, record feature support, precision and capture flags. Use a separate ordinary run for representative pacing when debugging tools change the workload.

## Worked example

In an anonymized local example, a defense game appeared to hold roughly 60 fps, but the raw trace showed over-budget CPU work every seventh replay frame. Stage timings and a CPU profile located the work under a periodic HUD refresh. A rules query looked up terrain through a new presentation snapshot and missed a cache keyed by the simulation object. The refresh rebuilt terrain and the pathfinding map. The fix shared the existing terrain with the snapshot and kept the same HUD refresh cadence. A regression checked terrain identity across updates. The final check compared replay outcomes and counted recurring over-budget frames in fresh matched runs.

## Qualify matched benchmark pairs

- Before collecting samples, record the requested count and window, warm-up, order, and any project-defined quiet, power or thermal criterion. On a shared machine, sequence the timing runs apart from builds, unit suites, captures and other known competing jobs. Record host conditions around both arms and mark any known interruption in the run log.
- Compare build and replay identity, outcome, measured window and relevant workload for each pair. A quiet timing claim uses pairs whose two arms both meet the qualification. Keep each rejected pair and its reason in the raw log. Retry only the missing pairs when comparable conditions return. Keep optional profiling or GPU-query passes separate when they change pacing.
- Report the number of qualifying pairs and frames per arm, and how the supplied counts relate to the requested runs. If some runs are still pending, report the completed qualified result as preliminary and name the missing repetitions or coverage. Keep mixed-load diagnostics available with their own label.

## Tool references

- Browser CPU, layout and memory. Use the browser's Performance and Memory panels, or its compatible CLI or MCP skill if installed and the project permits it. [Chrome Performance](https://developer.chrome.com/docs/devtools/performance) · [Memory diagnostics](https://developer.chrome.com/docs/devtools/memory-problems) · [Chrome DevTools CLI/MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)

- Active work and paced platform measurements. [Factorio sleeping entities](https://www.factorio.com/blog/post/fff-148) · [Factorio frame pacing](https://www.factorio.com/blog/post/fff-261) · [Chrome WebGPU developer features](https://developer.chrome.com/docs/web-platform/webgpu/developer-features)

- Web frame scheduling and attribution. [MDN animation callbacks](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame) · [Chrome Long Animation Frames](https://developer.chrome.com/docs/web-platform/long-animation-frames)
- Browser GPU queries and graphics inspection. [Khronos WebGL timer queries](https://registry.khronos.org/webgl/extensions/EXT_disjoint_timer_query_webgl2/) · [Spector.js](https://github.com/BabylonJS/Spector.js)

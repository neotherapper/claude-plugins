---
name: game-performance
description: Diagnose or improve performance in a playable game. Use for recurring hitches, uneven frame pacing, low FPS, input delay, slow first actions, GPU or draw-call cost, asset streaming stalls, and performance regressions. Profile a reproducible workload and verify a focused change on a matched run. For ordinary website performance, use web performance guidance.
---

# Game performance

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

1. **Get a repeatable symptom.** Read the game’s project instructions and find its engine, normal build and launch commands, replay or stress fixture, quality settings, and target budgets. Choose a short segment that includes the reported hitch or relevant dense phase. Freeze the baseline commit and the scenario’s seed, inputs, camera, viewport and render scale. If no replay exists, record the shortest reproducible action sequence and check that both runs reach comparable state.
2. **Measure before editing.** Record the device, renderer/backend, browser or build type, active refresh or cap, and cold or warm state. Measure callback or frame-start intervals and app work separately. Save the raw timings and the action or frame index where the symptom occurs. Collect supported GPU measurements in a separate run if they disturb pacing. Keep screenshots, video encoding and heavy profiling out of benchmark runs.
3. **Attribute the cost.** Start with the subsystem that coincides with the slow frame. Measure simulation, UI/layout, render submission and relevant GPU passes before changing them. Keep draws, entities and camera fixed while reducing render scale to test pixel cost. If intervals look steady but movement still judders, compare pose changes against simulation ticks and input timing. Use the [diagnosis and timing reference](references/diagnosis.md) for specific probes and an example of recurring HUD work.
4. **Change one cause and repeat.** Preserve rules, input timing, visual cues and quality unless the task changes them. Run the same scenario and alternate before/after order when practical. Verify comparable conditions, workload and outcome. For quiet-host tests or repeated A/Bs, [qualify pairs before aggregating](references/diagnosis.md#qualify-matched-benchmark-pairs). Add a deterministic regression for a stable causal assertion.
5. **Return the proof.** Give p50, p95 and p99 intervals and work time where captured, late-frame counts at a stated threshold, the worst interval, and the relevant work or GPU measurements. Include sample count, build IDs, settings, real device/backend, and links to the replay, trace or timing data. State which measurements use emulation, a software renderer, or an app-side latency proxy. Describe remaining unmeasured targets and the cost or quality trade-off.

Use the game’s current budget for acceptance. A mean FPS figure can stay flat with recurring spikes. Separate steady-state measurements from boot, first use and resume when those are the reported symptoms.

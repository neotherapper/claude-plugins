# Blender asset QA

Use one project command to validate a baseline and candidate, then produce a small visual review. Start with the owning project's exporter, asset manifest, loader and review fixtures. Use Blender's batch checks or the installed Blender asset QA skill when available. Pick checks and tolerances that fit the asset and its contracts.

1. **Stage the inputs.** Accept explicit baseline and candidate paths so the same command works on the next edit. Pin the asset ID, source/export path, target tier and expected change. Stage copies and record hashes for the exact runtime bytes. Keep the original assets intact when creating a deliberate failure case.
2. **Check source and export.** Run the project’s headless Blender asset checks and validate the final GLB with a glTF validator. Verify evaluated bounds, units, orientation, materials, needed attributes and mesh or texture budgets. For a rig, check relevant weights, joints and clips. For an export containing mutually exclusive variants, run overlap checks on each reachable visibility set. Confirm the runtime activates those same sets. Record project-specific exceptions with the affected objects and reasons.
3. **Assert the active runtime binding.** Use the owning loader or renderer and require the intended asset rather than a fallback. Check material/texture bindings, scale and required nodes or shader attributes. For a held weapon, verify the grip, shaft direction and any authored tip in runtime poses using the project's tolerances. For an articulated asset, use its own pivot and visibility contract. A format validator or headless scene check can establish structure. Use the actual renderer for appearance and material response.
4. **Prove the gate.** Require valid inputs to pass. Try a staged copy with a required attachment, material binding, or equivalent runtime contract broken. Prefer a well-formed export if the goal is to prove the runtime check. Confirm it fails at the expected assertion before requesting images. Verify gameplay rules or hit timing separately when a change affects them.
5. **Capture matched evidence.** After the checks pass, make one labelled before-and-after sheet from the real renderer. Fix camera, lighting, tier, resolution and sampled poses. Verify the tick or pose and projected asset position on the captured frames so the crop shows the same object in both arms. Hold pointer and hover stable when they affect the scene. Keep raw logs, frames and exact scene or replay on disk. A static prop often needs one gameplay view and a detail crop. Sample a rig at relevant poses such as idle, windup, contact and recovery. Add a short replay for motion, cue timing or transitions. Add a target workload when mesh, LOD, material or shadow costs may change.

Return one short summary with the inputs, active asset proof, budget deltas, failed checks or accepted warnings, and paths to the receipt and sheet. Read a targeted log or crop if the gate fails or the sheet leaves a question unresolved.

## Use the shared runner

From the game’s working directory, use Node 22.18 or newer. Resolve the [runner](../scripts/blender-asset-qa.mjs) against the enclosing skill folder. Set `BLENDER` for a non-default executable and `BLENDER_QA_SCRIPT` to the installed Blender QA script when it is outside the default Codex skill directory. Use the project's pinned Khronos validator through the adapter.

```sh
node /absolute/path/to/blender-asset-qa.mjs --adapter /absolute/path/to/adapter.mjs \
  --baseline /path/to/approved.glb --candidate /path/to/candidate.glb --out /path/to/new-qa-run
```

The runner requires a fresh output directory, checks all three staged files and proves the negative runtime check before capture. Supply both input paths for an authored edit. Omit both to use a demo defined by the adapter. Inspect `pass.json`, `negative.json` and the linked sheet. Use `--negative` to exercise the deliberately broken asset alone and return a failing exit code.

A game adapter exports a default object with `name`, `output()`, optional `options` for Node's argument parser, and `configure(values)`. Configuration provides the shipped path, validator, demo edit, broken-copy edit, offline warning policy and lifecycle for the game renderer. The [adapter interface](asset-qa-adapter.md) lists the hooks and their inputs. Keep the game’s loader, named nodes, pose or state fixtures, tolerances and image composer in its adapter.

## Measure review savings when requested

Give two fresh reviewer runs the same asset change and review question under the same model and settings. Use the existing full screenshots in one arm and the compact sheet with machine results in the other. Compare findings and limitations along with measured input, cached input and output tokens, image counts and wall time. Label review-only results separately from evidence generation and from billing estimates.

---
name: game-rendering
description: Diagnose and improve game rendering, including lighting, materials, shader or texture shimmer, shadows, VFX, and graphics tiers. Use also for Blender game asset QA, GLB import, and reviewing changed models, weapons, or rigs at the gameplay camera.
---

# Game rendering

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

1. **Locate the active rendering path.** Read the game’s project instructions and installed engine or renderer. Locate the scene, material/layer owner, import route, quality tiers and any existing visual fixture. Build the baseline and find the symptom at the normal gameplay camera. A graphics issue can come from a material, geometry, lighting, post-processing, or the final composition.
2. **Lock the comparison.** Match the build inputs, scene, seed or state, camera path, lighting, resolution, render scale and tier. For an issue visible during movement, capture a repeatable pan or zoom at play speed. Add an isolated material or asset view only when it helps locate the contributing input. Measure screenshots and clips separately from live frame pacing.
3. **Isolate a single visual change.** Use the smallest controlled probe that distinguishes the likely cause from competing ones. Start from the game’s current renderer, asset pipeline and quality settings. Check the [diagnosis and asset reference](references/visual-checks.md) for shimmer, shadows, transparency, color, model imports and renderer recovery. Evaluate the changed surface alongside the units, targets and warnings that the player needs to read.
4. **Verify the live path and cost.** Inspect the actual renderer, console diagnostics and affected fallback. For a Blender model, weapon, rig or export change, use the [focused asset QA workflow](references/blender-asset-qa.md) to check the exact export before opening visual evidence. Use the owning renderer’s smallest representative fixture and expand into gameplay when the change affects motion, cues, or load. For performance claims, run the project’s checks using the relevant hardware and settings.
5. **Deliver the matched evidence.** Link the baseline and candidate stills or clips and the scene or replay used. Identify the one variable changed, the visible result at gameplay scale, the measured cost and the targets actually checked. For visible feedback changes, verify the relevant game state and input outcome separately from appearance.

Choose checks for the active renderer. Keep Canvas or SVG layers on their own rendering and interaction path. For a performance bottleneck, use frame traces and workload checks. For whether a player interprets a cue correctly, use game UI or playtest evidence.

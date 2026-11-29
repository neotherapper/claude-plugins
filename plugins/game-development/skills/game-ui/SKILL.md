---
name: game-ui
description: Design, change, or review user interfaces inside a game, including HUDs, controls, menus, tactical previews, telegraphs, and combat feedback. Use when players need to read the game state, make a decision, or see what their input did. For general site or app UI, use the relevant frontend guidance.
---

# Game UI

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

1. **Name the player decision.** Inspect the actual scene, normal camera, current UI, input modes and game rules. Describe what the player needs to notice, act on or understand and at which moment. Capture a representative baseline at real play zoom, plus a crowded or constrained view when relevant.
2. **Tie the interface to game state.** Identify the source for preview, accepted or rejected action, and resolved outcome. Show the correct region, target and timing for warnings. Keep a preview, selection and committed command distinct where the game has those states. Preserve the existing input and rules contract unless the task changes it.
3. **Set the visual and input hierarchy.** Spend contrast, size, placement, motion and audio on the most important signal in that moment. In dense scenes, check whether repeated effects obscure the next threat or action. Keep information needed for play available at the target zoom and with ordinary motion and audio settings the game supports. Resolve focus, pointer lock or touch capture when overlays open and close. Consult [review cases](references/review-cases.md) for tactics, action, management and assistive input.
4. **Verify through the actual input path.** Exercise the relevant keyboard, pointer, touch or controller action in the built game. Observe acknowledgement and the resulting state. For canceled, denied or interrupted input, verify focus and transient UI recover correctly where applicable. Check touch targets, safe areas, input-specific prompts and focus visibility where they matter. Use matched screenshots for layout and short motion evidence for effects or timing. If feedback adds meaningful runtime work, use the game’s existing budgets and measure the dense path.
5. **Return evidence of what the player can read.** Identify the build and scene, link the matched frames or clip, and name the input and resulting state you verified. For a readability or feel claim, record how a player interpreted the cue or mark human feedback pending. Separate live input, replay and viewport-only layout evidence. Label emulated touch and physical-device coverage explicitly. When the project’s browser tooling is unavailable, use an allowed fallback or report the blocked check and continue with independent verification.

Treat a valid command, readable feedback and game feel as separate observations. Use the game’s current UI conventions and capture conditions.

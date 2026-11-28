# Playtest choices and report

| Change | Useful scenario and proof |
|---|---|
| New action or combat ability | Use real input from a known state. Check acceptance, timing, hit or miss, cooldown or recovery, and the next possible action. Stage a denied action if it tests a relevant rule. |
| Tactical or turn-based action | Capture focus or selection, preview, confirmation, committed order and actual result. Exercise recovery or Undo if supported. Compare the resulting game state and record command count. |
| Progression or save change | Enter via the ordinary path. Complete a checkpoint, leave and return, and inspect the resumed rules state and UI. Use a fresh save and an existing affected save when compatibility matters. |
| Timings, balance or feel | Freeze the seed, loadout and starting conditions. Record counts, time or success in a repeatable run. If a human plays, record their starting context and what they tried, noticed and could explain. |
| Audio or cue change | Start from a fresh profile and use the actual input that unlocks sound. Check the intended cue, simultaneous feedback, mute and focus/resume where supported. For a loop or layered score, listen through a transition at game volume. Separate playback state, heard output, and audio output that could not be inspected. |
| Visual or input change | Capture the real game view with the relevant input sequence. Check the intended viewport and an alternate one when relevant. A resized desktop view is layout coverage. Record actual touch, controller or physical device coverage separately. |

## Report

- **Build and scenario** — revision, launch/test command, seed or save, browser or engine, device and input method.
- **Result** — passed, failed or pending for the scoped checks. For a failure, include smallest repro, expected behavior, actual behavior and player impact.
- **Evidence** — real input events, fixture or command injection, replay playback, or human observation. Attach the relevant state or event assertions, trace, and screenshots or clips.
- **Remaining coverage** — untested modes, devices, save types, or checks still needed for the feature.

## References

- Browser-game interaction and screenshot checks. [OpenAI Game Studio playtest skill](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/game-playtest/SKILL.md)
- QA scope and playtest report fields. [Claude Code Game Studios QA plan](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/skills/qa-plan/SKILL.md) · [Playtest report](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/skills/playtest-report/SKILL.md)

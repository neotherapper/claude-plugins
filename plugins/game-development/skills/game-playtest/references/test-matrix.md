# Playtest choices and report

| Change | Useful scenario and proof |
|---|---|
| New action or combat ability | Use real input from a known state. Check acceptance, timing, hit or miss, cooldown or recovery, and the next possible action. Stage a denied action if it tests a relevant rule. |
| Tactical or turn-based action | Capture focus or selection, preview, confirmation, committed order and actual result. Exercise recovery or Undo if supported. Compare the resulting game state and record command count. |
| Progression or save change | Enter via the ordinary path. Complete a checkpoint, leave and return, and inspect the resumed rules state and UI. Use a fresh save and an existing affected save when compatibility matters. |
| Timings, balance or feel | Freeze the seed, loadout and starting conditions. Record counts, time or success in a repeatable run. If a human plays, record their starting context and what they tried, noticed and could explain. |
| Audio or cue change | Start from a fresh profile and use the actual input that unlocks sound. Check the intended cue, simultaneous feedback, mute and focus/resume where supported. For a loop or layered score, listen through a transition at game volume. Separate playback state, heard output, and audio output that could not be inspected. |
| Replay divergence | Save the initial state, replay version, seed and ordered tick-stamped inputs. Compare canonical gameplay state at checkpoints, then inspect the first divergent tick and fields. Replay the failing interval from a save when load/restore can affect the result. |
| Paid offer or checkout | Use the platform test flow to confirm price, granted access, denial or cancellation, restore/expiry and refund behavior as relevant. Retry payment events and verify one intended grant per authoritative purchase. Keep sandbox results separate from live sale or settlement evidence. |
| Visual or input change | Capture the real game view with the relevant input sequence. Check the intended viewport and an alternate one when relevant. A resized desktop view is layout coverage. Record actual touch, controller or physical device coverage separately. |

For denied or previewed actions, capture the reason or resulting feedback and compare authoritative state before and after. Presentation may change during a preview. Assert how many rule events a real commit creates. When regenerating audio, keep the source or seed and export settings with the delivered asset. Use waveform or loudness measurements for signal assertions and listen to cue priority and loop seams in the running game.

## Report

- **Build and scenario** — revision, launch/test command, seed or save, browser or engine, device and input method.
- **Result** — passed, failed or pending for the scoped checks. For a failure, include smallest repro, expected behavior, actual behavior and player impact.
- **Evidence** — real input events, fixture or command injection, replay playback, or human observation. Attach the relevant state or event assertions, trace, and screenshots or clips.
- **Remaining coverage** — untested modes, devices, save types, or checks still needed for the feature.

## Several games in one run

Inventory each requested title or mode with its owner, revision, launch command, ready signal, starting fixture, normal input and observable success. Use distinct outputs and browser profiles or ports where they can conflict. When shared-host capacity is unknown, start with one live browser or engine run and parallelize independent source or report work. Increase live concurrency only while the builds and captures remain repeatable. Keep timing sample windows isolated from competing jobs.

Report one row per requested case with pass, fail or blocked status, exact scope and a link to its evidence or shortest repro. A title whose suite passes still needs the named playable scenario when the task asks for it. Inspect the smallest representative artifact for each case before producing a combined report.

## References

- Browser interaction and inspectable traces. Use the project's Playwright package or existing runner. If choosing an agent-operated CLI, consult its publisher's usage skill. [Playwright Trace Viewer](https://playwright.dev/docs/trace-viewer) · [Playwright CLI skills](https://github.com/microsoft/playwright.dev/blob/main/agent-cli/skills.mdx)

- Finding divergence with simulation state and command evidence. [OpenTTD desync workflow](https://github.com/OpenTTD/OpenTTD/blob/master/docs/desync.md) · [Web Audio API](https://www.w3.org/TR/webaudio/)

- Browser-game interaction and screenshot checks. [OpenAI Game Studio playtest skill](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/game-playtest/SKILL.md)
- QA scope and playtest report fields. [Claude Code Game Studios QA plan](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/skills/qa-plan/SKILL.md) · [Playtest report](https://github.com/Donchitos/Claude-Code-Game-Studios/blob/main/.claude/skills/playtest-report/SKILL.md)

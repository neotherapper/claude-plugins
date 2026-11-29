# Screen design and art direction

Use this reference when a playable screen feels like a website, the arena competes with the HUD, a phone layout shrinks the decision area, or the game needs an original interface direction.

## Compose the first playable moment

1. **Capture the real screen.** Start from the normal entry and capture the first actionable state at desktop and the smallest supported play size. Capture a busy state and any screen where the player's job changes, such as selecting a mission, refitting, or reading a result. Mark the focal point, current objective, next action, and where its result appears. Read the screen at the player's actual zoom and distance.
2. **Give every element a job.** Build a per-phase inventory using the table below. Decide what to keep, move, reveal on demand, or remove. Draw a rough composition over a gameplay capture, with the game field, action area, and reachable controls in place. Reframe the camera or change composition on narrow screens when shrinking the wide layout makes targets illegible.
3. **Make a small art brief.** Write one sentence connecting the interface to the game world and the player's role. Choose a display face and a legible gameplay face or numeric style, a simple icon family, semantic colors and their shape or text counterparts, surface treatments, and how cues enter, confirm and clear. Mock up the busiest action and its calm state over light and dark game imagery. Work from the game's original art and transfer observed patterns from reference games. Apply the direction to one working screen before extending it.

| Player need | Default placement | Design check |
|---|---|---|
| Locate a unit, threat, target, route, or valid socket | Scene-anchored marker, world animation, or off-screen direction cue | The effect points to the real location and stays readable over the terrain and at play zoom. |
| Read phase, time, objective, or condition that changes the next move | Stable HUD position near the player's normal gaze | Show the few items that can change the next move. Let the urgent one lead, and preserve the HUD's location when it changes. |
| Build, aim, issue an order, or take a contextual action | Near the selection or in an input-appropriate command strip | Show selection, availability, cost and consequence at the point of decision. Preserve a discoverable alternative for supported input paths. |
| Compare loadouts, choose a map, read a debrief, or change settings | Dedicated screen or intentional overlay | Give each screen its own focal decision. Restore the previous view, selection and focus on return. |
| Learn rare controls or read descriptions, history and advanced stats | On demand or at the first relevant action | Teach a move when the player can perform it. Show the shortcut where the relevant action already lives. |

## Make feedback and controls fit the game

- **Write distinct states.** For the core control, specify default, selected, legal or blocked, committed, and resolved states as applicable. Name the actual event behind each. Give blocked commands a readable reason and keep denial distinct from success. For real-time play, time the warning early enough to act and keep high-priority signals readable during a burst. Confirm a consequential action with a small coherent combination of world response, stable status, animation, or sound. Provide readable equivalents for critical audio, color, or motion cues where needed.
- **Build for each supported input.** Keep keyboard focus, shortcuts and remapped prompts usable. On a phone, reserve safe areas, make common controls reachable, and check no essential target sits under a thumb or overlay. Test simultaneous inputs when play requires them and ensure touch players can discover and use the full intended action. Choose legible controller prompts and predictable focus where gamepad is supported. Keep native HTML controls where their semantics and accessibility help. A browser canvas can supply spatial markers while DOM UI reads the same game state.
- **Use materials, type and motion with restraint.** Carry the game's visual language through the surfaces the player uses, including pause and results. Let status text, numeric values and icons share a readable system. Reapply decoration after verifying hierarchy at actual size. Match cue strength and duration to gameplay importance and use motion or audio to confirm events the player might miss.

## Review one vertical slice

- Compare matched baseline and candidate frames using the same scene, phase, camera, viewport and input mode. For a cramped field, record the visible canvas area as a share of the viewport and separately record where UI overlaps targets, warnings or the aim corridor. Set the target from the scene and expected action. For a camera or composition change, check the world remains readable at the new scale. Record whether the primary action needs scrolling, and whether the player can still see the object it affects.
- Play one complete action with the affected inputs. For a real-time defence game, select a turret, see the range or route preview on the actual terrain, confirm construction, observe resources and the turret, launch, then act on a live warning or refit and return to flight. Include a blocked or canceled choice and compare the dense state with a fresh run. For tactics, try select, target and commit. For management, find and relieve a bottleneck and observe the result.
- Record the build, scene, phase, viewport, input and change in game state. At a live review, give a first-time player a goal and observe what they identify, attempt and think happened. Count missed cues, wrong actions, or time to the first correct action when useful. A screenshot supports composition claims. A clip supports visible timing. Report player interpretation from actual observation and label device emulation explicitly. Keep capture, usability and frame-time findings distinct.

## Developer references

- Wube explains how it documented component behavior and reviewed mockups during a broad GUI refresh. Its train examples show how a preview and a failure explanation can support a complex choice. [Factorio GUI development](https://www.factorio.com/blog/post/fff-277) · [Train interface](https://www.factorio.com/blog/post/fff-280)
- Riot describes prioritizing signals by gameplay impact and matching the apparent boundaries of an effect to what it does. [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)
- Subset explains how the design of aiming, telegraphs and constraints fits the board, with later touch-specific work for mobile. [Into the Breach postmortem](https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf#page=31) · [Mobile release notes](https://subsetgames.com/itb_ae.html)
- Use the text, contrast, input and navigation guidelines to inspect actual game tasks. [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines)

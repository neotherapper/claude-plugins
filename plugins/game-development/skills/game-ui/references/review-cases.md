# Game UI review cases

| Scene | Check in play |
|---|---|
| Tactical preview | At the same board state, focus a target, read a legal consequence such as cover or blocked line, commit and inspect the result. Exercise the existing Undo, cancel or interruption path where it belongs to the task. Check exact command count and whether ghost highlights and focus recover. If the first tap only previews, verify the second tap or separate confirmation on the touch path before comparing it with keyboard. |
| Crowded combat | Compare one blocked or armored hit, one accepted hit, and a burst while a more important warning is active. Verify what each cue communicates at normal camera distance, including with audio off or reduced motion when supported. Keep the warning aligned with the real effect. |
| Production or strategy board | Show a genuine bottleneck and a legal action that affects it. Check that a player can find the constrained component, identify what to do, and tell whether it worked. Validate pan, focus, layering and state indicators in a dense scene. |
| Modal or pause menu | Enter, change focus, dismiss and resume via the relevant input modes. Check pointer lock or input capture, restored focus, pressed-state cleanup and accidental double activation. Include a real narrow view or device when layout is part of the task. |

Before asking a reviewer for preferences, give them the same starting state and observe their first action and explanation. Record where they looked, what they thought would happen, and what they understood after the result. A captured clip demonstrates which cues were rendered. An observed playtest demonstrates how someone interpreted them.

## References

- Threat hierarchy, silhouettes and effect boundaries. [Riot Games on clarity](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)
- Feedback during repeated hits and armor interactions. [Supergiant’s Hades patch notes](https://www.supergiantgames.com/blog/hades-the-nighty-night-update-patch-notes/)
- Playfield and HUD review for browser games. [OpenAI Game Studio UI skill](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/game-ui-frontend/SKILL.md)

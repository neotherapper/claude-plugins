# Combat motion and impact

Start with one existing attack on a repeatable scene. Locate the actor or weapon animation, authoritative attack and hit events, receiver reaction, and world effect. Select one layer for the comparison.

| What the player misses | Smallest useful change |
|---|---|
| Who attacked or when | Block ready, anticipation, contact and recovery poses in the actual game camera. Use an existing aim phase for anticipation when damage resolves immediately. Pivot the torso, arm and weapon first. Use one authored clip when the close view needs deformation. |
| Where the attack landed | Align the main visual contact with the resolved target, direction and footprint. Use a source pose and a distinct target cue for a remote strike. The existing collision and damage times remain authoritative in a visual pass. |
| What the hit did | Give a shielded hit, heavy stagger and confirmed interruption different cues. Keep a boss warning visible until the game stops the action. Group routine crowd feedback so the most important result remains readable. |
| What changed nearby | Start with one surface response, a vegetation bend or a bounded cosmetic prop break. Test path-changing destruction as an explicit rules change with route, state and replay evidence. |

Review the silhouette at the widest supported camera and motion/contact in a close view if the game uses one. Check grip, feet, weapon direction, label overlap and the next input. Keep the reduced-motion cue visible and test with sound or blood effects muted when those settings are relevant. Test one rejected action and one overlapping warning if they can falsify the intended cue.

Compare before/after at the same resolve tick and show anticipation through recovery. For visual-only work, check that hit recipients, health, interruptions and accepted orders match. For cost claims, compare first and repeated use in the busy scene with recording off. Preview animation or reel footage is useful for art review. A paired gameplay capture shows how the asset and rules work together.

[Motion Twin's authored pose workflow](https://www.gamedeveloper.com/production/art-design-deep-dive-using-a-3d-pipeline-for-2d-animation-in-i-dead-cells-i-) · [Blizzard's hit and VFX breakdown](https://news.blizzard.com/en-us/article/23746639/diablo-iv-quarterly-updatedecember-2021) · [Riot's cue clarity principles](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)

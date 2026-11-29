# Planning a playable slice

| Current decision | Smallest deliverable | Useful acceptance evidence |
|---|---|---|
| Should this mechanic exist? | One playable loop with a clear action, pressure or failure and a result. | Observe a first-time player attempting the intended task. Record what they tried, what they understood and whether they continued. |
| Can this game produce the intended experience? | One representative level or turn with the real UI, feedback, asset pipeline and save path where relevant. | Capture the actual built scene and inputs, one target device, one original asset intake and the largest technical or content risk. |
| Will the rules change preserve existing behavior? | One bounded rules change at the authoritative state owner. | Check legal and rejected actions, event order, relevant invariants and the same fixture from a supported old save or replay. |
| Is this balance/content change ready? | One scenario matrix with controlled starting conditions and player-facing target outcomes. | Record pass and fail cases, seed or scenario IDs, and a human observation when the claim is about clarity, challenge or feel. |

## Brief

Keep the brief in the game repo. Include the target player, objective, allowed inputs, scenario and starting state, expected event or outcome, unchanged invariants, affected data versions, build/test commands and artifact locations. Give a new contributor a clean starting build and enough information to reproduce the decision. Capture the specific evidence for an independent review when several agents work in parallel.

Use placeholder assets early. Before multiplying content, run one finish-quality sample through authoring, license/provenance, export, the actual importer and representative gameplay. Retain its source and runtime budgets.

## Sources

- Publisher account of prototyping a public slice with staged player and hardware testing. [EXOR's Riftbreaker retrospective](https://store.steampowered.com/news/posts/?appids=780310&enddate=1610551831&feed=steam_community_announcements)
- Maintaining a game alongside structured player feedback. [Supergiant Hades posts](https://www.supergiantgames.com/blog/9/)

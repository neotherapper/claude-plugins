# Game Development skill usage audit

Reviewed 2 December 2026 against released 0.3.2 at commit `7ee31b5`. This is a targeted sample of eight work sessions, using up to three recent turns per chat and an earlier item page when needed. A successful file read is direct evidence that a session consulted a skill. It does not show which picker action or automatic trigger led to the read. A method consistent with a skill can also come from a project rule, a user brief, or a specialist skill.

## What is in good shape

- Seven entries have distinct ownership for research, production, architecture, performance, rendering, UI and playtest. Published entries range from 370 to 504 words including metadata. All 16 supporting Markdown files are reachable from their own skill entries. The baseline has no broken local link in that graph.
- The loaded guidance agrees with the current Agent Skills convention. Core instructions are small, and reference material and scripts are reached on demand. Keep release, model selection, market research and Blender asset support disclosed by the concrete task.
- Runtime discovery and content can drift independently. On the machine checked, Codex's plugin listing reports 0.3.2 installed and enabled. Claude Code reports 0.3.0 installed and enabled, with the read source at a local marketplace checkout whose folder version is also 0.3.0. A missing recent workflow in Claude Code could therefore be a version issue. This work audits the current packages and leaves active installations on their existing sources. [Agent Skills specification](https://agentskills.io/specification) · [Claude Code skill lifecycle](https://code.claude.com/docs/en/skills)

## What the sessions show

| Sample | Observed use or output | What it changes in the skills |
|---|---|---|
| Last Stand | Read game-research and both the gameplay and reception references for a comparison that asked for reviews. For a roster decision it read game-production and the playable-slice reference. Its animation pass pinned the served builds, kept the wave and hit tick identical, and separated the frame-locked camera comparison from the touch checks. | Keep narrow phase and evidence routing. Record served build identity, per-camera pairing, clock and distinct input coverage on one short optional playtest page. |
| Outpost Siege | The report separated one confirmed quiet pair from mixed-load timing. Other jobs raised load during the requested repeat. The original task remained partially verified. | Specify the planned count and host conditions before the run. Qualify both arms per pair, keep the rejected data with reasons and rerun only the missing pairs. |
| X-Morph | Read rendering, performance and playtest together, alongside the local Babylon guidance. Ran distinct baseline visual and timing passes for the same Follow view. | Route from the requested evidence and use the smallest applicable reference. Preserve separate capture and measurement. |
| space-defence | Read the game UI entry and local tool guidance. The fitting work returned matched comparison evidence and scoped gameplay checks. | The UI skill's current decision and input flow is useful. Leave screen design as an optional reference. |
| bad-north | Read UI, playtest and rendering in one command for a campaign-chart interface pass. Used a baseline fixture and checked the selected route. | When the primary task is finding and committing a route, start with UI and add replay evidence if required. Give a combined task a clear lead skill. |
| Rune Muster and Glory of the Spear | Rune Muster ran Blender pose QA through a local Blender tool. Glory of the Spear read the Blender animation specialist and the existing motion research, then compared Alexander against a matched attack outcome. | Preserve specialist ownership of isolated Blender actions. Disclose the game's contact, path and replay checks when the asset moves into play. |
| gameapp | Used the web design and capture workflow for the public editorial site, including narrow screenshots and keyboard checks. | Keep the distinction between an in-game UI and a site that documents games. |

This sample confirms direct published-plugin reads in four of the eight sessions. It is not a census of invocation or a comparison of model token usage. The other sampled outputs validate useful practices without establishing that a game-development skill supplied them.

## Changes for the next candidate

- Game playtest teaches a compact manifest and one paired capture per required view. Its test matrix gains a per-title ledger for a batch of smoke tests.
- Game performance adds pair qualification to the existing diagnosis reference. It keeps the workload, the raw timings and temporary host interference visible together.
- Game rendering routes weapon pose, hit reactions and world responses to one short reference. It prioritizes game-camera proof and the resolved outcome.
- Game research makes reception and market work conditional on the requested scope. The plugin README names the lead skill and includes version and source checks.

Keep larger roadmap, performance-tool and character-production drafts outside this audit until their respective changes are reviewed. Keep release identifiers with the tested package. A local candidate and the installed release are different evidence.

## Verification scope

- The seven core entries changed from 3,061 to 3,022 words in total including metadata. The two added supporting files take the reachable set from 16 to 18. Ordinary tasks still start with an individual skill, and its reference is conditional on the requested proof.
- A read-only agent checked the released text against three cases drawn from the handoffs. It proposed sensible plans for paired mobile captures, interrupted quiet timing and a batch of twelve game checks. It had to infer served-build checks, partial-pair handling and host isolation. A separate agent using the revised text routed to the matched capture reference, the pair qualification section and the batch ledger directly. It also kept a mechanics-only research prompt out of the market reference. The candidate review raised a remaining shared-host scheduling ambiguity, which the batch reference now resolves with a single-run starting point when capacity is unknown.
- This tests how easily two agents reached the intended instructions. Both built sensible plans. Establishing fewer tokens or faster delivery would require repeated runs on the same fixtures, with the same model and tool versions and the same output acceptance criteria.

---
name: game-production
description: Plan or implement an original game's playable prototype, vertical slice, core rules or progression, release candidate, or maintenance update. Use when deciding a milestone, preserving saves and replays across a rules change, planning game monetization or a purchase flow, or preparing a rollout or rollback. Use specialist workflows for isolated editor setup, asset authoring, rendering, performance, UI or playtest tasks.
---

# Game production

> Paths in this skill are relative to the folder that contains this SKILL.md. Resolve them to absolute paths before reading a file or running a script.

1. **Choose the current decision.** Read the game's instructions, current playable build, design decisions and target platforms. State the player outcome, largest uncertainty and smallest useful deliverable. Use [planning a playable slice](references/playable-slice.md) for game concept, rules, content and milestone decisions. Use [game monetization](references/monetization.md) for revenue models, paid offers and purchase lifecycle evidence.
2. **Pin the working contract.** Identify where rules, presentation and distribution are owned. Record the normal build, one player task, current save/replay support, acceptance budget and any scope boundary the stakeholder set. For shared work, give the implementation and verification a named artifact or revision.
3. **Build or review the smallest complete change.** Exercise the ordinary player path with the existing engine. When rules or progression change, verify relevant invariants, rejected input and supported legacy behavior using a pinned fixture. For asset or rendering issues, choose the matching specialist and verify its output in the assembled slice.
4. **Check the candidate or maintenance path.** When release, migrations, hotfixes or rollback are in scope, apply [release and maintenance checks](references/release-maintenance.md). Run the actual packaged or deployed artifact in the intended environment when authorized. Record build and data-schema compatibility before attaching a promotion decision.
5. **Leave a decision the owner can verify.** Report the exact playable build, brief or patch, expected and observed outcome, artifacts, device and save coverage, and the remaining decision. If a human review or target is needed, record that evidence gap alongside completed checks.

Use the reference for the active phase. When choosing a local, free or hosted model for a game task, consult [model selection and verification](references/model-selection.md). Keep scene budgets, engine commands, platform approval and release responsibilities in the owning project.

For testing audience demand, promoting a playable build or evaluating acquisition spend, use `game-promotion` when available. Pass along the tested build, what is currently playable and any launch dependencies.

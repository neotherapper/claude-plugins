# Game release and maintenance

1. **Identify the candidate.** Record revision, artifact ID, data schema, target, channel and launch steps. Assign an owner and evidence for required review, update obligations and paid products on each target channel. For commerce changes use [game monetization](monetization.md). Retain the prior artifact and a known initial state. For a hotfix, reproduce the report on the affected shipped build first.
2. **Exercise the normal route.** Run first launch, one complete player task and the affected retry, resume or install path. Use an actual candidate package or permitted preview on the target, plus a focused soak if startup, streaming or resource lifetime changed. Record device, inputs and unresolved targets.
3. **Test data compatibility.** Use an untouched fixture from each affected supported version and one new save. Verify migrate, load and reload with meaningful state checks. For replays, verify deterministic ordering and state at a named checkpoint. Exercise a failed or interrupted conversion if it affects save safety.
4. **Name the recovery path.** Record which data versions the prior build can open. If the candidate changes compatibility, demonstrate the supported backup restore or forward repair with scratch data. Mark the operational signal that would call for a hold or rollback.
5. **Attach the release decision.** Record inspected build/channel, accepted coverage, known issues, compatibility notes and owner. Use the project's release controls for external publication. For later reports, retain the exact build and shortest evidence needed to reproduce the problem.

## Sources

- Release channels and staged access. [Steam Playtest](https://partner.steamgames.com/doc/features/playtest) · [Steam branches](https://partner.steamgames.com/doc/store/application/branches)
- Save conversion and recorded migrations. [Factorio release compatibility](https://www.factorio.com/blog/post/fff-444) · [Factorio data lifecycle](https://lua-api.factorio.com/latest/auxiliary/data-lifecycle.html)

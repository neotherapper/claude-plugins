# Gameplay, art and production

Use this reference for a feature inventory, a close reading of a mechanic or presentation, or an investigation into how a game was built.

## Inventory the shipped game

- Build a feature ledger by platform, edition and time. Start from store capabilities, official manuals, patch notes and menus, then inspect a representative playable build or recorded sessions. Include modes, tutorial, levels or world structure, characters or factions, progression, economy, difficulty, settings, controls, accessibility, localization, saves, offline behavior, multiplayer and cross-play, DLC, modding, events, and platform integrations where applicable. Separate base, optional, retired and announced features. Record confirmed availability per platform.
- Use official sources to enumerate visible content. When the list is large, link the versioned catalog and summarize families and counts. Record what was inventoried, what was exercised in play and which subfeatures, late-game paths or platforms remain open. Give exact paths through onboarding, the central loop, a loss or recovery, and at least one later state when accessible.
- Describe a mechanic as **input → rule or constraint → state change → feedback → player consequence**. For systems, include resources, feedback loops, failure, progression and viable tradeoffs. Quantify timings, ranges, costs or probabilities only when exposed, measured with a reproducible method, or confirmed in versioned code. If one playthrough shows one outcome, record the observed case and leave general rules open.
- Capture the build or video timestamp, input and conditions behind an observation. Distinguish hands-on play, independently recorded gameplay, official gameplay and promotional or cinematic footage. For release claims based on a demo or preview, seek a current build or changelog.

## Describe art direction at play distance

- When no build or gameplay recording is examined, download and view the store screenshots and frames from an official trailer before writing about art or UI, and label them promotional. A section written from store text alone is marked partial.
- Compare at least two representative scenes or states when available. Document camera and composition, visual hierarchy, silhouette, scale, palette and value, lighting, materials, environment, character and animation language, VFX, HUD and typography, and how those choices affect readability.
- Listen to gameplay and compare the soundtrack or credited audio where available. Note music cues and transitions, combat or UI audio, spatial or ambient cues, voice coverage, and their role in feedback and mood. Use captions, credits and timestamped examples. Record whether the mix is heard in context.
- Keep observations, designer intent and technique separate. A shot can show a soft shadow or strong rim light. Attribute intent to an interview and implementation to a technical source or direct measurement. Record art, audio and asset-pipeline claims with the date and scope they were described for.

## Establish how it was built

- Some store pages show an age check before mature content. Read the store's public data API instead, which for Steam is `appdetails` with its content descriptors, media and DLC lists. Send no age-check or other cookies, and change no headers. Record a site that refuses a plain request as unavailable and use another source.
- Start with credits, studio or publisher posts, conference talks, technical interviews, production diaries, SDK or engine case studies, and authorized public source. Follow named tools and contributor roles back to original statements. Search early prototypes, postmortems, patch retrospectives and versioned source for changes across development.
- Check engine and version by platform, languages, renderer and graphics APIs, simulation or physics, networking, middleware, asset and audio pipeline, teams and outsourcing, production timeline, testing, build and release workflow, and live operations when documented. Retain the dates and scopes of statements. An engine used in a portfolio piece or the technology serving the game's website establishes only that context.
- For open source, pin a commit/tag, link the relevant file or build configuration, and check the separate code and asset licences. When source is unavailable, use disclosed information or authorized public runtime observations and label inferences with their rationale. Record which important parts of the stack remain unknown.
- For recommendations, describe the reusable decision or design problem in plain terms. Give an original experiment with an input, an expected player-visible effect and a check. Use independently created presentation, content and assets, or verified licensed materials where appropriate.

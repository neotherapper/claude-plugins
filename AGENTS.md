# neotherapper/claude-plugins — Agent Instructions

This repository contains AI agent plugins that work across Claude Code, OpenAI Codex, OpenCode,
Google Antigravity, and AWS Kiro (plus Gemini CLI, GitHub Copilot, Cursor, and Windsurf).

## Where your skills are (by tool)

The canonical skills live under `plugins/<plugin>/skills/<skill>/SKILL.md`. Each tool also sees
them at the top-level path it scans (via symlinks kept in sync by `scripts/sync-skills.sh`):

- **Claude Code** — auto-discovered from each plugin via the marketplace.
- **Codex, OpenCode, Antigravity, Cline, Cursor, Gemini CLI, Copilot** — `.agents/skills/<skill>/SKILL.md`.
- **Kiro** — `.kiro/skills/<skill>/SKILL.md`.
- **Pi, and any other harness** (DeepSeek, Roo, Goose, Windsurf, ...) — not in this repo's symlink
  farm; Pi reads `.pi/skills/<skill>/SKILL.md`, which is wherever
  `npx skills add neotherapper/claude-plugins` put it (the CLI's per-agent path), or the folder
  the user copied from `plugins/<plugin>/skills/<skill>/`.

Skill folders installed with the `skills` CLI are real, self-contained copies at the path above.
Paths inside a `SKILL.md` are relative to the folder holding that `SKILL.md`; resolve them to
absolute paths before reading a file or running a script.

- **beacon** — `site-intel` and `site-fleet` read `../site-recon/…`; they need `site-recon`
  installed alongside.
- **draftloom** — `eval` reads `../draft/…` (the scoring rubric and agent prompts); it needs `draft`
  installed alongside.
- **Agent prompts** (draftloom `draft/agents/`, idea-forge `evaluate/agents/`) — where a skill
  dispatches a Claude Code plugin agent your harness lacks, spawn a subagent with that prompt file
  (absolute path), or run it inline if subagents are unsupported.
- **paidagogos** — lesson and path rendering needs the `visual-kit` renderer (Claude Code plugin or
  a repo clone). `paidagogos-micro` presents the lesson as Markdown in chat without it. Tell the
  user what is missing when a skill needs it.

Match a skill by its `description` and follow it when it applies. Full settings/files matrix and
per-harness install commands: `docs/platform/multi-tool-support.md`.

## Available Plugins

### paidagogos — Structured Lesson Teacher

Skills in `plugins/paidagogos/skills/`:

| Skill | Path | When to activate |
|-------|------|-----------------|
| `paidagogos` | `plugins/paidagogos/skills/paidagogos/SKILL.md` | User asks to learn a topic, wants an explanation, or says "teach me X" |
| `paidagogos:micro` | `plugins/paidagogos/skills/paidagogos-micro/SKILL.md` | User specifies `/paidagogos:micro` directly, or router routes a single-concept request here |
| `paidagogos:path` | `plugins/paidagogos/skills/paidagogos-path/SKILL.md` | User wants a whole learning path or roadmap rather than one lesson — "I want to become X", "show me the curriculum", `/paidagogos:path` |

### beacon — Site API Surface Mapper

Skills in `plugins/beacon/skills/`:

| Skill | Path | When to activate |
|-------|------|-----------------|
| `site-recon` | `plugins/beacon/skills/site-recon/SKILL.md` | User asks to analyse a site, map API surfaces, research a URL, or runs `/beacon:analyze` |
| `site-intel` | `plugins/beacon/skills/site-intel/SKILL.md` | User asks about a previously researched site, or asks questions about `docs/sites/{site}/research/` files |
| `site-fleet` | `plugins/beacon/skills/site-fleet/SKILL.md` | User asks to recon MULTIPLE sites, or runs `/beacon:fleet` |

### aegis — Passive Vulnerability Coverage

Skills in `plugins/aegis/skills/`:

| Skill | Path | When to activate |
|-------|------|-----------------|
| `site-security` | `plugins/aegis/skills/site-security/SKILL.md` | User asks to scan for vulnerabilities, check CVEs, security coverage, or runs `/aegis:scan` |

### idea-forge — Ideas and Product Plans

Skills in `plugins/idea-forge/skills/`:

| Skill | Path | When to activate |
|-------|------|-----------------|
| `generate` | `plugins/idea-forge/skills/generate/SKILL.md` | User wants new ideas from the research already in the idea vault |
| `evaluate` | `plugins/idea-forge/skills/evaluate/SKILL.md` | User asks whether a specific idea is worth building |
| `product-plan` | `plugins/idea-forge/skills/product-plan/SKILL.md` | User asks to plan an app, game or channel, update a plan, run an experiment, or asks "what needs me" |

## Intent → Skill Mapping

When the user's request matches any of these patterns, load and follow the corresponding skill:

| User intent | Skill to activate |
|-------------|------------------|
| "teach me [topic]" | `paidagogos` |
| "explain [topic]" | `paidagogos` |
| "how does [topic] work" | `paidagogos` |
| "I want to learn [topic]" | `paidagogos` |
| "what is [topic]" (learning context) | `paidagogos` |
| "quiz me on [topic]" | `paidagogos` |
| "/paidagogos serve" | `paidagogos` (start visual server) |
| "I want to become [role]" / "roadmap for X" | `paidagogos:path` |
| "show me the curriculum" / "what should I learn next" | `paidagogos:path` |
| "show me all roadmaps" / "what curricula exist" | `paidagogos:path` (renders the index) |
| "analyse https://..." | `site-recon` |
| "research this site" | `site-recon` |
| "map the API surface of..." | `site-recon` |
| "what endpoints does X have?" | `site-recon` (new) or `site-intel` (if already researched) |
| "find the API for..." | `site-recon` |
| "tell me about [known site]" | `site-intel` |
| "load the research for..." | `site-intel` |
| "what did we find on..." | `site-intel` |
| "recon these sites" | `site-fleet` |
| "run beacon over this list" | `site-fleet` |
| "scan my site for vulnerabilities" | `site-security` |
| "what CVEs does X have" | `site-security` |
| "security coverage for..." | `site-security` |
| "check my site's security" | `site-security` |
| "/aegis:scan" | `site-security` |
| "find ideas in [domain]" / "what could I build in X?" | `generate` |
| "is this idea worth building?" | `evaluate` |
| "plan this app" / "plan this game" / "plan my channel" | `product-plan` |
| "update the plan for..." | `product-plan` |
| "new experiment for..." / "close the experiment..." | `product-plan` |
| "what needs me?" | `product-plan` |

## Execution Rules

1. If a skill applies, **you must load and follow it** — do not summarise or shortcut it
2. Skills define a mandatory phase sequence — do not reorder phases
3. All tool names in skills use Claude Code conventions; adapt to your platform:
   - `Read` → `read_file` (Gemini) / `view` (Copilot) / native file tool (Codex)
   - `Bash` → `run_shell_command` (Gemini) / `bash` (Copilot) / native shell (Codex)
   - `Grep` → `grep_search` (Gemini) / `grep` (Copilot)
   - `WebSearch` → `google_web_search` (Gemini) / `web_fetch` with search URL (Copilot)
   - `Task` (subagent) → `spawn_agent` (Codex) / not supported (Gemini — run sequentially)

## Output Convention

Site-analysis output goes to `docs/sites/{site-slug}/{module}/` (beacon → `research/`, reframe → `redesign/`). Never write site-specific data into the plugin directories.

## Anti-Rationalizations

| Rationalization | Reality |
|----------------|---------|
| "This site is simple, I can skip phases" | Simple sites still have hidden endpoints. Run all phases. |
| "I already know the framework, skip fingerprinting" | Version matters — wrong version = wrong tech pack |
| "OSINT is overkill for this" | Phase 9 regularly finds subdomains and historical endpoints missed by all other phases |
| "I'll skip the browse plan and just open the browser" | Unplanned browsing misses systematic coverage. Always compile the plan first. |

## Plugin Development

This repo is also a plugin-building workspace. The following plugins are active here — project-level plugins are configured in `.claude/settings.json`; the last two are globally active:

- **`plugin-dev@claude-plugins-official`** — scaffolding, skill/command development, validation agents
- **`agent-skills@addy-agent-skills`** — spec, planning, browser testing, API design, incremental implementation
- **`superpowers@claude-plugins-official`** — brainstorming, planning, TDD, debugging (globally active)
- **`skill-creator@claude-plugins-official`** — create and iterate on skills (globally active)

The **chrome-devtools MCP server** is wired via `.mcp.json` for live browser testing.

### Plugin Development Intent → Tool Mapping

When the user's request matches any of these patterns, use the corresponding tool:

| User intent | Tool to use |
|-------------|-------------|
| "spec out this plugin" / "I want to build X plugin" | `agent-skills:spec-driven-development` skill |
| "break this into tasks" / "plan the work" | `agent-skills:planning-and-task-breakdown` skill |
| "create a new plugin" / "scaffold this plugin" | `plugin-dev:/create-plugin` command |
| "write a skill for X" | `plugin-dev:skill-development` skill |
| "write a command for X" | `plugin-dev:command-development` skill |
| "validate this skill" / "review this skill" | `plugin-dev:skill-reviewer` agent |
| "test this in the browser" / "check browser output" | `agent-skills:browser-testing-with-devtools` skill + chrome-devtools MCP |
| "design the API / interface for this plugin" | `agent-skills:api-and-interface-design` skill |
| "implement this incrementally" | `agent-skills:incremental-implementation` skill |
| "create a skill" / "write a new skill" | `skill-creator:skill-creator` skill |

### Execution Rules (Plugin Development)

1. When a plugin-building intent matches the table above, load and follow the mapped skill before doing any implementation work
2. The chrome-devtools MCP is available for browser testing — use it via `agent-skills:browser-testing-with-devtools`, not directly
3. All new plugin code goes in `plugins/<plugin-name>/` — never in `docs/` or project root
4. Specs for new plugins go in `docs/superpowers/specs/` before any implementation begins

## Agent skills

### Issue tracker

Issues live as GitHub issues in `neotherapper/claude-plugins`, driven by the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five canonical triage roles, each label string equal to its name. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context — `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

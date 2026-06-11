# Cross-Platform Guide (Claude Code vs Codex)

> paper-suite targets both Claude Code and Codex. This file documents
> the runtime differences, the install paths, and the packaging
> metadata each platform expects.

## TL;DR

| | Claude Code | Codex |
|---|---|---|
| Install path | `python install.py --target claude` or copy a skill folder to `~/.claude/skills/<name>` | `python install.py --target codex` or copy a skill folder to `~/.codex/skills/<name>` |
| Frontmatter | `name` + `description` | `name` + `description` + `metadata:` (recommended) + `allowed-tools:` |
| Tools | Native tool calling (`Read`, `Write`, `Bash`, etc.) | Native tool calling; **must declare `allowed-tools:` to enable WebSearch / Bash in vendored skills** |
| Subagent dispatch | Native `Task` tool; subagent `.md` files act as role prompts | Inline role-prompt execution; subagent `.md` files still readable, but no automatic dispatch |
| Hooks | `SessionStart`, `SubagentStop` (optional) | Disabled by default; not used |
| Slash commands | `/ars-plan`, `/deck-outline` — registered from `commands/*.md` | Not native; emulate as `ars-plan` plain aliases |

## Install

### Claude Code (any version)

```bash
# One skill
cp -R paper-suite/writing ~/.claude/skills/writing
cp -R paper-suite/figure  ~/.claude/skills/figure
cp -R paper-suite/ppt     ~/.claude/skills/ppt

# Or the auto-installer (recommended)
cd paper-suite
python install.py                    # auto-detect
python install.py --target both
python install.py --only paper-suite       # router only
python install.py --only writing
```

Claude Code reads each `SKILL.md` directly. The frontmatter `description`
is what the router matches against user prompts.

### Codex (1.x+)

```bash
# Same install path: copy into ~/.codex/skills/
cp -R paper-suite/writing ~/.codex/skills/writing
cp -R paper-suite/figure  ~/.codex/skills/figure
cp -R paper-suite/ppt     ~/.codex/skills/ppt
```

Codex additionally reads the `metadata:` block in frontmatter:

```yaml
metadata:
  version: "0.2.2"            # Codex uses this to invalidate stale cache
  codex_adapter: true         # tells Codex the skill is codex-aware
  upstream_suite: "paper-suite/writing"   # provenance
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Bash(python *)
```

**Without `allowed-tools:`, Codex may restrict your skill to read-only
operations** — even if your SKILL.md body says "run this Python script".
Always include `allowed-tools:` when the skill needs Bash / WebSearch.

## What paper-suite does the same on both platforms

- All `SKILL.md` frontmatter includes `metadata:` and `allowed-tools:`
- `agents/openai.yaml` exists for the suite and the three installable top-level skills
- `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json`, and `.claude-plugin/marketplace.json` are included for marketplace-style packaging
- All academic layout templates and writing sub-skills
  produce real text or real files (no API calls, no network)
- `install.py` is platform-agnostic: it copies the right folder to the
  right `~/.X/skills/` path and skips generated artifacts
- `figure_venue.apply_venue(venue, backend='python')` produces real,
  editable SVG via matplotlib's headless `Agg` backend

## What differs

### Subagent dispatch

Claude Code supports the `Task` tool for parallel subagent invocation. We do
not use it: each sub-skill's SKILL.md is a single role prompt that the agent
follows in-line.

Codex similarly runs role prompts in-line. The `agents/*.md` convention
(used by ARS v3.11, Imbad0202) is preserved as documentation, but Codex
does **not** auto-dispatch. If a user explicitly says "run in parallel",
the agent may decide to spawn subagents, but that is an emergent
behavior, not a hard guarantee.

### Hooks

We do not ship `hooks/hooks.json`. Hooks are Claude Code's mechanism for
running shell on `SessionStart` / `SubagentStop`. Codex disables hooks by
default; we explicitly do not declare any.

If you want hooks, add a `.claude-plugin/hooks/hooks.json` at the repo
root. The Codex adapter is happy to ignore it; Claude Code will pick it up.

### Slash commands

Claude Code picks up `commands/<name>.md` files as `/<name>` commands. We
do not ship any.

Codex does not natively support slash commands. The closest pattern is
to put a "router" section in your main SKILL.md that says "if user types
`/ars-plan`, route to `ars/academic-paper/WORKFLOW.md` in plan mode". This
is the convention ARS v3.11 uses.

If you want this for paper-suite, add a `commands/` directory under each
skill (e.g. `paper-suite/writing/commands/review-eyes.md`) and the
`writing/SKILL.md` router can route aliases to the right command file.

### External web search

We declare `WebSearch` and `WebFetch` in `allowed-tools:`. On both
platforms this enables the agent to look up citations, journal policies,
or current events. paper-suite does not auto-fetch anything; the
agent decides when to call WebSearch based on the task.

## How to verify cross-platform

After install, in a fresh conversation:

**Claude Code:**

```
/skills
```

You should see three paper-suite entries: `writing`, `figure`, `ppt`.

**Codex:**

```bash
codex exec --ephemeral --sandbox read-only \
  -C /path/to/paper-suite \
  'Use the writing skill to polish this paragraph: ...'
```

Or just open Codex and type:

```
/skills
```

You should see one entry per installed skill.

## Adding a new sub-skill (cross-platform checklist)

1. Create `paper-suite/<skill>/skills/<sub-skill>/SKILL.md`
2. Frontmatter must include:
   - `name:` matching the directory name
   - `description:` with concrete trigger keywords (Chinese + English)
   - `metadata.version: "0.2.2"` (or whatever the current `VERSION` says)
   - `metadata.codex_adapter: true`
   - `allowed-tools:` listing every tool the sub-skill needs
3. Update `paper-suite/<skill>/SKILL.md` router table to point to the
   new sub-skill
4. Add a one-line entry in `paper-suite/CHANGELOG.md`
5. Bump `paper-suite/VERSION` if the new sub-skill is user-facing

## Known limitations

- The plugin metadata is intentionally minimal. Add screenshots, icons,
  project URLs, and privacy/terms links before public marketplace release.
- The figure skill's `apply_venue(backend='r')` emits an rcParams dict
  but does not run ggplot2 itself. The user must translate. R backend
  parity is on the roadmap.
- paper-suite's `writing/` sub-skill is English-only in the
  static-layer rules; for Chinese-language manuscripts, use the
  prose-polish sub-skill's bilingual mode or wait for the
  `chinese-writing` sub-skill in v0.3.

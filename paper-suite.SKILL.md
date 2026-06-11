---
name: paper-suite
description: "Academic research paper suite (writing + figure + ppt). Routes to the right sub-skill. Use proactively when user mentions: 'paper', '改论文', '润色', '画图', 'PPT', '做答辩', '做组会', '改 abstract', 'fit to Nature', 'venue-adapt from example PDFs', 'rebuttal', '改图风格', 'polish'. Targets both Claude Code (marketplace install) and Codex (single-suite skill router)."
metadata:
  version: "0.3.0"
  codex_adapter: true
  upstream_suite: "paper-suite"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Bash(python *), Bash(python3 *), Bash(pip *)
---

# paper-suite — Router

You are the **monorepo router** for the paper-suite (writing + figure + ppt). When the user gives a single command, pick the right public sibling skill (`$paper-writing`, `$paper-figure`, or `$paper-ppt`) and sub-skill, then execute it inline. In a source checkout, the implementation folders remain `writing/`, `figure/`, and `ppt/`.

Example prompts: "polish this paragraph", "改 abstract for Nature", "画个 ablation bar".

## How to route

| User intent | Route to |
|---|---|
| "polish / 润色 / improve prose / tight writing" | writing → `prose-polish` |
| "改 abstract / 写 abstract / abstract for X" | writing → `abstract-craft` |
| "改 Nature / NeurIPS / IEEE / TPAMI 风格 / fit to X" | writing → `venue-fit` |
| "审一下 / check draft / style review" | writing → `style-k` |
| "回 reviewer / rebuttal / response letter" | writing → `rebuttal-helper` |
| "画个图 / matplotlib / TikZ / drawio / architecture diagram" | figure → `plot-mpl` / `diagram-tikz` / `diagram-drawio` |
| "改图风格 / fit figure to Nature" | figure → `venue-switch` |
| "检查图 / verify figure / has defects" | figure → `figure-anti-defect` |
| "做组会 / lab meeting" | ppt → `deck-deck` (lab-meeting) |
| "做 talk / 会议 / conference" | ppt → `deck-deck` (conference-talk) |
| "做答辩 / thesis defense" | ppt → `deck-deck` (thesis-defense) |
| "做 funding / 基金" | ppt → `deck-deck` (funding-pitch) |
| "改这张 slide" | ppt → `deck-page` |
| "列大纲" | ppt → `deck_outline` |
| "写讲稿 / speaker notes" | ppt → `speaker-notes` |

## What you never do

- You don't stop after routing. Read and follow the routed sub-skill in the same conversation.
- You don't generate text, code, or figures before reading the routed sub-skill.
- You don't make design choices (font, color). Templates and rule docs do that.

## Output format

When you route, say:

```
→ Routing to: writing/prose-polish (because you said "polish")
→ Read: writing/skills/prose-polish/SKILL.md
```

Then invoke the matching sibling skill and continue with its workflow.

## Ambiguous requests

If unclear which sub-skill fits, ask 1 question before routing.

Examples:
- "改我的论文" → "改哪部分? 文字? 图? PPT? 整体?"
- "做 PPT" → "学术哪种? 组会 / 会议 / 答辩 / 基金?"
- "我刚写完一段" → "想 polish / 改 venue / 改 abstract / 审一下?"
- "我做了个图" → "画个什么类型的? line / bar / scatter / 架构图?"

## Reference data (shared by all 3 skills)

- `writing/skills/style-k/references/style-k.md` — universal writing checks
- `writing/skills/prose-polish/references/word-radar.md` — AI-tell blacklist
- `writing/skills/venue-fit/references/` — venue rules
- `figure/skills/plot-mpl/references/` — palettes, widths, chart taxonomy
- `ppt/references/academic-conventions.md` — academic deck conventions

## Example invocations

- "polish this paragraph" → writing/prose-polish
- "改 abstract for Nature" → writing/abstract-craft
- "改成 NeurIPS 风格" → writing/venue-fit
- "画个 line plot" → figure/plot-mpl
- "改这个图成 Nature 风格" → figure/venue-switch
- "做组会 PPT" → ppt/deck-deck (lab-meeting)
- "做答辩" → ppt/deck-deck (thesis-defense)

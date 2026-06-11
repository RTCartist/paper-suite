# Writing Skill — Design Decisions

> Internal design notes. Not in user-facing README.

## 5 sub-skill scope

| Sub-skill | Input | Output | Does NOT do |
|---|---|---|---|
| **style-k** | 1+ paragraphs of academic prose | Rule-by-rule report with severity + fix | Restructure / add claims / run in-line |
| **prose-polish** | 1 paragraph (or a few) | Polished version + modification log | Add new content / restructure argument / translate |
| **venue-fit** | 1 paragraph + target venue | Reshaped to venue style | Add new content / move data / change formulas |
| **abstract-craft** | Full paper or key claims | Abstract (1-section or 5-section) | Add claims not in the paper / add citations |
| **rebuttal-helper** | Reviewer comments + paper | Point-by-point response + change log | Rewrite the whole paper / change data |

## Trigger words (non-overlapping)

```
"polish / 润色 / improve prose / tight writing"     → prose-polish
"改 abstract / 写 abstract / abstract for X"         → abstract-craft
"改 Nature / NeurIPS / IEEE / TPAMI 风格 / fit to X"  → venue-fit
"审一下 / check draft / style review"                → style-k
"回 reviewer / rebuttal / response letter"           → rebuttal-helper
```

## Shared resources (all 5 sub-skills can reference)

- `../../writing-style-corpus/word-stats/by_group.json` — statistics
- `../../writing-style-corpus/venue-rules/0N_*.md` — 6 venue rules
- `../../writing-style-corpus/style-k/style-k.md` — 12 universal rules
- `references/word-radar.md` — 140-word AI-tell blacklist (prose-polish)

## Main SKILL.md role

Router only. The main `SKILL.md` is a **router**:
- Receives user input
- Routes to the closest sub-skill
- If ambiguous, asks 1-2 questions before routing

## Decision log

1. **MIT license** (not CC, not Apache): MIT is the most permissive for users.
2. **No monorepo coupling**: 5 sub-skills live in independent directories, easily extractable.
3. **No forced call to 96-paper corpus**: sub-skills read by_group.json directly, never duplicate numbers.
4. **Style K (K) naming**: a tribute to Kaiming He's writing style (K for Kaiming).
5. **No "anti-AI" / "去 AI 味" terminology**: we use "polish" / "tighten" / "humanize" / "voice pass".

## Style K (universal) — why it's universal

The 12 rules in `style-k/references/style-k.md` are derived from cross-group statistics on the 96-paper corpus. Specifically:
- Each rule was checked against all 96 papers
- Rules that contradicted each other were resolved (e.g. "Although" is 2.11/paper in cross-disciplinary but 0.15/paper in Nature)
- Universal rules are the ones that hold across all 6 groups

When a venue-specific rule conflicts with Style K, the venue rule wins (that's what `venue-fit` is for).

## Future work

- More venues (currently 6: NeurIPS/CVPR, Nature, IEEE TPAMI, AER/AnnuRev, classic, 跨学科 — actually only 4 distinct venues in the docs).
- More languages (currently only English; Chinese support would require 200+ more words in word-radar).
- Integration with actual editor tools (Overleaf, Quarto, LaTeX).

# Paper Suite

English | [中文](README.zh-CN.md)

Academic writing, publication-figure, and presentation skills for Codex and Claude Code. Built bottom-up from a 96-paper corpus (CVPR / NeurIPS / Nature / IEEE / classics), with reusable Python scripts and contract-first workflows so agents can produce reliable outputs instead of only giving advice.

## What is this

A monorepo of **17 sub-skills** that cover the full academic pipeline: writing, figure-making, and presentation. Rules and templates are distilled from real academic papers and packaged references, so the suite can run without a separate corpus checkout. Users can also provide example papers or PDFs for dynamic venue calibration: Paper Suite extracts writing style, palette, layout, and figure conventions before adapting the next draft, figure, or deck.

**Three skills, four scenarios each**:

| Skill | Sub-skills | What it does |
|---|---|---|
| **writing** | style-k, prose-polish, venue-fit, venue-adapt, abstract-craft, reviewer-eyes, deai-taste, rebuttal-helper | Polish prose, remove AI-tell wording, reshape to venue style, learn style from example PDFs, write abstracts, pre-review manuscripts, respond to reviewers |
| **figure** | plot-mpl, diagram-tikz, diagram-drawio, venue-switch, figure-anti-defect | Make contract-first matplotlib / TikZ / draw.io figures, switch venue style, auto-check defects |
| **ppt** | deck-outline, deck-page, speaker-notes, deck-deck | Build editable PPTX decks for group meetings, conference talks, thesis defenses, and funding pitches |

## Invocation keywords

Use the prefixed public names to avoid collisions with other installed skills:

| Public keyword | Use it for |
|---|---|
| `$paper-suite` | Top-level router across writing, figures, and PPT |
| `$paper-writing` | Prose polish, AI-tell cleanup, venue fit, venue-adapt from example PDFs, abstracts, reviews, rebuttals |
| `$paper-figure` | Contract-first plots, Nature/NMI/IEEE/CVPR figure style, TikZ/draw.io diagrams, defect checks |
| `$paper-ppt` | Editable academic PPTX decks, slide outlines, single slides, and speaker notes |

## How it differs from the things you may have tried

| Common failure mode | This suite's answer |
|---|---|
| "Polished" academic writing that reads like a marketing blog | 12 universal rules + 140-word AI-tell blacklist, derived from cross-group statistics on 96 real papers |
| "Looks like SOTA" claims with no numbers | Rule 2: numbers, not adjectives. Rule 9: no "novel". Rule 12: no empty future work. |
| Figures that look like they came out of a Jupyter notebook | 5 matplotlib templates + 4 venue-specific font/width configs, all tested against 96 real figures |
| Figures that drift away from user intent | Contract-first workflow asks the agent to confirm data semantics, encodings, panels, and venue constraints before plotting |
| PPT slides that are 80% bullet points | Editable PPTX templates with academic layouts, timing notes, speaker notes, and PowerPoint compatibility tests |
| Rebuttal letters that promise things you didn't do | 5 comment types + 5 action types, every response cites manuscript section/line |
| Style transfer that loses the actual claim | `venue-fit` reads 6 venue rule docs and re-shapes; `venue-adapt` can learn from user examples/PDFs while preserving claims |

## The data this is built on

- **96 real papers** in 6 groups (CS-vision 20, CS-other 20, classic 10, Nature 13, IEEE 14, cross-disciplinary 9)
- **Distilled rules** from the corpus are vendored into `references/` files inside each skill
- **Optional external corpus support** for users who want dynamic venue adaptation
- **2,609 full-text page images** (one PNG per page, for visual reference)
- **6-group statistics** (median pages / sentences / references / markers, computed with supplementary excluded)
- Total raw data: **1.5 GB**

## Repository layout

```
paper-suite/
├── README.md                        ← this file
├── LICENSE                          ← MIT
├── CHANGELOG.md
├── SKILL.md                         ← standard monorepo router
├── paper-suite.SKILL.md             ← legacy monorepo router copy
├── install.py                       ← one-command install to Claude Code / Codex
│
├── writing/                         ← 8 sub-skills
│   ├── SKILL.md
│   ├── skills/{style-k, prose-polish, venue-fit, venue-adapt, abstract-craft, reviewer-eyes, deai-taste, rebuttal-helper}/
│   ├── docs/                        ← internal design notes
│   ├── examples/                    ← 3 end-to-end demos
│   └── tests/                       ← self-test
│
├── figure/                          ← 5 sub-skills
│   ├── SKILL.md
│   ├── skills/{plot-mpl, diagram-tikz, diagram-drawio, venue-switch, figure-anti-defect}/
│   ├── docs/
│   ├── examples/                    ← 5 end-to-end demos
│   └── tests/                       ← 96-real-figure self-test
│
└── ppt/                             ← 4 sub-skills
    ├── SKILL.md
    ├── skills/{deck-outline, deck-page, speaker-notes, deck-deck}/
    ├── references/academic-conventions.md
    ├── docs/
    ├── examples/                    ← 4 end-to-end demos
    └── tests/                       ← self-test
```

## Install

### One command (recommended)

```bash
cd paper-suite
python install.py                     # auto-detect Claude Code / Codex, install paper-suite + all 3 domain skills
python install.py --target both       # install to both
python install.py --only paper-writing # install only one domain skill
python install.py --dry-run           # show what would happen
```

### Manual

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -R writing/ ~/.claude/skills/paper-writing
cp -R figure/  ~/.claude/skills/paper-figure
cp -R ppt/     ~/.claude/skills/paper-ppt

# Codex (same layout, just .codex instead of .claude)
mkdir -p ~/.codex/skills
cp -R writing/ ~/.codex/skills/paper-writing
# ...
```

For manual installs, update each copied `SKILL.md` frontmatter `name:` to match the destination (`paper-writing`, `paper-figure`, or `paper-ppt`). The installer does this automatically.

Each skill is **independently usable** — you can install just `$paper-suite` as a router or just `$paper-writing` if you only need prose help. The installer skips generated artifacts such as `__pycache__/`, `out/`, `out_v2/`, and `test_outputs/`.

## Verify

```bash
# One command runs all 3 skill self-tests
cd paper-suite && python tests/test_monorepo.py

# Or per-skill
cd writing  && python tests/test_abstract_craft.py
cd figure   && python tests/test_anti_defect.py
cd ppt      && python tests/test_deck_outline.py
```

## Typical workflow

| Stage | Sub-skill used |
|---|---|
| Polish my draft paragraph | `prose-polish` |
| "Does this read like a paper?" self-check | `style-k` |
| "Make my intro fit Nature" | `venue-fit` |
| Write a 4-section abstract from a paper | `abstract-craft` |
| Reply to reviewers R1/R2/R3 | `rebuttal-helper` |
| Make a line/bar/scatter plot | `plot-mpl` |
| "Change this figure to IEEE style" | `venue-switch` |
| "Does this figure have problems?" | `figure-anti-defect` |
| "Make me a 12-min conference deck" | `deck-deck` (conference-talk) |
| "Make me a thesis defense" | `deck-deck` (thesis-defense) |
| "Write speaker notes for slide 5" | `speaker-notes` |

## Limitations (be honest)

- **Sample size**: 96 papers across 6 groups; cross-disciplinary has only 9 (smallest group)
- **PDF parsing**: 39% of papers use author-year citations, which our ref-counting underestimates by 1.5-2x
- **Industry LLM reports** (GPT-4, Gemini, Llama 3) have different structure from academic papers; their stats may mislead
- **Style rules are heuristics**: not absolutes. Read the venue's own author guidelines before final submission.

## License

**MIT**. All 3 skills, the monorepo wrapper, and the install script are MIT-licensed.

Each skill's `docs/` folder contains design notes (internal) and licensing details (legal).

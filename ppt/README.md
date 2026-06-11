# paper-suite / ppt

Academic presentation suite. Four sub-skills covering outline, single-slide generation, speaker notes, and complete decks for the 4 most common academic scenarios.

## Sub-skills

| Sub-skill | Purpose | Trigger words |
|---|---|---|
| `deck_outline` | Generate a slide outline (8-25 slides) from a paper, notes, or key points | "列 PPT 大纲", "slide structure", "outline" |
| `deck-page` | Generate one slide (HTML) with title + 3-5 bullets + optional figure | "改这张 slide", "做 slide", "single slide" |
| `speaker-notes` | Generate speaker notes (60-200 words per slide) | "写讲稿", "speaker notes", "讲稿" |
| `deck-deck` | Generate a complete deck for one of 4 academic scenarios | "做组会 PPT", "做 conference talk", "做答辩", "做 funding" |

## 4 academic scenarios (in `deck-deck`)

| Scenario | Slides | Duration | Use |
|---|---|---|---|
| **lab-meeting** | 8 | 10-15 min | Group meeting progress update |
| **conference-talk** | 12 | 15-20 min | NeurIPS / CVPR / ICML oral |
| **thesis-defense** | 25 | 45-60 min | PhD / Master's defense |
| **funding-pitch** | 10 | 10-15 min | NSFC / NIH / DARPA proposal talk |

## Scope: academic only

This skill is for **academic presentations only**. It does not cover:
- Marketing / sales decks
- Fashion / editorial / "magazine-style"
- Brand pitches

If the user wants any of those, tell them to use a general-purpose PPT tool.

## Why these 4 scenarios

Based on observation of how academic researchers actually give talks: weekly lab updates (8 slides, fast), annual conferences (12 slides, polished), once-in-a-degree defenses (25 slides, comprehensive), once-in-a-few-years grant pitches (10 slides, persuasive). Each has a different audience, depth, and page budget.

## How to use

```
→ Read SKILL.md (the router)
→ It picks one of 4 sub-skill routes
→ For "complete deck", use deck-deck with one of 4 scenarios
→ For "one slide", use deck-page directly
→ For "just the outline", use deck_outline
→ For "just the notes", use speaker-notes
```

## Repository layout

```
ppt/
├── README.md
├── LICENSE                              MIT
├── SKILL.md                              Monorepo entry, routes to 4 sub-skills
├── skills/
│   ├── deck_outline/
│   │   └── SKILL.md
│   ├── deck-page/
│   │   ├── SKILL.md
│   │   └── templates/                    5 HTML templates
│   ├── speaker-notes/
│   │   └── SKILL.md
│   └── deck-deck/
│       ├── SKILL.md
│       └── templates/                    4 academic deck skeletons
├── references/academic-conventions.md    4-scenario rules, pacing, fonts
├── docs/                                 Internal notes + legal
├── examples/                             4 end-to-end demos
└── tests/                                Self-test
```

## Install

```bash
cp -R ppt/ ~/.claude/skills/ppt
# or: python install.py --only ppt
```

## Verify

```bash
cd ppt
python tests/test_deck_outline.py
```

Expected: 4/4 templates pass structure + color + content checks.

## Why HTML templates (not PowerPoint)

HTML templates were chosen because:
1. Single file, easy to share and version-control
2. Open in any browser, screenshot or print-to-PDF
3. The user pastes content into a template, not generating code
4. No dependency on Office or Keynote

If you need a real .pptx, use a general-purpose PPT tool — this skill is for content and structure, not file format.

## Limitations

- 5 HTML templates cover only 5 most common academic layouts (cover / section-header / one-idea / two-column / closing)
- 4 academic templates have hand-picked page budgets; user may want to adjust per their actual time
- The user provides figures (or placeholders); the skill does not generate figures

## License

MIT.

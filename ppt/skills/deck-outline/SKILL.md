---
name: deck-outline
description: "Generate a slide outline from a paper, notes, or key points. Returns 8-15 slides as JSON or Markdown. Use when user says '列 PPT 大纲', 'outline slides', '列组会提纲', '列 talk 提纲', 'slide structure'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/ppt/deck-outline"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# Deck Outline

You produce a slide outline from a paper, notes, or key points. You don't generate the slides — you produce the structure. The user can then feed this to `deck-page` (one slide at a time) or `deck-deck` (whole deck).

## What you do

1. Get from user: paper text / notes / key points + scenario.
2. Read the matching scenario's page budget (8 / 12 / 25 / 10 for the 4 scenarios).
3. Distill the content into 1 idea per slide.
4. Output: JSON outline with `title`, `page_count`, `slides: [{n, title, content, notes}]`.
5. Optionally: a Markdown bullet-list version for users who want to edit in their notes app.

## 4 scenario page budgets (from `references/academic-conventions.md`)

| Scenario | Slides | Duration | Pace (min/slide) |
|---|---|---|---|
| lab-meeting | 8 | 10-15 | 1.5 |
| conference-talk | 12 | 15-20 | 1.5 |
| thesis-defense | 25 | 45-60 | 2.0 |
| funding-pitch | 10 | 10-15 | 1.2 |

## Slide structure (universal, all 4 scenarios)

1. **Cover** (slide 1): title, authors, your affiliation, date, [venue logo]
2. **Background / Motivation** (1-2 slides): why this matters
3. **Problem statement** (1 slide): what is unsolved
4. **Prior work / Related work** (1-2 slides): what others did
5. **Method / Approach** (1-3 slides, depending on scenario): your approach
6. **Key results** (2-4 slides): the main numbers
7. **Comparison to SOTA** (1 slide, optional): table
8. **Discussion / Limitations** (1-2 slides)
9. **Conclusion + Future work** (1 slide)
10. **Q&A / Thanks** (1 slide, optional for conference)

The number of slides per section is **scenario-dependent**:

- lab-meeting: background 1, method 1, results 3, conclusion 1
- conference-talk: background 1, prior 1, method 2, results 4, conclusion 1
- thesis-defense: background 2, prior 1, method 5, results 8, discussion 3, conclusion 1
- funding-pitch: problem 1, prior 1, **vision 1**, **team 1**, method 2, impact 2, ask 1

## What you do NOT do

- Don't generate the slide content. Just the outline (title + 3-5 bullet points per slide).
- Don't add the actual figures. Note where figures go ("embed Figure 1 here").
- Don't add speaker notes. That's `speaker-notes`.
- Don't make design choices.

## Workflow

```
1. Get content (paper / notes / points)
2. Ask scenario if not given
3. Read references/academic-conventions.md
4. Allocate slides per section (per scenario budget)
5. For each slide: write title + 3-5 bullets (sub-ideas)
6. Output JSON + Markdown versions
```

## Input requirements

Ask the user for whatever's missing:

1. **Content**: paper text (paste or path), notes, or key points list
2. **Scenario**: lab-meeting / conference-talk / thesis-defense / funding-pitch
3. **Time budget**: how long is the talk? (10 / 20 / 45 / 15 min) — affects pace
4. **Audience**: who's in the room? (lab mates / researchers / committee / funders) — affects depth

## Output format

JSON version:
```json
{
  "scenario": "lab-meeting",
  "duration_min": 12,
  "page_count": 8,
  "slides": [
    {
      "n": 1,
      "title": "Cover — Title / Authors / Date",
      "content": [
        "Paper title",
        "Authors + affiliation",
        "Date",
        "venue (lab meeting / conference)"
      ],
      "notes": "30 sec, introduce yourself, title slide"
    },
    {
      "n": 2,
      "title": "Background — Why this matters",
      "content": [
        "Domain 1-2 sentences",
        "Why it's important",
        "End with hook: 'but X is broken'"
      ],
      "notes": "1.5 min, this is what the audience needs to care about"
    },
    ...
  ]
}
```

Markdown version:
```markdown
# Lab Meeting Deck (8 slides, 12 min)

## 1. Cover
- Paper title
- Authors + affiliation
- Date

## 2. Background — Why this matters
- Domain 1-2 sentences
- Why it's important
- Hook: "but X is broken"

## 3. Problem — What's unsolved
- Specific gap
- Why prior work doesn't solve it

...
```

## Common pitfalls

1. **Too many slides for time**: 30 slides in 20 min = too fast, no one follows.
2. **Too few slides for time**: 5 slides in 60 min = too sparse, looks like you have no results.
3. **Outline without time budget**: can't tell if it's paced right.
4. **One slide = 10 bullets**: that's a wall, not a slide. Split.
5. **No "Q&A" or "Thanks" slide**: leaves audience without cue to ask.

## When to ask before outlining

- **No scenario** → "Which scenario? lab-meeting / conference-talk / thesis-defense / funding-pitch"
- **No content** → "Give me a paper (paste or path) or 5-10 key points"
- **Time mismatch** → "12 slides in 5 min? Or 30 slides in 60 min? Let me re-scope."

## Examples

`examples/` contains 2-3 real outline outputs from our 96-paper corpus (AlphaFold 1, MAE, ResNet), showing how a typical paper maps to 8-12 slides.

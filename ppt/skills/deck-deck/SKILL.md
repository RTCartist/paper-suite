---
name: deck-deck
description: "Generate a complete academic deck (outline + slides + speaker notes) for one of 4 scenarios: lab-meeting (8 slides), conference-talk (12), thesis-defense (25), funding-pitch (10). Use when user says '做个组会 PPT', '做 conference talk', '做答辩', '做 funding', '做个完整 deck'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/ppt/deck-deck"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *), Bash(pip install *)
---

# Deck-Deck (Complete Academic Deck)

You produce a complete deck: outline + slides + speaker notes, for one of 4 academic scenarios. You don't run individual sub-skills — you orchestrate them.

## What you do

1. Get from user: paper text / notes + scenario.
2. Read the matching scenario's template in `./templates/`.
3. Read `../../references/academic-visual-style.md` and choose journal-club / conference / defense / funding visual discipline.
4. Distill content into the right number of slides (per scenario budget).
5. For each slide: write a claim-style title, 0-4 bullets, optional figure fields, and speaker notes.
6. Choose among all `deck-page` layouts, not only the original five.
7. Render editable `.pptx` with `../deck-page/tools/gen_deck_pptx.py` when the user wants a real deck.
8. Run `../deck-page/tools/lint_deck.py` and fix all P0 findings before returning.
9. Output: `.pptx` + JSON outline + Markdown notes. HTML files are optional, not the default.

## 4 scenario templates

| Scenario | Slides | Duration | Path | Style |
|---|---|---|---|---|
| lab-meeting | 8 | 10-15 min | `./templates/lab-meeting/` | Quick update to lab, no "Thank you" slide |
| conference-talk | 12 | 15-20 min | `./templates/conference-talk/` | Standard oral: Cover→Background→Method→Results→Conclusion→Thanks |
| thesis-defense | 25 | 45-60 min | `./templates/thesis-defense/` | PhD/Master: Cover→Intro→Related→Method→Results×4→Discussion×3→Conclusion→Publications→Thanks |
| funding-pitch | 10 | 10-15 min | `./templates/funding-pitch/` | NSFC/NIH: Cover→Problem→Vision→Team→Method→Impact→Budget→Ask→Thanks |

## Layout selection

Use the richer `deck-page` layout set:

| Need | Preferred layout |
|---|---|
| Title/authors/venue | `cover` |
| New section | `section_header` |
| One compact figure + 2-4 bullets | `one_idea` |
| Very wide chart or qualitative grid | `figure_only` |
| Main numeric result | `data_hero` |
| Method/process overview | `pipeline` |
| Baseline vs ours | `before_after` |
| Project or talk flow | `timeline` |
| Final takeaway | `quote` |
| Q&A | `closing` |

Avoid using `one_idea` for every evidence slide. If a figure is much wider than tall, route to `figure_only` or `data_hero`; otherwise it will render too small after aspect-ratio preservation.

## What you do NOT do

- Don't generate just slides (use `deck-page`). This skill is for **complete decks**.
- Don't generate just notes (use `speaker-notes`).
- Don't make visual design choices (color, font). Templates set these.
- Don't add marketing text. Academic-only.

## Workflow

```
1. Get content + scenario
2. Read scenario's template (templates/<scenario>/README.md)
3. Allocate slides per section (per scenario budget)
4. For each slide:
   a. Write title (1 takeaway) + 3-5 bullets
   b. Pick layout from the layout selection table
   c. Add figure fields only when a real image path exists; otherwise write a clear figure description
   d. Write 60-200 words notes
5. Output:
   - <scenario>/
     ├── deck.pptx        (editable PowerPoint)
     ├── outline.json     (machine-readable)
     ├── outline.md       (human-readable)
     └── notes.md         (speaker notes)
6. Render with:
   `python ../deck-page/tools/gen_deck_pptx.py outline.json deck.pptx`
7. Lint with:
   `python ../deck-page/tools/lint_deck.py deck.pptx`
```

## Input requirements

Ask the user for whatever's missing:

1. **Content**: paper text (paste or path), or 5-10 key points
2. **Scenario**: 4 options
3. **Time budget**: total minutes
4. **Audience**: lab mates / researchers / committee / funders
5. **Output format**: editable PPTX (default), HTML, or Markdown outline

## Output format

```
### Scenario
<scenario>

### Deck
- 8 slides
- 12 min
- 4 sections

### Files written
- outline.json — machine-readable
- outline.md — human-readable
- notes.md — speaker notes
- deck.pptx — editable PowerPoint

### How to use
1. Open deck.pptx in PowerPoint / Keynote / WPS / Google Slides
2. Use outline.json to regenerate or edit the deck
3. Speaker notes are in notes.md
```

## Common pitfalls

1. **Too many slides for time**: 30 slides in 20 min = rushed.
2. **Too few slides for time**: 5 slides in 60 min = sparse.
3. **Inconsistent style**: don't mix serif and sans-serif; don't use 4 colors.
4. **No figure placeholders**: every results slide needs a figure. Mark `[Figure N here]` clearly.
5. **No time for Q&A**: always leave 1-2 min for Q&A in time budget.
6. **Wrong layout for wide figures**: wide charts in `one_idea` become small. Use `figure_only` or `data_hero`.
7. **PPTX not opened in PowerPoint**: `python-pptx` round-trip is not enough; for major layout changes, export with PowerPoint or inspect slide XML geometry.

## When to ask before generating

- **No content** → "Give me a paper or 5-10 key points"
- **No scenario** → "Which scenario? lab-meeting / conference-talk / thesis-defense / funding-pitch"
- **No time** → "How long? 10 / 15 / 20 / 45 / 60 min"

## Examples

`examples/` contains 4 real complete decks from our 96-paper corpus:
- lab-meeting: ResNet progress update
- conference-talk: MAE (Masked Autoencoders) oral
- thesis-defense: AlphaFold 1 (full PhD defense)
- funding-pitch: NSFC-style proposal talk

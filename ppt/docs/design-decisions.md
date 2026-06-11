# PPT Skill — Design Decisions

> Internal design notes. Not in user-facing README.

## Scope: academic only

This skill is **only for academic presentations**. We do not cover:
- Marketing / sales decks
- Fashion / editorial
- Brand pitches

If the user wants any of those, tell them "This skill is academic-only. Try a general-purpose PPT tool."

## 4 sub-skill scope

| Sub-skill | Input | Output | Does NOT do |
|---|---|---|---|
| **deck_outline** | Paper / notes / points | 8-15 slide outline (JSON or Markdown) | Slides, speaker notes |
| **deck-page** | 1 slide's title + bullets | 1 HTML or Markdown slide | Whole deck, speaker notes |
| **speaker-notes** | Slide title + bullets | Per-slide notes (60-200 words) | Slides, deck |
| **deck-deck** | Paper / scenario | Complete deck (outline + slides + notes) | Single sub-skill jobs |

## 4 academic scenarios (in `deck-deck`)

| Scenario | Slides | Duration | Use |
|---|---|---|---|
| lab-meeting | 8 | 10-15 min | Group meeting progress update |
| conference-talk | 12 | 15-20 min | NeurIPS / CVPR / ICML oral |
| thesis-defense | 25 | 45-60 min | PhD / Master's defense |
| funding-pitch | 10 | 10-15 min | NSFC / NIH / DARPA proposal talk |

## Trigger words (non-overlapping)

```
"做组会 / lab meeting"      → deck-deck (lab-meeting)
"做 talk / 会议 / conference" → deck-deck (conference-talk)
"做答辩 / thesis defense"   → deck-deck (thesis-defense)
"做 funding / 基金 / 立项"   → deck-deck (funding-pitch)
"改这张 slide"               → deck-page
"列大纲"                    → deck_outline
"写讲稿"                    → speaker-notes
```

## 5 HTML templates (in `deck-page/templates/`)

We ship 5 academic-page layouts (vs the 22-layout industry-style):
1. cover.html
2. section-header.html
3. one-idea.html
4. two-column.html
5. closing.html

Each is a self-contained single HTML file (~1-2 KB) with inline CSS. Open in browser, screenshot, or print to PDF.

## Why 5, not 22

The 22-layout industry-style is a different aesthetic (magazine / editorial / Swiss grid) that doesn't apply to academic talks. Academic talks need:
- Cover, section dividers, one-idea body slides, two-column comparison slides, closing
- That's 5 layouts covering ~95% of academic slide needs

If you need more (e.g. graphical abstracts), use `diagram-drawio` (from the figure skill) and embed as an image.

## Decision log

1. **MIT license**
2. **5 HTML templates, not 22** — academic-only scope
3. **4 academic deck templates** (not 32) — cover the 4 most common academic scenarios
4. **No AI image generation** — academic talks don't need generated artwork, they need real figures
5. **No WebGL / animation runtime** — static slides are what reviewers want to see in your PDF backup

## Future work

- 16:9 vs 4:3 (currently 16:9 only; old venues may want 4:3)
- Animation for live talks (Kaiming uses subtle fades; not implemented)
- Posters (separate from slides, but related — would be a future deck-poster sub-skill)

# End-to-end example 1: Lab Meeting Deck (from ResNet paper)

> A complete 8-slide lab meeting deck, source paper is Kaiming He's ResNet (arXiv 1512.03385).

## Scenario

**User**: a CS PhD student presenting 2-week progress at lab meeting
**Target**: 8-slide lab meeting deck, 12 min
**Base paper**: user's ResNet reproduction + 1 small twist

## 5-step flow

### Step 1: Route (main SKILL.md)

User says: "I need to present my ResNet reproduction at lab meeting, help me make 8 slides"

Main SKILL.md routes to `deck-deck` → `lab-meeting` template.

### Step 2: deck-deck reads lab-meeting/README.md

Read page count / duration / 8-slide structure.

### Step 3: deck_outline outputs 8-slide outline (JSON)

```json
{
  "scenario": "lab-meeting",
  "duration_min": 12,
  "page_count": 8,
  "slides": [
    {"n": 1, "title": "Cover", "layout": "cover"},
    {"n": 2, "title": "Why depth matters: ImageNet degradation problem", "layout": "one-idea"},
    {"n": 3, "title": "ResNet: residual learning framework", "layout": "one-idea"},
    {"n": 4, "title": "My 2-week progress: ResNet-50 reproduction", "layout": "one-idea"},
    {"n": 5, "title": "Main result: 76.2% top-1 on ImageNet", "layout": "one-idea"},
    {"n": 6, "title": "My small twist: better init for 100-layer", "layout": "one-idea"},
    {"n": 7, "title": "Open questions for the lab", "layout": "section-header"},
    {"n": 8, "title": "Discussion: 3 specific questions", "layout": "one-idea"}
  ]
}
```

### Step 4: deck-page generates 8 HTML slides

Each slide uses the matching template (cover.html, one-idea.html, etc.):

```bash
mkdir -p lab_meeting/slides
# cover.html
cp deck-page/templates/cover.html lab_meeting/slides/01-cover.html
# fill in user paper title / author / date
# 6 one-idea.html, fill bullets
# 1 section-header.html
```

### Step 5: speaker-notes generates 8 paragraphs of script

Each 80-120 words (12 min / 8 slides = 1.5 min/slide):

```markdown
# Speaker Notes (Lab Meeting, 8 slides, 12 min)

## Slide 1: Cover
"Hi everyone. I'm [name], and today I'll present our recent work on [topic]. This is part of our group's broader effort on [bigger thing]."

## Slide 2: Background
[60-100 words connecting audience's prior knowledge to the gap]

## Slide 3: Problem
[100-150 words: what's unsolved, why it matters]
...
```

### Step 6: Output

```
lab_meeting/
├── outline.json
├── outline.md
├── notes.md
└── slides/
    ├── 01-cover.html
    ├── 02-why-depth-matters.html
    ├── 03-resnet-framework.html
    ├── 04-my-reproduction.html
    ├── 05-main-result.html
    ├── 06-my-twist.html
    ├── 07-open-questions.html
    └── 08-discussion.html
```

## User-visible workflow

1. deck-deck auto-generates 8 HTML + outline + script
2. User edits in browser: fine-tune bullets / replace figure descriptions
3. User prints to PDF (browser → print → save PDF) or screenshots for PPT
4. User speaks from notes.md

## Estimated time

- deck-deck auto-generation: 2-3 min
- User fine-tuning: 30-60 min
- Speaking: 12 min + 5 min Q&A

## Notes

- lab-meeting template has **no** "Thank you" slide (audience is in the lab)
- Q&A takes 5 min, but slides 7 + 8 encourage discussion
- User **must** replace figure placeholders themselves (HTML has placeholders, deck-deck doesn't replace)

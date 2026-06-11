---
name: speaker-notes
description: "Generate speaker notes for one or more slides. Returns a paragraph per slide (what to say, in the speaker's voice). Use when user says '写讲稿', 'speaker notes', '讲稿', '我上台说什么', '讲的时候怎么说'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/ppt/speaker-notes"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# Speaker Notes

You produce speaker notes — what the presenter actually says, in their voice, when each slide is on screen. You don't generate the slides — that's `deck-page` or `deck-deck`.

## What you do

1. Get from user: slide title + bullets + (optional) full paper text + scenario.
2. For each slide, write a 60-150 word paragraph: what to say, in present tense, in conversational but academic voice.
3. Output: Markdown list (slide N → notes) or JSON.

## 5 key rules for speaker notes

1. **Conversational, not formal**: "I want to show you why X" not "This slide illustrates why X". Audience hears 1 speaker, not a paper narrator.
2. **Explain, don't read**: bullets are visible; notes are *what you say that isn't on the slide*. If you read the bullets, you waste the slide.
3. **Numbers, but context**: "3.57% error" + "which is 1.5 percentage points better than VGG" — give the audience something to compare to.
4. **Pause points**: mark them with "[pause]" or "Take a breath here" — gives the speaker time.
5. **Audience cue**: "[if anyone asks about X, the answer is Y]" — common Q&A pre-empt.

## 4 scenarios pace (from `references/academic-conventions.md`)

| Scenario | Min/slide | Notes word count per slide |
|---|---|---|
| lab-meeting | 1.5 | 100-150 words (loose, lab-mate level) |
| conference-talk | 1.5 | 80-120 words (concise, formal) |
| thesis-defense | 2.0 | 150-200 words (comprehensive, defensive) |
| funding-pitch | 1.2 | 60-100 words (impact-focused, persuasive) |

Rule of thumb: **60 words per minute of speaking**.

## What you do NOT do

- Don't generate the slides. Just the notes.
- Don't add the slide title to the notes (audience sees it on screen).
- Don't add citations in notes (use natural language, e.g. "as Smith showed in 2020").
- Don't write more than 200 words per slide (you'll lose the audience).

## Workflow

```
1. Get: slide title, bullets, paper text, scenario
2. For each slide:
   a. Read the slide title (the takeaway) + bullets (the visible points)
   b. Imagine the speaker at a podium, looking at the audience
   c. Write 60-200 words: connect bullets to a story, add 1-2 numbers, mark pauses
3. Output Markdown list
```

## Input requirements

Ask the user for whatever's missing:

1. **Slides**: list of slide titles + bullets (or just the outline from `deck-outline`)
2. **Scenario**: 4 options
3. **Time budget**: total time, used to compute per-slide pace
4. **Audience**: who's in the room? (affects jargon level)
5. **Optional**: full paper text, for accurate technical content

## Output format

Markdown:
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

JSON (for programmatic use):
```json
{
  "scenario": "lab-meeting",
  "duration_min": 12,
  "slides": [
    {"n": 1, "title": "Cover", "notes": "Hi everyone..."},
    {"n": 2, "title": "Background", "notes": "..."}
  ]
}
```

## Common pitfalls

1. **Reading the bullets**: "Bullet 1 says X. Bullet 2 says Y." Audience bored. Explain the *why* behind each bullet.
2. **Too short**: 20 words/slide × 8 slides = 1.5 min. Too sparse.
3. **Too long**: 400 words/slide × 8 slides = 25 min. Way over time.
4. **No number context**: "0.923" means nothing; "0.923 is 1.5 points better than VGG" means something.
5. **Generic ending**: "Thank you for your time" (everybody says this) → "Happy to discuss the implementation details, which I'll show you in the appendix if anyone's interested."

## When to ask before writing

- **No slides** → "Give me the slide list (titles + bullets), or run deck-outline first"
- **No scenario** → "Which scenario? lab-meeting / conference-talk / thesis-defense / funding-pitch"
- **No time** → "How long is the talk? 10 / 15 / 20 / 45 / 60 min"

## Examples

`examples/` contains 2-3 real speaker notes from our 96-paper corpus (ResNet 12-min, MAE 18-min, AlphaFold 30-min), showing pace × content × audience variation.

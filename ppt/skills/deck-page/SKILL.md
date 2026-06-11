---
name: deck-page
description: "Generate one slide (HTML or Markdown) given a slide title + 3-5 bullets + optional figure description. Includes academic slide templates such as cover, section-header, one-idea, two-column, closing, data-hero, pipeline, timeline, before-after, quote, and figure-only. Use when user says '改这张 slide', '做 slide', 'single slide', '一图一文', '一图两文'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/ppt/deck-page"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *), Bash(pip install *)
---

# Deck Page (Single Slide)

You produce one slide given the title, bullets, and (optional) figure. You don't generate the whole deck — that's `deck-deck`.

Example prompt: slide title + 3-5 bullets + optional figure description + template choice.

## 11 templates (v0.2)

| Template | Use when | File |
|---|---|---|
| **cover** | First slide: title + authors + affiliation + date + venue | `templates/cover.html` |
| **section_header** | Section divider (1-2 lines of context, no content yet) | `templates/section-header.html` |
| **one_idea** | 1 figure + 1 idea (the most common slide for academic talks) | `templates/one-idea.html` |
| **two_column** | 2 figures side-by-side, OR figure + bullet list | `templates/two-column.html` |
| **closing** | Last slide: Q&A / Thanks / "I'm hiring" | `templates/closing.html` |
| **data_hero** | Big-number slide: 3-4 KPI cards + one-line takeaway (main result) | (built-in) |
| **pipeline** | 3-5 step horizontal flow with arrows (method overview) | (built-in) |
| **timeline** | Vertical timeline: 3-6 dated events along an axis (project history) | (built-in) |
| **before_after** | Side-by-side comparison with vertical rule (baseline vs ours) | (built-in) |
| **quote** | Big centered takeaway quote with attribution (one thing to remember) | (built-in) |
| **figure_only** | One full-width figure with title + caption (Kaiming-style) | (built-in) |

## What you do NOT do

- Don't generate the whole deck. Use `deck-deck` for that.
- Don't add speaker notes. Use `speaker-notes`.
- Don't make visual design choices (font, color). User does.
- Don't write marketing text. Academic-only.

## Workflow

```
1. Get: title, bullets, (optional) figure description
2. Read references/academic-conventions.md (字号, 节奏, etc.)
3. Read `../../references/academic-visual-style.md` for visual QA and Nature journal-club / conference / defense style.
4. Pick the right template from the list below
5. Fill template with title + bullets
6. Output: HTML (or Markdown if user wants)
```

## Input requirements

Ask the user for whatever's missing:

1. **Template choice**: cover / section-header / one-idea / two-column / closing
2. **Title**: 1 line, 5-15 words
3. **Bullets**: 3-5 short phrases
4. **Figure description** (optional): what figure? embed where?
5. **Output format**: HTML (single file, open in browser) or Markdown (you render in your tool)

## Output format

```
### Template
<one-idea>

### Title
Our method: residual learning framework

### Bullets
- Reformulate layers as residual functions
- 152 layers, 8x deeper than VGG
- 3.57% top-5 error on ImageNet

### Figure
[Figure 1 from ResNet paper, embed centered]

### Output (HTML)
<path>/slide.html
```

## Hard rules (do not relax)

1. **No non-uniform scaling of figures.** When a picture is embedded into
   a figure box (`one-idea` / `two-column`), it MUST be resized UNIFORMLY
   (same scale factor on width and height) so the source aspect ratio is
   preserved. Non-uniform stretching distorts figures and is unacceptable
   for academic content — it warps bar heights, misrepresents trends in
   line plots, and squashes confusion-matrix shapes. If the source aspect
   ratio does not match the target box, the picture is **letterboxed**
   (centered, with empty margin on the long axis), never squashed or
   stretched. This rule is enforced in code by `add_picture_fit` /
   `_add_picture_fit` via an `assert` on the aspect ratio.
2. **16:9 only.** All slides are 13.33 x 7.50 in. Do not produce 4:3.
3. **Editable in PowerPoint.** Every text frame must be a real
   `add_textbox` (never rasterized), so the user can re-flow content
   after generation.
4. **Visual QA.** Apply `../../references/academic-visual-style.md`: one main visual per evidence slide, readable chart labels, claim-style titles, restrained color, and no overlap.

## Common pitfalls

1. **Too many bullets**: 8 bullets per slide = wall, not slide. Split.
2. **Long bullets**: each bullet should be a phrase, not a sentence.
3. **No figure description**: every academic slide should have a figure (or table).
4. **Title too generic**: "Method" vs "We propose residual learning framework".
5. **Inconsistent styling**: don't mix serif and sans-serif, don't use 4 colors.
6. **Stretching a figure to fill its box**: this breaks hard rule #1. Use
   the right-sized source image, or accept the letterbox margins — never
   `add_picture` with independent width and height arguments.
7. **Marketing look for academic content**: avoid decorative hero layouts, stock-like backgrounds, and oversized slogans unless the slide is a cover.

## When to ask before generating

- **No template** → "Which template? 5 options: cover, section-header, one-idea, two-column, closing"
- **No figure description** → "What figure? Describe it in 1 sentence."
- **No bullets** → "Give me 3-5 short phrases. Each ≤ 15 words."

## Examples

`examples/` contains 2-3 real single-slide outputs from our 96-paper corpus (Kaiming's "ResNet block" slide, AlphaFold's "method pipeline" slide), showing how each template fills out.

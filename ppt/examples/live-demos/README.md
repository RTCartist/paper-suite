# Live demos — 3 formats for the same slide

> This directory shows that **one slide can be exported in 3 different formats**, depending on the user's needs.

## Three formats

| Format | File | Editable in PowerPoint? | Use when |
|---|---|---|---|
| **HTML** | `demo-resnet-cover.html` | ❌ (HTML) | Browser preview, print-to-PDF |
| **PNG** | `out/demo-resnet-cover.png` | ❌ (image) | Inline display, screenshots |
| **PPTX** | `out/resnet_minimal.pptx` | ✅ **YES** (real PowerPoint) | Edit in PowerPoint / Keynote / WPS / Google Slides |

## What "editable" means

The .pptx is a **real PowerPoint file**. Open it in:
- Microsoft PowerPoint
- Apple Keynote (imports .pptx)
- LibreOffice Impress
- WPS Office
- Google Slides (upload)
- OnlyOffice

You can:
- Edit any text directly
- Move/resize any element
- Change colors, fonts, sizes
- Add new slides, delete slides, reorder
- Add animations and transitions (PowerPoint's built-in tools)
- Export to PDF, video, etc.

## Verified: the .pptx contains all our design tokens

The minimal .pptx demo (28.1 KB) demonstrates that `python-pptx` correctly applies:
- 16:9 slide dimensions (13.33 × 7.5 in)
- Okabe-Ito colorblind-safe palette (blue #0072B2, orange #D55E00, gray #999999)
- Helvetica font (PowerPoint default compatible)
- Title 36pt, authors 20pt, affiliation 16pt italic, date 14pt gray

## How to regenerate

```bash
cd paper-suite/ppt/examples/live-demos
python demo-pptx-minimal.py     # produces resnet_minimal.pptx in ./out/
```

The script uses `python-pptx` (already installed). No LibreOffice or PowerPoint needed.

## Why HTML is still in the loop

HTML is the **template format** — deck-page produces HTML that the user customizes. PPTX is the **export format** — generated FROM the HTML/customized content.

The full flow:
1. User says "做张 cover slide"
2. deck-page generates `<your-style>-cover.html` (the user can edit text in any text editor)
3. When user wants PowerPoint, we run an **HTML → PPTX converter** (this skill)
4. The .pptx is a real, editable PowerPoint file

## Limitations of the current HTML → PPTX converter

The current demo is **minimal** — just the cover slide. A full converter needs to:
- Map HTML elements to PowerPoint shapes (rectangles, textboxes, etc.)
- Handle bullet lists, headings, layout positioning
- Preserve colors, fonts, sizes
- Handle images (embed PNG/JPG into the .pptx)

This is the next thing to build. The minimal demo proves the **mechanism works**; the full converter is straightforward engineering.

## What about other formats?

| Format | Can we generate? | Should we? |
|---|---|---|
| **PDF** | ✅ (via PowerPoint or LibreOffice or browser print) | Yes — most common for sharing |
| **PPTX** | ✅ (via python-pptx, demoed here) | Yes — for editing |
| **Google Slides** | Via export from .pptx, then upload | Yes — for collaboration |
| **Keynote** | Via export from .pptx, then import | Yes — for Apple users |
| **Markdown** | ✅ (deck_outline + speaker_notes already are markdown-ish) | Already done |
| **Reveal.js HTML** | ✅ (we already do HTML) | Yes — for web presentations |
| **Beamer (LaTeX)** | ❌ not implemented | Lower priority |

## Next steps

1. Build a **full HTML → PPTX converter** (deck-page → pptx) for all 5 templates
2. Add it to `deck-page` as an optional output format
3. Update SKILL.md and README.md to advertise the .pptx output

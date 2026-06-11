---
name: venue-adapt
description: "Static + dynamic venue-fit from user example papers, PDFs, or a target-journal corpus. Use when user says 'fit to my target journal', 'learn from this PDF/example', 'venue adapt', 'corpus-grounded', 'journal adapt', '学习这些论文的写作风格/配色/画图风格'."
metadata:
  version: "0.1.0"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/venue-adapt"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Bash(python *), Bash(python3 *)
---

# Venue Adapt — Static + Dynamic venue-fit

The static layer (the existing `venue-fit` sub-skill) reads the 6
hand-curated venue-rules docs. Those rules are derived from 96 papers
across 6 venue families, so they're useful, but they're **generic**:
they apply the same NeurIPS / Nature template to every manuscript, even
though real Nature papers in different sub-fields differ substantially.

This `venue-adapt` sub-skill adds the **dynamic layer**: given user-
provided example papers/PDFs or a target-journal corpus, extract a
corpus-grounded writing profile plus figure/PPT visual calibration and
generate `dynamic_<venue>_skill.md`, which `venue-fit`, `figure`, and
`ppt` can load as an overlay.

The result: `venue-fit` gives you the 6-venue baseline rules; `venue-adapt`
gives you the "real NeurIPS in 2024, in your sub-field" overlay. With a
single PDF or example file, treat the result as **style calibration**,
not as a venue-wide norm.

## How to use

1. Ask the user the target venue (e.g. "Nature Methods", "ICLR 2025",
   "JACS"). If unclear, default to the closest match in the 6-venue
   rule docs.
2. Ask the user for either:
   - a single example file/PDF for **style calibration**
   - 3+ target-journal papers for a stronger dynamic venue overlay
   - 5-8 papers for the preferred corpus-grounded profile
   If they don't have examples, fall back to the static `venue-fit` rules.
3. Optional: a "secondary" corpus of 2-5 field-top papers (e.g. if
   targeting Nature Cell Biology, use Nature Methods + Cell as
   secondary). The secondary corpus enriches the dynamic skill but
   does not override the target corpus.
4. Optional: a "user / lab exemplar" (1-3 docs of the user's own
   previous papers or advisor's style guide). Preserved unless it
   conflicts with the target journal.
5. Optional: the user's manuscript draft (for the rewriting step).
6. Run the 3-phase pipeline:
   - **Phase 1: corpus prep** — convert PDFs to markdown if needed.
     Surface any that failed conversion.
   - **Phase 2: style profile** — extract structural, rhetorical,
     stylistic, caption, palette, and panel-label patterns. Save to
     `style_profile.md`.
   - **Phase 3: dynamic skill generation** — write
     `dynamic_<venue>_skill.md` containing 8-15 rules the agent will
     follow when reshaping the draft. The rules should be specific
     (e.g. "Nature Methods uses 'We show that' 3x more often than
     'We propose that'", not "use a confident voice").
7. Hand the dynamic skill to `venue-fit` as an overlay. The agent
   now reshapes the draft following BOTH:
   - The 6-venue static rules (sentence length, abstract format, etc.)
   - The dynamic skill's target-journal-specific rules
8. If the user asks for figures or slides, hand the same dynamic skill
   to `figure` / `ppt` as a visual overlay: palette, caption density,
   panel-label practice, and figure/PPT style constraints.

## Executable helper

Prefer the bundled helper when examples are files or PDFs:

```bash
python writing/skills/venue-adapt/tools/adapt_corpus.py \
  --venue "Nature Methods" \
  --target examples/paper1.pdf examples/paper2.pdf \
  --out paper_suite_out/venue_adapt_nature_methods
```

The helper writes:

```
style_profile.md
dynamic_<venue>_skill.md
profile.json
```

It supports `.md`, `.txt`, `.tex`, `.pdf`, and common image formats. For
PDFs it tries PyMuPDF first and falls back to PyPDF2 when available. The
visual layer samples non-neutral colors from PDF pages/images and extracts
hex colors from text when present.

## Phase 1: corpus prep

Required inputs (per the README of `WantongC/journal-adapt-writing-skill`):

| Corpus role | Required? | What it contributes | Recommended size |
|---|---|---|---|
| **Target journal papers** | Yes | The journal's local writing culture | 5-8 |
| Secondary (field-top) | Optional | High-quality field writing when target is small | 2-5 |
| User / lab exemplars | Optional | Author or lab style preferences | 1-3 |

All corpus files must be readable markdown / text before Phase 1. If PDF
conversion is incomplete:
- Retry the conversion
- Use a different converter
- Skip that paper
- Surface a clear report of which files are still raw

Do not proceed to Phase 2 with unreadable corpus. Garbage in, garbage out.

## Phase 2: style profile

Read every paper in the target corpus. Extract the following 15
dimensions. For each, give a numeric or categorical value (not "varies"):

| Dimension | What to extract | Example (NeurIPS) |
|---|---|---|
| **Sentence length P50 / P90** | Word count per sentence in the abstract + intro | P50=18, P90=37 |
| **Section structure** | Ordered list of section headings | Abstract, Intro, Related Work, Method, Experiments, Conclusion |
| **Section structure variance** | How many papers use the same structure? | 7/8 use Related Work as separate section |
| **Opening marker** | First 1-2 sentences of the intro | "Deep learning has achieved X [1, 2, 3, 4, 5]." |
| **Opening marker frequency** | How many papers use "Deep learning", "Recently", "We propose", etc. | "Recently" used in 5/8 |
| **Abstract structure** | 1-section / 5-section / unstructured | 1-section, 200-250 words |
| **Citation style** | Numeric or author-year | Numeric [1] |
| **Citation density** | Citations per 100 words in body | 12 |
| **Tense convention** | Past for results, present for methods? | Past results, present methods (consistent) |
| **Voice** | Active ("we propose") or passive ("it is proposed") | 7/8 active |
| **Figure / table style** | Inline or end-of-section? Caption length? | Inline; captions 1-3 sentences |
| **Limitations section** | Present? Where? | Always present, 1 paragraph at end of Discussion |
| **Dominant colors** | Non-neutral colors from PDF pages/images or explicit hex codes | `#0072B2`, `#D55E00` |
| **Panel-label practice** | Whether `(a)`, `(b)`, `(c)` appears in captions or figures | Common in 5/8 |
| **Figure caption density** | Median words per caption | 42 words |
| **Slide/deck implication** | Whether visuals are sparse, dense, panel-heavy, or data-hero-like | sparse, one claim per slide |

For each dimension, note which papers in the corpus support it. If only
2/8 papers use a pattern, do NOT include it in the dynamic skill
(single-paper idiosyncrasies are not venue norms).

Output: `style_profile.md` with a table for each of the 15 dimensions
plus a "raw evidence" section quoting 2-3 representative sentences.
When using `adapt_corpus.py`, also inspect `profile.json` for exact
numbers and detected colors.

## Phase 3: dynamic skill generation

Read `style_profile.md` and write `dynamic_<venue>_skill.md` containing
8-15 rules. Each rule should be:

- **Specific** (cite the corpus evidence)
- **Actionable** (the agent can apply it)
- **Justified** (say which papers support it)

Example rules (illustrative, not templates):

> **R1.** NeurIPS 2024 papers in the corpus use the phrase "We propose
> X" 6/8 times in their abstract opening. Use "We propose" rather than
> "This work presents" or "In this paper, we introduce".
>
> **R2.** Related Work is its own section (8/8 papers), placed after
> Introduction and before Method. CS-顶会 convention; do not merge
> into Introduction.
>
> **R3.** Captions are 1-3 sentences, ≤ 50 words (median 32). Do not
> write 6-sentence captions. State what is shown, key result, and
> panel labels in that order.
>
> **R4.** "Limitations" appears as a subsection of Discussion in 7/8
> papers, with 3-5 specific failure modes (not "our method has
> limitations"). Required for submission.
>
> **R5.** Figures use a restrained blue/orange palette (`#0072B2`,
> `#D55E00`) and explicit `(a)/(b)` panel labels. Pass this palette to
> `figure/plot-mpl` and use the same accent colors in `ppt`.

Avoid:

- Generic rules ("use clear writing") that apply to any venue
- Rules with single-paper evidence
- Rules that conflict with the static 6-venue rules (target journal
  rules override only when corpus evidence is strong)

## Output files

Saved in a `paper_suite_out/venue_adapt_<venue>_<date>/` directory:

```
style_profile.md              # writing + visual profile + raw evidence
dynamic_<venue>_skill.md      # 8-15 rules for the agent
profile.json                  # machine-readable writing + visual profile
<manuscript>_resectioned.md  # only if user provided a draft
```

## When to fall back to static `venue-fit`

- User has no corpus (or has < 3 target-journal papers)
- Target journal is not in the corpus (e.g. "I want to submit to
  Cell, but I only have Nature papers in my corpus")
- Phase 1 conversion fails for too many papers

In these cases, route to the static `venue-fit` for venue norms. If the
user supplied 1-2 examples, you may still use them as **example style
calibration**, but you must say it is not enough evidence for venue-wide
rules. Do not invent a dynamic venue norm from 1-2 papers.

## What this skill does NOT do

- Does not write or rewrite the manuscript (that's `venue-fit` or
  `prose-polish`).
- Does not create final figures or slides by itself. It calibrates
  `figure` and `ppt` with palette, caption, and panel-label guidance.
- Does not check claims / citations / evidence (that's
  `reviewer-eyes`).
- Does not de-AI-ify the draft (that's `deai-taste`).
- Does not fabricate citation evidence. If a corpus paper's claim
  cannot be verified, mark the dynamic skill rule as "evidence:
  unverified".

## Cross-platform notes

- This skill needs `Bash` access to optionally run PDF-to-markdown
  converters (e.g. `markitdown`, `marker-pdf`, `pdftotext`).
  `allowed-tools:` in the frontmatter includes `Bash(python *)` and
  `Bash(python3 *)` so Codex agents can spawn these.
- The output files are markdown. The user can convert to LaTeX / DOCX
  via the figure skill's `ppt/SKILL.md` "format-convert" mode, or
  manually.

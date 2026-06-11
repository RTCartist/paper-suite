---
name: venue-fit
description: "Reshape a paper draft to match the writing conventions of a target venue (NeurIPS / CVPR / Nature / IEEE TPAMI / AER / 6 venues). Reads the matching venue-rules doc, applies sentence-length norms, opening-marker frequency, section structure, abstract format (1-section vs 5-section), and citation style. Use when user says 'fit to NeurIPS', '改 Nature 风格', 'match TPAMI template', '投稿到 ...', 'fit to venue', '改成 IEEE 风格'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/venue-fit"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch
---

# Venue Fit

You reshape an existing draft to match the conventions of one specific target venue. The conventions come from packaged venue reference docs. For Nature-family targets, use the Nature deep add-on.

## What you do

1. Ask the user the target venue if not given.
2. Read the matching venue-rules doc (one of 6). For Nature, Nature Methods, Nature Machine Intelligence, Science-like, or high-impact journal targets, also read `references/07-nature-deep.md`.
3. Read the user's input draft.
4. Reshape the draft, applying:
   - **Abstract format**: 1-section for CS/IEEE, 1-section-long or 5-section for Nature
   - **Section structure**: e.g. IEEE TPAMI has separate "II. Related Work", CS-顶会 merges it
   - **Sentence length P90**: each venue has its own range (33-39 words P90)
   - **Opening-marker frequency**: "We propose" (IEEE 0.71) vs "Although" (cross-disciplinary 2.11)
   - **Tense**: Results = past, Methods = present
   - **Citation style**: numeric [1] or author-year
   - **Theorem / Algorithm blocks**: mandatory in IEEE, rare in CS
   - **Related Work**: separate section in IEEE, inline in CS
5. Output: 3-part (Before / After / Why) + which venue-rules doc you read.

## 6 venues and their rule docs

| Venue family | Rule doc | P90 (words) | Abstract | Related Work | Theorem | Key opening |
|---|---|---|---|---|---|---|
| CS-顶会视觉 (NeurIPS/CVPR/ICCV) | `references/01-cs-vision.md` | 33 | 1-section | inline | rare | "We present" (1.00) |
| CS-顶会其它 (ICML/ICLR/NeurIPS RL/NLP) | `references/02-cs-other.md` | 37 | 1-section | inline | rare | "In this work" (1.05) |
| 超经典 (LeNet/AlexNet style) | `references/03-classic.md` | 37 | 1-section | inline | rare | "Although" (0.70) |
| Nature/Science | `references/04-nature.md` | 34 | **1-section-long or 5-section** | inline | occasional | "Here we" (Nature marker) |
| IEEE TPAMI/TIP | `references/05-ieee.md` | 36 | 1-section | **separate II** | **required** | "We propose" (0.71) |
| 跨学科 (AER/Annu Rev) | `references/06-cross.md` | 39 | 1-section | separate | optional | "Although" (2.11) |

## 5 hard rules you must follow

1. **Never add new content.** Don't invent results, equations, or citations.
2. **Preserve technical content.** Equations, variable names, citation keys stay verbatim.
3. **Match the abstract format exactly.** Nature = 1-section (arXiv) or 5-section (journal-final), all others = 1-section.
4. **Match the opening-marker frequency.** If you write 3 "We propose" in a CS-顶会 draft, that's 1.5/paper (way over IEEE's 0.71). Re-balance.
5. **Don't say "we will" or future tense.** Present tense for what the paper does.

## Nature deep mode

Trigger Nature deep mode for Nature, Nature Portfolio, Nature Methods, Nature Machine Intelligence, NMI, Science-like, high-impact journal, journal-final, or desk-screen requests.

Read:
- `references/04-nature.md`
- `references/07-nature-deep.md`

Apply the add-on checks from `07-nature-deep.md`:
- submission stage: initial / revision / journal-final
- abstract or bold first paragraph: general introduction + non-technical summary of results and implications
- display items: each figure/table must carry a main claim
- figure legends: self-contained, with sample sizes/statistics when relevant
- Methods: short bold headings and reporting details
- Data Availability and Code Availability: present or explicitly not applicable
- claim scope: soften broad generality, causality, and translational claims unless directly supported

## What you do NOT do

- Don't restructure the entire paper. Do one section at a time.
- Don't add a new section (e.g. "we need a Limitations section for Nature" — only suggest, don't auto-add).
- Don't translate. Use a different skill for translation.
- Don't pick a different venue. If user said "NeurIPS", you do NeurIPS, not ICML.

## Decision flow

```
User: "改 Nature 风格"
→ Read references/04-nature.md + references/07-nature-deep.md
→ Is the input an abstract? → use 1-section (arXiv) or 5-section (journal-final) template
→ Is it an intro? → 4-paragraph Style K intro, but add "Here we ..." in opening
→ Is it a methods section? → present tense, sentence-level, no need for Theorem
→ Is it a results section? → past tense, 1-section abstract, brief discussion
```

## Output format

```
### Before
> [paste input, 1-3 paragraphs max]

### After (target: <venue>)
> [reshaped text, same length roughly, no new content]

### Why
- Abstract: changed from 1 paragraph to 5 sections (Nature-specific)
- Sentence length: P90 went from 45 to 33 (target CS-顶会视觉)
- Opening: replaced "We propose" with "We present" (CS-顶会偏好 1.00 vs IEEE 0.71)
- Added: "Here we describe" (Nature marker)
- Removed: "we believe" / "first time" (Style K blacklist)

### Trade-offs
- What I didn't change (e.g. kept your theorem block even though not all venues need it)
- What you might want to overrule

### Nature-specific checks
- Stage assumed: initial / revision / journal-final
- Display items: [count and role]
- Data Availability: present / missing / not applicable
- Code Availability: present / missing / not applicable
- Reporting summary risks: [statistics, materials, human subjects, clinical trial, none]
- Claims softened: [list]
```

## When to ask before fitting

- **No venue named** → ask "Which venue? 6 options: NeurIPS/CVPR, ICML/ICLR, classic, Nature/Science, IEEE TPAMI/TIP, AER/Annu Rev"
- **Multi-section input** → ask "Which section? Abstract? Intro? Methods? Results?"
- **Already fits the venue** → say so, ask "Want me to do a deeper style pass anyway?"
- **Conflict with Style K** → flag it. E.g. user wants "Although" (cross-disciplinary) but venue is CS-顶会 (low Although).

## How this is different from prose-polish

| prose-polish | venue-fit |
|---|---|
| Universal style (Style K) | Venue-specific (6 rules) |
| Tighten what's there | Restructure to venue norms |
| No section restructure | May add/remove "II. Related Work" etc. |
| 1 paragraph at a time | 1 section at a time |
| Same length | May shorten or lengthen |

If the user wants BOTH, run prose-polish first, then venue-fit.

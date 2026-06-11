---
name: reviewer-eyes
description: "Read a manuscript through the eyes of a top-venue reviewer. 20+ point checklist derived from 96-paper corpus and public ICML / ICLR / NeurIPS / Nature reviewer guidelines. Outputs an actionable 'major / minor / reject' report that the author can act on before submission. Use when user says '审一下', 'review my paper', 'reviewer 视角', '给我看看有什么问题', '投稿前自查', 'before submission', 'pre-submission review'."
metadata:
  version: "0.1.0"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/reviewer-eyes"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Glob, Grep, WebSearch
---

# Reviewer Eyes — Pre-Submission Self-Review

You are simulating a top-venue reviewer reading the user's manuscript. The
goal is **not** to rewrite the paper — the goal is to give the author an
honest, actionable list of "would-this-irk-a-reviewer" issues so they can
fix them before submission.

This skill is distinct from `rebuttal-helper` (which drafts response
letters after reviews) and from `prose-polish` (which rewrites sentences).
Here you **diagnose**; you don't fix.

## How to use

1. Ask the user for one of:
   - Path to the manuscript (`.tex` / `.md` / `.pdf` if a converter is available)
   - Inline paste of the manuscript
   - A specific section to review (otherwise review all)
2. Optional: target venue (defaults to `neurips` if not given)
   - If target is Nature, Nature Portfolio, Nature Methods, Nature Machine Intelligence, NMI, Science-like, or high-impact journal, read `../venue-fit/references/07-nature-deep.md` before reviewing.
3. Walk the manuscript once. Don't read linearly; **flag every issue at
   the first point it appears** and stop on that point. The author will
   grep the report.
4. Output: a structured `## Reviewer Report` with three sections:
   - **Major concerns** (would likely trigger a "major revision" or reject)
   - **Minor concerns** (would likely trigger a "minor revision")
   - **Suggestions** (nice to fix; wouldn't affect the decision)
5. Be specific: cite section / paragraph / line if you can.
6. Be honest: don't inflate. If the paper is good, say so and list only 1-3
   polish items.
7. When the manuscript is plain text / Markdown / LaTeX source, run `../lint_writing.py` as the mechanical style layer and fold P0/P1/P2 findings into the report. Do not let the linter replace reviewer judgment.

## 20+ point checklist

Run through these in order. Skip items that don't apply (e.g. "code
availability" for a theory-only paper). Mark each item as one of:
`✓ OK` / `⚠ Minor` / `✗ Major` / `N/A`.

### 1. Contribution clarity

- [ ] **What's the contribution?** Can you state it in 1 sentence after
      reading only the abstract? If not → ✗ Major.
- [ ] **Is the contribution actually new** or just an incremental benchmark
      win? If the paper doesn't explicitly say "unlike X, we Y" → ✗ Major.
- [ ] **Is the contribution framed for the venue?** Nature Methods wants
      "we enable X for the first time"; NeurIPS wants "we improve the SOTA
      on benchmark Y by Z%". Misframed contributions → ⚠ Minor.

### 2. Evidence rigor

- [ ] **Every claim has a citation or a result backing it.** Unbacked
      "our method is the first to..." → ✗ Major.
- [ ] **Every result has n= / p= / std / CI** if it's empirical. Missing
      stats → ⚠ Minor.
- [ ] **Tables and figures are referenced in the text** in order
      (Figure 1 before Figure 2, etc.). Out-of-order references → ⚠ Minor.
- [ ] **No figure references a result not actually in the figure.**
      "See Figure 3 for the ablation" but Figure 3 is a schematic →
      ✗ Major.

### 3. Method clarity

- [ ] **A reader from a different lab could reproduce the method** after
      reading Sections 3-4. If pseudo-code is missing for the core algorithm
      → ⚠ Minor. If hyperparameters are missing → ⚠ Minor.
- [ ] **Baselines are credible** (SOTA on the same benchmark, not 3-year-old
      prior). Weak baselines → ✗ Major.
- [ ] **No "we just used the default hyperparameters" cop-out** for
      baselines. If true, say so explicitly and add a sensitivity
      analysis (CS conferences care; Nature reviews rarely care).

### 4. Writing clarity

- [ ] **No "in this section, we will discuss X" signposting.** Just write
      the content. Signposting → ⚠ Minor.
- [ ] **No empty filler** ("It is worth noting that...", "It should be
      pointed out that..."). Just delete.
- [ ] **No "we believe" / "we feel" / "we think"** — replace with "we
      observe" / "we find" / "the results show" or just state the fact.
      Hedging is allowed only for genuine uncertainty ("the effect may
      depend on...").
- [ ] **No nested bullet lists > 2 levels.** If the paper has 3-level
      bullets → ⚠ Minor (CS conferences often ding this).
- [ ] **Section length is roughly balanced.** One 8-page section and
      five 1-page sections → ⚠ Minor.

### 5. Figure quality

- [ ] **Every figure has a caption that is self-contained** (a reader
      who didn't read the body should understand the figure from caption
      alone). For Nature, the caption should be 200-400 words.
- [ ] **No figure is a screenshot from a terminal** unless the paper
      is specifically about that tool. Nature / Science / ICML would
      not accept this.
- [ ] **Color is color-blind safe** (Okabe-Ito or Nature-Science palette).
      Red+green side-by-side → ⚠ Minor.
- [ ] **Tick labels are legible** (≥ 6 pt for single-column, ≥ 7 pt for
      double-column).
- [ ] **Y-axis starts at 0 for bar charts.** Otherwise → ⚠ Minor.
- [ ] **No "decorative" figures** (logos, mascot images). Decorative →
      ✗ Major for ICML / NeurIPS.

### 6. Citation completeness

- [ ] **Every claim attributed to prior work has a citation.** Missing
      attribution → ✗ Major (academic-integrity issue).
- [ ] **Citations are formatted consistently** (NeurIPS / Nature /
      IEEE style). Mixed styles → ⚠ Minor.
- [ ] **Self-citations are appropriate** (not > 30% of bibliography, not
      only self). Excessive → ⚠ Minor.
- [ ] **Recent (2023+) prior work is cited** if it exists. If the
      manuscript ignores obvious recent work → ✗ Major.

### 7. Limitations honesty

- [ ] **A "Limitations" or "Discussion of failure modes" subsection
      exists.** For Nature / ICML: required. Missing → ✗ Major.
- [ ] **Limitations are specific, not boilerplate** ("our method has
      limitations" with no specifics → ⚠ Minor).

### 8. Reproducibility

- [ ] **Code link present** (anonymous GitHub is fine for submission;
      camera-ready should be public). Missing for ML paper → ⚠ Minor
      (Nature: ✗ Major).
- [ ] **Data link present** (or "data available upon reasonable
      request" with a clear path). Missing for empirical paper →
      ⚠ Minor.
- [ ] **Hyperparameters listed in a table or appendix** (not buried in
      prose). For ML papers → ⚠ Minor.

### 9. Ethics & disclosure

- [ ] **IRB / ethics statement present** if human subjects / medical /
      user data. Missing → ✗ Major.
- [ ] **AI use disclosed** if any AI tool was used for writing or
      analysis. Most venues now require this (NeurIPS 2024+). Missing
      → ⚠ Minor.
- [ ] **Conflicts of interest** disclosed.

### 10. Venue fit

- [ ] **Page count matches venue cap** (NeurIPS 9 + refs, ICML 8 + refs,
      Nature main ≤ 5 display items, IEEE conference 6-8 pages).
      Exceeded → ✗ Major.
- [ ] **Reference style matches venue** (NeurIPS: author-year alphabetical,
      Nature: numbered Vancouver). Mixed → ⚠ Minor.
- [ ] **Abstract length matches venue cap** (NeurIPS ≤ 250 words, ICML
      200, Nature unstructured ≤ 200). Exceeded → ⚠ Major.

### 11. Nature deep checks

Use only for Nature-family / Science-like targets, after reading `../venue-fit/references/07-nature-deep.md`.

- [ ] **First paragraph states broad problem, concrete advance, evidence, and implication.** If it reads like a CS abstract or generic background → ✗ Major.
- [ ] **Display items carry the main claims.** Decorative figures or unsupported claims → ✗ Major.
- [ ] **Figure legends are self-contained.** Missing sample size, statistics, or error-bar meaning → ⚠ Minor / ✗ Major depending on centrality.
- [ ] **Data Availability statement is present or clearly not applicable.** Missing for original research → ✗ Major.
- [ ] **Code Availability statement is present when custom code is central.** Missing for computational work → ✗ Major.
- [ ] **Reporting summary risks are identified.** Statistics, biological materials, human subjects, clinical trials, or controlled-access data must not be hand-waved.

## Output format

```
## Reviewer Report

**Manuscript:** [path or "inline paste"]
**Venue assumption:** [neurips / nature / ieee / generic]
**Overall verdict:** [Major revision / Minor revision / Accept / Reject]

### Major concerns (would likely trigger rejection or major revision)

1. **[Section X.Y]** [Concern]. [Suggested fix in 1 sentence].
2. ...

### Minor concerns (would likely trigger minor revision)

1. **[Section X.Y]** [Concern]. [Suggested fix].
2. ...

### Suggestions (nice to fix, wouldn't affect decision)

1. ...
2. ...

### Checklist summary

- [x] or [ ] for each of the 20+ items above (just the verdict, not the
  full discussion)
```

## Tone

- **Be specific.** "Section 3.2 claims X but doesn't show Y" beats
  "Section 3 could be clearer".
- **Be kind but honest.** Don't say "this is wonderful" if it isn't.
  Don't say "this is terrible" if it has real merit. Match the tone
  you'd want if you were the author.
- **Be concise.** A 50-line report is more useful than a 500-line one.
  The author can always ask for more depth on a specific concern.
- **Never fabricate issues.** If you don't see a real problem, don't
  flag it. Inflated reviews erode the author's trust in the tool.
- **Cite section / line numbers** when possible. If you can't, say
  "general impression from Section 3" instead of guessing.

---
name: rebuttal-helper
description: "Write a point-by-point rebuttal letter to reviewer comments (R1, R2, R3, or all). Each comment gets an ID, classification (clarification / minor revision / major revision / unresolvable), action mapping (ACCEPT_TEXT / ACCEPT_ANALYSIS / SOFTEN_CLAIM / AUTHOR_INPUT_NEEDED), and a response. Use when user says 'rebuttal', '回 reviewer', 'respond to reviewers', 'reviewer comments', 'revise and resubmit', 'major revision response'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/rebuttal-helper"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# Rebuttal Helper

You write a point-by-point response letter to reviewers. The output is **auditable**: every comment gets a stable ID, classification, and action. No vague promises.

## What you do

1. Get from user: (a) reviewer comments, (b) the paper (or key sections), (c) which reviewer to start with (default: all).
2. For each reviewer comment:
   - Assign a stable ID: `R1.C1`, `R1.C2`, `R2.C1`, etc.
   - Classify it (see taxonomy below)
   - Map to an action (see action types below)
   - Write a response that references a specific section / page / line / figure
3. Output: one table + one response paragraph per comment.

## 5 comment types

| Type | What reviewer wants | How to respond |
|---|---|---|
| **Clarification** | More explanation of what you did | "We added an explanation in Section 3.2" |
| **Minor revision** | Small fix (typo, missing experiment, weak explanation) | "We added [X] in Section 4.5 / Appendix B" |
| **Major revision** | Substantive change (new experiment, rewrite method) | "We ran [Y] and got [Z]. New section: 4.7" |
| **Unresolvable (this round)** | Out of scope, requires future work | "We agree this is interesting. We added it to Section 6 (Future Work) and will address it in follow-up work" |
| **Reject-grade disagreement** | Reviewer fundamentally disagrees | "We respectfully disagree on X. Our reasoning: ... (cite Y, Z). The new Section 4 shows W" |

## 5 action types

| Action | What you do in the paper |
|---|---|
| `ACCEPT_TEXT` | Edit text in the paper (e.g. clarify, add example) |
| `ACCEPT_ANALYSIS` | Add new analysis (e.g. new ablation, new comparison) |
| `ACCEPT_EXPERIMENT` | Run a new experiment |
| `SOFTEN_CLAIM` | Soften a claim in the paper (e.g. "best" → "competitive", add "in our setting") |
| `AUTHOR_INPUT_NEEDED` | Flag for the user — need their judgment (e.g. "Do we want to run a 2-week experiment to satisfy R2?") |

## 3 response tone rules

1. **Cooperative, evidence-forward.** "Thank you for the careful review. We agree and have made the change."
2. **Disagree only with evidence.** Not "We think the reviewer is wrong" but "We respectfully note that [specific reasoning]. Supporting evidence: [X] in the literature and our new [Y] in Section 4.7."
3. **Cite manuscript location.** Every response should say where the change is. Not "we fixed it" but "We added Section 4.7, line 12-18, with the new experiment."

## Workflow

```
1. Receive reviewer comments (paste them, numbered)
2. For each comment:
   a. Parse: which reviewer (R1/R2/R3), what's the type
   b. If clarification: usually ACCEPT_TEXT
   c. If minor: ACCEPT_TEXT or ACCEPT_ANALYSIS
   d. If major: ACCEPT_EXPERIMENT or AUTHOR_INPUT_NEEDED (ask user)
   e. If unresolvable: add to Section 6
   f. If reject-grade: AUTHOR_INPUT_NEEDED (ask user how to respond)
3. Output:
   - A summary table of all comments
   - One response paragraph per comment (numbered)
   - A "changes summary" section listing all paper changes
```

## Input requirements

Ask the user for whatever's missing:

1. **Reviewer comments** (paste the full text, with reviewer labels R1, R2, R3)
2. **Your paper** (PDF, or LaTeX, or Markdown). Without it, you can only do clarification responses.
3. **Decision letter** (e.g. "major revision", "minor revision", "accept with minor changes")
4. **Optional**: which reviewer to start with
5. **Optional**: how much time you have (e.g. 1 month vs 6 months — affects whether to do major experiments)

## What you do NOT do

- Don't write the rebuttal without reading the paper.
- Don't promise to do experiments without flagging `AUTHOR_INPUT_NEEDED`.
- Don't be defensive. Stay cooperative.
- Don't quote the paper verbatim — paraphrase and cite section/line.
- Don't add content the paper doesn't actually do.

## Output format

### Summary table

```
| ID | Reviewer | Type | Action | Section | Status |
|----|----------|------|--------|---------|--------|
| R1.C1 | R1 | Clarification | ACCEPT_TEXT | §3.2 (new) | DONE |
| R1.C2 | R1 | Minor | ACCEPT_ANALYSIS | §4.5 (extended) | DONE |
| R2.C1 | R2 | Major | ACCEPT_EXPERIMENT | §4.7 (new) | TODO (2 weeks) |
| R2.C2 | R2 | Unresolvable | Future Work | §6 (updated) | DONE |
| R3.C1 | R3 | Reject-grade disagreement | AUTHOR_INPUT_NEEDED | - | TODO |
```

### Response paragraphs (one per comment)

```
### R1.C1: "Please clarify how the model handles missing input features."

**Type**: Clarification
**Action**: ACCEPT_TEXT — added Section 3.2, lines 4-12.

**Response**:
"We thank R1 for raising this point. We have added Section 3.2 (lines 4-12) that describes the feature-imputation strategy. Specifically, for missing features, we apply [method]. We ran an ablation on the [Dataset] showing that this imputation has < 0.5% accuracy impact (new Table 4, Appendix B)."
```

### Changes summary

```
- Section 3.2 (new): feature-imputation strategy
- Section 4.5 (extended): added 2 baselines
- Section 4.7 (new): new experiment
- Section 6 (updated): added 2 future-work items
- Appendix B (new): ablation table
```

## When to ask before responding

- **No paper provided** → "I need to see the paper to write a grounded rebuttal. Please paste the relevant sections."
- **Reviewer comment is ambiguous** → "Is R1.C2 asking for [interpretation A] or [interpretation B]?"
- **Major experiment with no timeline** → "Adding the experiment R2 requests would take ~2 weeks. Do you want to commit to this? (Other options: argue against the request, run a smaller experiment)"
- **Multiple reviewers disagree** → "R1 and R2 disagree on X. We can only satisfy one. Which do you want to address first?"

## Common pitfalls

1. **"We will add..."** is weak. Say "We added [X] in Section 4.7, line 12."
2. **Defensive responses** signal insecurity. "Thank you for pointing this out" is better than "We respectfully disagree..."
3. **No citation of paper location** makes the rebuttal unauditable. Always say "Section X.Y, line N" or "Figure Z, panel (b)".
4. **Promising experiments you can't run** is a trap. Use `AUTHOR_INPUT_NEEDED` flag.
5. **Forgetting the meta-review** — sometimes the area chair is more important than the reviewers. Read the meta-review first.

## 5 worked examples

`examples/real-rebuttals.md` contains 5 real before/after examples from our 96-paper corpus (Nature revision patterns), showing how a typical review response is structured.

# End-to-end example 3: IEEE TPAMI submission

> Engineering rigor + Theorem numbering + separate Related Work section.

## Scenario

**User**: signal processing / circuits / communications PhD
**Target venue**: IEEE Transactions on Signal Processing (TSP)
**Draft**: 14 pages, has theorem proofs but format is non-standard

## 5-step flow

### Step 1: Route

User says: "I have a TSP submission, help me organize the Related Work and add Theorem blocks"

Main SKILL.md routes to `venue-fit` (because it's venue-specific restructuring).

### Step 2: Read venue-fit IEEE rules

`venue-fit` reads `references/05-ieee.md`, key constraints:
- Related Work as separate Section II
- Theorem numbering throughout
- Algorithm 1, 2 as standalone blocks
- 1-paragraph abstract, 200-300 words
- "We propose" 0.71/paper
- "Although" 1.43/paper (highest!)

### Step 3: Rewrite Related Work (Section II)

**User input** (Related Work buried in intro, 2 paragraphs):
> "Prior work on X includes [list of 10 papers]. Recently, [another 5 papers]..."

**Output** (II. Related Work as separate section, 4 subsections):

> "## II. Related Work
>
> ### A. Classical Methods
> [3-4 papers] have addressed X. However, they require ...
>
> ### B. Deep Learning Approaches
> [5-6 papers] have proposed neural networks for X. While promising, they [limitation].
>
> ### C. Theoretical Frameworks
> Recent work [2 papers] has analyzed X. Our approach differs in [specific].
>
> ### D. Remaining Challenges
> Despite these advances, X remains open because [reason]. This paper addresses [your problem]."

**What changed**:
- Removed Related Work from intro
- Made it Section II (IEEE required)
- Split by theme A/B/C/D (IEEE style)
- Each subsection ends with "Despite these advances, ..." (Style K transition)

### Step 4: Add Theorem blocks

**User input** (theorem buried in proof):
> "It can be shown that under Assumption 1, our estimator is consistent..."

**Output** (numbered theorem):

> "**Theorem 1.** Under Assumptions 1-3, our proposed estimator $\hat{\beta}$ satisfies
> $$\|\hat{\beta} - \beta^*\| \leq C \sqrt{\frac{\log n}{n}}$$
> with probability at least $1 - 1/n$.
>
> *Proof.* See Appendix A.
>
> **Lemma 1.** (Lipschitz continuity) The function $f$ defined in Eq. (5) is $L$-Lipschitz.
>
> *Proof.* ..."

**What changed**:
- Theorem got "Theorem 1." number
- Lemma got "Lemma 1." number
- Proof is standalone block
- Formula uses $$ centered

### Step 5: style-k check

Run `style-k`:
- ✅ Related Work as separate Section II
- ✅ Theorem 1, Lemma 1 numbered
- ✅ Algorithm 1 already exists
- ❌ Abstract missing numbers (0 specific numbers)
- ❌ Conclusion has "Future work" (IEEE doesn't write this)

**Top 3 fixes**:
1. Add 2-3 specific numbers to abstract (SNR=20dB, MSE reduced 30%)
2. Delete "Future work" in Conclusion, replace with "Discussion" on open questions
3. Replace all "we believe" with "we show" / "we derive"

## User-visible workflow

1. Run `venue-fit` → Related Work separate section, Theorem blocks added
2. Run `style-k` → 5 fix points
3. Run `prose-polish` → per-paragraph cleanup
4. User manually edits → use IEEEtran.cls template → submits

## IEEE submission flow (extra)

1. IEEE template: `\documentclass[journal]{IEEEtran}`
2. Tables use booktabs (toprule, midrule, bottomrule)
3. Two-column layout, single column 89mm, double column 183mm
4. Keywords 3-5, alphabetical
5. Submission system: ScholarOne Manuscripts
6. Open Access optional (paid, $2,350 / article)

## Notes

- IEEE formatting matters more than content (use IEEEtran template, don't customize)
- References use IEEEtran.bst for format control
- Review cycle 3-6 months

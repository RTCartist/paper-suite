---
name: deai-taste
description: "Strip the LLM 'AI taste' out of a manuscript or paragraph. Diagnoses and rewrites mechanical transitions, itemized list padding, hollow phrases, generic contributions, em-dash overuse, unnecessary bold / italic / quote marks, parallel structure abuse, and other patterns that top-venue reviewers (NeurIPS / ICML / ICLR / Nature / Science) flag as 'looks AI-generated'. Use when user says '去 AI 味', 'deAI', 'humanize', 'looks like chatgpt', '审一下 AI 痕迹', 'remove AI tone', 'reduce AI tell'."
metadata:
  version: "0.1.0"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/deai-taste"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# De-AI-Taste — Strip the LLM fingerprints from your manuscript

The goal: make a paragraph that a top-venue reviewer would not flag as
"looks AI-generated". The diagnosis is rule-based; the rewrite is rule-based.
Both are derived from observing what 200+ NeurIPS / ICML / ICLR / Nature
reviewers consistently call out as "AI tells".

This is a **complement** to `prose-polish` (which polishes for clarity and
venue voice). `deai-taste` is specifically about removing the LLM
fingerprints that a careful reviewer will spot.

## The 12 rules

Each rule has:
- **What the AI does** (the pattern)
- **Why a reviewer flags it** (the rationale)
- **How to fix** (the rewrite recipe)

### Rule 1: No signposting

- **Pattern:** "In this section, we will discuss X." / "In what follows,
  we describe..." / "The remainder of this paper is organized as follows."
- **Why:** Top venues treat this as filler. Reviewers assume the author is
  padding word count.
- **Fix:** Delete the sentence. Start the section with the actual content.

### Rule 2: No nested bullets deeper than 2 levels

- **Pattern:** `\item` inside `\item` inside `\item`, or 3-level markdown.
- **Why:** Deeply nested bullets are hard to read and are a strong LLM
  signal. CS conferences in particular ding this.
- **Fix:** Flatten to prose, or use 2-level max. If the structure really
  has 3 levels, use a small table or a sub-figure instead.

### Rule 3: No "we believe / we feel / we think"

- **Pattern:** "We believe that our method..." / "We feel the results
  suggest..."
- **Why:** Hedging without epistemic basis. Either the data supports
  the claim or it doesn't. "We believe" is a verbal filler.
- **Fix:** Replace with "we observe" / "we find" / "the results show"
  / "the data are consistent with" / or just state the fact.

### Rule 4: No em-dash overuse

- **Pattern:** More than 2 em-dashes per page, especially in
  parenthetical asides. ("Our method — which we will call X — is faster
  than Y — the prior best — by 12%.")
- **Why:** Em-dashes are an LLM favorite for "smooth" flow. Top venues
  (especially ICML) flag this; reviewers find it distracting.
- **Fix:** Replace with a comma + relative clause, or break into two
  sentences. ("Our method, which we will call X, is 12% faster than Y,
  the prior best.")

### Rule 5: No "It is worth noting that..." / "It should be pointed out that..."

- **Pattern:** Any sentence whose main job is to flag that the next
  sentence exists.
- **Why:** Pure filler. Says nothing the next sentence doesn't.
- **Fix:** Delete the sentence.

### Rule 6: No unnecessary bold / italic / quote marks for emphasis

- **Pattern:** "The **key insight** is that..." / "Our method achieves
  *state-of-the-art* performance" / ""novel" framework"
- **Why:** Real academic prose uses italics for terms being defined, not
  for emphasis. Bold is reserved for the rare warning / takeaway. AI
  uses bold / italic / quotes as a visual proxy for "important".
- **Fix:** Remove the formatting. If the term is being defined, italicize
  it once at definition time. If it's truly a key insight, the context
  should make it clear without bolding.

### Rule 7: No "comprehensive" / "robust" / "novel" / "cutting-edge"

- **Pattern:** "comprehensive study", "robust framework", "novel
  approach", "cutting-edge technique"
- **Why:** These are filler adjectives. "Comprehensive" means "we
  considered multiple baselines". "Novel" means "we are the first to
  do X". "Cutting-edge" means nothing. Top venues flag every instance.
- **Fix:** Replace with the concrete claim.
  - "comprehensive study" → "we evaluate on 5 benchmarks across 3
    domains" (and then list them)
  - "robust framework" → "the method degrades by <2% under distribution
    shift" (and show the table)
  - "novel approach" → "to our knowledge, the first method to ..."
  - "cutting-edge" → just delete

### Rule 8: No parallel-structure abuse

- **Pattern:** "X is fast, accurate, scalable, robust, generalizable,
  interpretable, and easy to implement." Seven adjectives in a list
  with no specifics.
- **Why:** AI generates these by listing every positive adjective. Real
  papers make specific claims tied to evidence.
- **Fix:** Replace with the specific claim + evidence.
  - "X is fast" → "X runs in 12ms on ImageNet, 3x faster than Y"
  - "X is interpretable" → "Figure 4 shows X's attention maps
    align with human-annotated regions in 89% of cases"

### Rule 9: No "leverage" / "utilize" / "facilitate"

- **Pattern:** "We leverage a transformer to..." / "We utilize a
  pre-trained model..." / "This facilitates better convergence..."
- **Why:** AI filler verbs. "Leverage" means "use". "Utilize" means
  "use". "Facilitate" means "help". Top venues: "We use", period.
- **Fix:** Replace with "use" / "help" / "enable".

### Rule 10: No "delve into" / "navigate the landscape" / "tapestry"

- **Pattern:** "We delve into the problem..." / "We navigate the
  landscape of..." / "the rich tapestry of multimodal learning"
- **Why:** These are ChatGPT-isms. No academic paper anywhere in the
  last 50 years used "tapestry" to mean "set of methods".
- **Fix:** Just delete. "We study the problem" or "we investigate X".

### Rule 11: No "In conclusion, ..." / "To summarize, ..." signposting

- **Pattern:** Paragraph that starts with "In conclusion, we have
  shown..." or "To summarize, our method achieves..."
- **Why:** Signposting in the conclusion is redundant. The reader just
  read the paper.
- **Fix:** Start the conclusion with the takeaway. "Our method
  outperforms prior work on 4 of 5 benchmarks while using 1/3 the
  parameters."

### Rule 12: No "On the one hand ... On the other hand ..."

- **Pattern:** Long balanced framing before stating the position.
- **Why:** AI over-hedges. Real academic writing states the trade-off
  in 1 sentence and moves on.
- **Fix:** State the position first, then the trade-off.
  - "On the one hand, X is faster. On the other hand, Y is more
    accurate. We choose X." → "We choose X for its 3x speedup, at
    the cost of 1% accuracy."

## How to use

1. Ask the user for one of:
   - A specific paragraph to de-AI-taste
   - The full manuscript (text or path)
   - A specific section (introduction, related work, methods, etc.)
2. Optional: target venue. Different venues care about different
   rules. NeurIPS / ICML are most sensitive (rules 2, 4, 7, 9, 10).
   Nature is more lenient on 4, 7, 9 but cares about 1, 6, 11.
3. For each rule that fires, point to the specific sentence and
   propose a rewrite. Do not rewrite the entire paragraph at once;
   the author should see the diff.
4. After the rewrite, re-read the paragraph and verify:
   - It still says the same thing
   - It does not regress into other AI tells
   - It does not lose precision (e.g. "X is fast" → "X is fast" without
     saying what "fast" means)
5. Run `../lint_writing.py` on the rewritten paragraph when returning final prose. Fix P0 findings and report remaining P1/P2 findings as residual AI-tell risks.

## Output format

```
## De-AI-Taste Report

**Paragraph(s):** [path / inline / section]
**Venue assumption:** [neurips / nature / generic]

### Issues found

| # | Rule | Sentence | Suggested rewrite |
|---|------|----------|---------------------|
| 1 | R4 (em-dash) | "Our method — which is fast — beats X." | "Our method, which is 3x faster than X, beats X on 4 of 5 benchmarks." |
| 2 | R7 (filler adj) | "We propose a comprehensive framework." | "We propose a framework that evaluates on 5 benchmarks." |
| ... | ... | ... | ... |

### Rewritten paragraph

[full rewrite, in place]

### Residual AI tells (post-edit)

[list any rule that still fires, plus `lint_writing.py` P1/P2 findings, or "no residual tells"]
```

## Limits

- This skill is **English-first**. Chinese prose has its own AI tells
  ("值得注意的是", "首先, 其次, 最后" three-step scaffolding, etc.)
  which are not covered here. If the user pastes Chinese, route to
  `prose-polish` instead and ask for English output.
- This skill does not detect deep style mimicry (e.g. emulating
  a specific author). That is a separate problem.
- This skill does not check for fabrication. If a claim is factually
  wrong, `reviewer-eyes` will catch it (rule 2 in the 20-point
  checklist). This skill only catches style.

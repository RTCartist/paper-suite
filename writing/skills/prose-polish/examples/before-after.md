# Prose Polish — 5 Real Before/After Examples

> These examples are based on our 96-paper corpus的人工 rewriting, **no direct quotes from any paper**. Each example notes the original style source (Kaiming / Nature / IEEE / Classic), used for teaching.

---

## Example 1: Kaiming style (CS top-tier vision) — short, tight

**Before** (typical AI-generated):
> "Furthermore, it is worth noting that our proposed method leverages a novel approach to delve into the problem of X. Our results underscore the pivotal importance of Y, showcasing significant improvements over state-of-the-art methods."

**After** (Style K style, short):
> "Our method addresses X. Results in Section 4 show Y improves by 3.7% over the strongest baseline (Table 1)."

**Why**:
- Removed "Furthermore" (filler)
- Removed "it is worth noting that" (filler)
- Removed "leverages a novel approach to delve into" (3 AI words)
- Removed "underscore the pivotal importance" (2 AI words)
- Removed "showcasing significant improvements over state-of-the-art methods" (3 AI words)
- Added "Results in Section 4" (explicit navigation, journal style)
- Added specific number "3.7%" (number > adjective)

**Word count**: 31 → 21 (32% shorter, short sentences are Kaiming style)

---

## Example 2: Nature style — 5-section abstract

**Before** (AI-written abstract):
> "It is widely recognized that X is a fundamental problem. Many researchers have studied Y. However, existing methods suffer from limitations. We propose a novel approach that addresses these limitations. Our results demonstrate significant improvements."

**After** (Nature 5-section, journal-final):
> "X is fundamental to [domain] (Context, 1 sentence).
>
> However, current methods cannot [specific capability] (Problem).
>
> Here we describe [our approach] (Approach).
>
> On [benchmark], our method achieves [number]% (Results, 1-2 sentences).
>
> These results suggest [implication] (Implications)."

**Why**:
- Removed "It is widely recognized that" (filler + empty)
- Removed "Many researchers have studied" (empty)
- Removed "novel approach" (Nature editor suggests delete)
- Removed "demonstrate significant improvements" (3 AI words)
- Added Nature marker "Here we describe" (P1 required)
- 5-section structure (Context/Problem/Approach/Results/Implications)

---

## Example 3: IEEE TPAMI style — rigorous theorem style

**Before** (AI-written Method section):
> "In this section, we delve into the intricate details of our proposed method. We utilize a multifaceted approach that leverages cutting-edge techniques."

**After** (IEEE style, rigorous):
> "We describe the proposed approach. Let $x \in \mathbb{R}^d$ be an input. **Theorem 1.** Under Assumption A1, our estimator $\hat{\beta}$ is consistent with rate $O(n^{-1/2})$.
>
> *Proof.* See Appendix A.
>
> **Lemma 1.** (Lipschitz continuity) The function $f$ defined in Eq. (5) is $L$-Lipschitz.
>
> *Proof.* ..."

**Why**:
- Removed "delve into the intricate details" (2 AI words)
- Removed "utilize a multifaceted approach that leverages cutting-edge techniques" (4 AI words + marketing)
- Added Theorem numbering (IEEE required)
- Added math symbols (technical content)
- Added Proof environment (IEEE rigorous paradigm)

---

## Example 4: Classic school (1998-2014 old-school) — short, transition

**Before** (AI mimicking old-school):
> "It is interesting to note that although X has achieved significant success, it cannot Y. We believe that Z is the underlying reason."

**After** (Classic school short paragraph):
> "Although X achieves high accuracy, it cannot handle Y. We attribute this to Z."

**Why**:
- Removed "It is interesting to note that" (filler)
- Removed "significant success" (empty adjective)
- Removed "We believe that" (Nature/CS editor suggests delete)
- Changed "the underlying reason" → "this" (old-school short sentences)
- "X achieves high accuracy" → add specific number: 92.3%

---

## Example 5: Cross-disciplinary (economics/statistics school) — Although transition argumentation

**Before** (AI-written intro):
> "Many researchers have studied the effect of X on Y. It is widely recognized that this is an important question. We propose to investigate this further using a novel dataset."

**After** (Economics school, Although transition):
> "Although X has been widely studied (refs), the mechanism by which X affects Y remains contested. Using the 2020 [Dataset] (N=1,200), we exploit a [natural experiment / IV strategy] to identify the causal effect.
>
> We find a positive effect of X on Y (β=0.12, SE=0.04, p<0.01). This effect is robust to [specification checks]."

**Why**:
- Removed "Many researchers have studied" (empty)
- Removed "It is widely recognized that this is an important question" (empty)
- Removed "novel dataset" (AI word)
- Added "Although" transition (cross-disciplinary派 2.11/paper, highest)
- Added "remains contested" (economics debate context)
- Added "exploit a natural experiment" (Identification Strategy economics marker)
- Added "β=0.12, SE=0.04, p<0.01" (statistics school standard)
- Added "robust to specification checks" (economics派 robustness test)

---

## Common patterns

Every example's **AI version** features:
- Multiple AI high-frequency words
- Abstract adjectives (significant / pivotal / intricate)
- Vague quantification (many / few)
- "It is worth noting" filler
- No numbers

**Style K version's** features:
- Specific numbers (3.7%, 92.3%, 0.12)
- Explicit navigation (Section 4, Table 1)
- Venue markers ("Here we" for Nature, "We propose" for IEEE)
- Short sentences (15-25 words)
- "Although" transition when needed (cross-disciplinary)
- Theorem numbering when needed (IEEE)

---

## Practice recommendation

Take your own recent paper draft, run it through prose-polish, then compare:
1. How many AI words deleted?
2. How many specific numbers added?
3. How much was sentence length P90 reduced?
4. Still have "Furthermore/Moreover"?

If all 4 answers satisfy you, this passage has been polished.

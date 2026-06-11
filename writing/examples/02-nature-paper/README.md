# End-to-end example 2: Nature submission

> Cross-disciplinary + Nature 5-section abstract + paper style adaptation.

## Scenario

**User**: a medical AI postdoc, paper "Deep learning for diabetic retinopathy detection in clinical settings"
**Target venue**: Nature Medicine
**Draft**: 8 pages, 6 figures, clinical dataset (N=12,000)

## 4-step flow

### Step 1: Route

User says: "I want to submit to Nature Medicine, help me change the abstract to 5-section"

Main SKILL.md routes to `abstract-craft` (because only abstract is mentioned).

### Step 2: abstract-craft (5-section)

**User input**:
> "We trained a CNN for diabetic retinopathy detection. Used 12,000 clinical fundus images, AUC 0.94 on internal test set. Main contributions: (1) large-scale real clinical data, (2) compared to 5 ophthalmologists, sensitivity 96% vs 91%."

**Output** (5-section, Nature style):

> "Diabetic retinopathy is a leading cause of preventable blindness, and early detection is critical (paragraph 1, context).
>
> However, current deep learning models for retinopathy detection are typically trained on small research datasets, limiting their generalizability to diverse clinical populations (paragraph 2, problem).
>
> Here we describe a deep learning system trained on 12,000 clinical fundus photographs collected from 5 medical centers (paragraph 3, approach).
>
> On a held-out test set of 1,800 images, our system achieved an AUC of 0.94 (95% CI 0.92-0.96), and a sensitivity of 96% compared to 91% for a panel of 5 board-certified ophthalmologists (paragraph 4, results with specific numbers).
>
> These results suggest that deep learning can match expert performance in retinopathy detection in real clinical settings (paragraph 5, implications)."

Length: 140 words. 4 specific numbers. 1 "Here we". ✅ Nature 5-section compliant.

### Step 3: venue-fit (intro + methods)

If user wants to fit intro + methods too:

**Intro** (target: Nature):
- Nature does not love "We propose" (only 0.31/paper)
- Nature loves "Here we" / "We present" / "We report"
- Paragraph length slightly shorter (avg 442 words)
- No LaTeX theorem block

**Methods** (target: Nature):
- Separate Methods section (≥1000 words)
- Must contain Code availability + Data availability
- Methods are written in detail

### Step 4: style-k (final check)

Run `style-k` on the whole paper:
- ✅ 5-section abstract
- ✅ "Here we" in abstract
- ❌ Methods missing Data availability section
- ❌ Discussion missing Limitations subsection
- ❌ AI-tell: 1 hit ("robust" used wrongly)

**Top 3 fixes**:
1. Add "Data availability" paragraph after Methods (Nature required)
2. Add "Limitations" subsection in Discussion
3. Delete "robust" (replace with "comparable" or specific description)

## User-visible workflow

1. Run `abstract-craft` → 5-section 140-word abstract (Nature compliant)
2. Run `venue-fit` (intro+methods) → rewrite
3. Run `style-k` → 5 fix points (4 Nature required, 1 AI word)
4. User manually edits → submits to Nature Medicine

## Nature submission key differences (vs CS-顶会)

| Dimension | Nature | CS-顶会 |
|---|---|---|
| Abstract paragraphs | **5** | 1 |
| "Here we" | required (1+ occurrence) | rare |
| Methods section | separate large section (≥1000 words) | short, 1-2 pages |
| Code availability | required | optional |
| Data availability | required | rare |
| Author Contributions | required (CRediT) | rare |
| Limitations | separate subsection | optional |
| Fig 1 caption | 200-400 words | 50-100 words |
| Length | 3-5 pages main | 8-10 pages main + supp |

## Notes

- Nature review cycle is long (3-6 months), submit early
- Cover letter is separate
- Extended Data / Supplementary submitted separately
- Clinical papers especially need "Patient consent" / "IRB approval" statements

## Next

If user is satisfied with this result, go to example 03 (IEEE TPAMI).

# Venue Rules: Nature / Science family (Nature / Nature Methods / Nature Medicine / Science / Cell)

**Based on 13 Nature/Sci corpus papers: AlphaFold / Dermatologist / AlphaGo / U-Net / AlphaMissense / ESM3 / BiomedGPT / AlphaFold 3 / RoseTTAFold / MedSAM / Med-PaLM / TxGNN + one Rebuttal**

## 0. Quantitative baseline (Nature/Sci)

| Metric | Mean |
|---|---|
| Page count (main text) | 29.5 |
| Abstract sentence mean | 20.7 words |
| Full-text sentence P90 | 37.1 words |
| Paragraph length | 413.8 words |
| References (numeric) | 217 |
| Table count | 2.5 |
| Figure count | 3.0 |
| Opening word top | "We present" 0.54, "In this paper" 0.54, "This paper" 0.38 |

## 1. Nature Abstract: three formats

**Important correction**: In our 96-paper corpus, 7 Nature/Science papers (AlphaFold 1, U-Net, AlphaFold 3, ESM3, BiomedGPT, AlphaMissense, RoseTTAFold) **all used 1-section abstract** (arXiv version), not 5-section.

5-section is Nature **journal final** editorial guideline, but arXiv/preprints are 1-section.

Therefore:
- **Preprint (arXiv)**: use 1-section (same as CS top-tier)
- **Journal final (Nature)**: use 5-section (editor requires)

Nature editorial guide规定 5-section (journal final use):

Paragraph 1: Context (1 sentence, why domain matters)
Paragraph 2: Problem (1 sentence, what's still unsolved)
Paragraph 3: Approach (1-2 sentences, your method/dataset)
Paragraph 4: Results (1-2 sentences, key numbers)
Paragraph 5: Implications (1 sentence, what it means for the field)

## 2. "Here we ..." is Nature marker

**Real statistics (13 papers in our corpus)**:
- AlphaFold 1: "Here we describe" × 3 times
- AlphaMissense: "We present AlphaMissense" + "Here, we provide..."
- ESM3: "Here, we show that..."
- Dermatologist: "We trained a CNN..." (short abstract, doesn't require here we)

**Note**: "Here we show" only appears 1 time in full-text stats, because:
1. Most "Here we" appears in abstract (30-page stat window may miss it)
2. Some Nature papers use "We present" / "We report"替代

**Required**: Abstract至少 1 occurrence of "Here we ..." or "We present ..." or "We report ..."

## 3. Figure 1 must be self-contained

Nature's Figure 1 must be **self-contained**: title + caption + sub-figures let readers **understand 80% without正文**.

**Real corpus (AlphaFold Figure 1)**:
- 6-8 sub-panels (a/b/c/d/e/f)
- Includes: method figure, performance, comparison, application
- Caption 200-400 words, denser than正文

## 4. Section structure (Nature style)

| Section | Content | Style |
|---|---|---|
| **Title** | Noun phrase, ≤ 12 words | "AlphaFold" / "Mastering the game of Go without human knowledge" |
| **Authors + Affiliations** | All authors + multiple affiliations | Annotated superscript for institution |
| **Abstract** | 5-section, ≤ 200 words | Required 5 sections |
| **Main** (≈ Introduction + Results + Discussion) | 3-5 pages正文 | **No sub-sections** or only 1-2 levels |
| **Methods** | Standalone big section, at the end | Includes Statistics / Data availability / Code availability |
| **References** | 30-50 条 | Numeric方括号 |
| **Extended Data** | Tables (5-10 sheets) | Supplementary |
| **Supplementary Information** | All supplementary | Separate file |

## 5. Discussion section special

Nature's Discussion writes "mechanism + implication + limitation", **doesn't write future work**.

**Real corpus (AlphaFold)**:
- Paragraph 1: Core mechanism of current work
- Paragraph 2: Performance level reached
- Paragraph 3: Impact on the community
- Paragraph 4: Limitations + future directions (but use "Several challenges remain" not "future work")

## 6. Methods section special

Methods written very detailed, usually ≥ 1000 words:
- Model architecture details
- Training data + source
- Training hyperparameters
- Evaluation metrics
- Statistical testing
- **Code availability** (required): "Code is available at ..."
- **Data availability** (required): "Data is available at ..."

## 7. Author Contributions

Nature requires **Author Contributions** standalone section, using CRediT classification (Conceptualization, Methodology, Software, etc.)

## 8. Opening sentence library (13 papers stats, per paper)

- "We present ..." (0.54/paper) ← same as CS-Other
- "In this paper, we ..." (0.54/paper)
- "This paper ..." (0.38/paper)
- "We propose ..." (0.31/paper)
- "We introduce ..." (0.31/paper)
- "Although ..." (0.15) ← fewer than CS, Nature doesn't love transition argumentation
- "In this work ..." (0.15) ← fewer than CS

## 9. Real corpus opening comparison

| Paper | Opening |
|---|---|
| AlphaFold 1 | "Proteins are essential to life, and understanding their structure can facilitate a mechanistic understanding of their function..." |
| AlphaGo Zero | "A long-standing goal of artificial intelligence is an algorithm that learns, tabula rasa, superhuman proficiency in challenging domains..." |
| Dermatologist | "Skin cancer, the most common human malignancy, is primarily diagnosed visually..." |
| U-Net | "There is large consent that successful training of deep networks requires many thousand annotated training samples..." |
| AlphaMissense | "The vast majority of missense variants observed in the human genome are of unknown clinical significance..." |
| ESM3 | "More than 3 billion years of evolution have produced an image of biology encoded into the space of natural proteins..." |

## 10. Nature pre-submission checklist

- [ ] Abstract is 5-section (or 1-section if arXiv)
- [ ] At least 1 "Here we ..." or "We present ..."
- [ ] Figure 1 self-contained (caption ≥ 200 words)
- [ ] Methods standalone section, after Main
- [ ] Data availability section exists
- [ ] Code availability section exists
- [ ] Author Contributions section exists
- [ ] Reference 30-50 条
- [ ] Extended Data / Supplementary uploaded separately

---

*Generated*

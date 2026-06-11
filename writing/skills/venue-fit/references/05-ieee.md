# Venue Rules: IEEE family (TPAMI / TIP / TNNLS / JSTSP / TSP / TASLP)

**Based on 14 IEEE corpus papers: Compressed Sensing (Donoho) / Swin Transformer (TPAMI long version) / Deep Learning (LeCun) / Restormer (TIP) / YOLO9000 / MWFormer (TIP) / Multimodal Survey / Diffusion Survey / Open Vocabulary Survey / Foundation Models Medical AI + 1 video Swin + 1 3D Survey + 1 SLAM survey + 1 GNN survey**

## 0. Quantitative baseline (IEEE)

| Metric | Mean |
|---|---|
| Page count (main text) | 16.3 |
| Abstract sentence mean | 25.7 words |
| Full-text sentence P90 | 40.9 words |
| Paragraph length | 500.0 words |
| Table count | 5.3 |
| Figure count | 3.9 |
| Opening word top | "We propose" 0.71, "Although" 0.50, "In this paper" 0.50 |

## 1. IEEE style's core features

**Clear differences from CS top-tier**:

1. **"We propose" 0.71/paper** ← dominant high frequency (CS-Vision only 0.20)
2. **Page count 16.3**偏多 (CS-Vision 19.9 but 1/3 is references)
3. **Abstract 25.7 words/sentence**偏长 (technical statement-heavy)
4. **Figures fewer 3.9/paper** but each high info density (double column)
5. **Equation numbering贯穿全文** Theorem 1, Lemma 2

## 2. Section structure (IEEE TPAMI standard)

| Section | Content | Style |
|---|---|---|
| **Abstract** | 1段 200-300 words | Not divided into 5 sections (differs from Nature) |
| **I. Introduction** | 1.5-2 pages, includes motivation + contributions | "Section II discusses related work" explicit navigation |
| **II. Related Work** | Standalone section, 1-2 pages | Sub-divided by topic |
| **III. Method / Proposed Approach** | 3-5 pages, includes Theorem | Theorem/Lemma numbered |
| **IV. Experiments** | 3-4 pages, includes SOTA comparison + ablation | At least 3 baselines |
| **V. Conclusion** | 1段 | Doesn't write future work |
| **References** | 50-100 条 (IEEE long paper) | IEEEtran.bst format |

## 3. Theorem / Lemma / Proof paradigm

IEEE journals' most significant feature is **theorem numbering throughout**:

**Required**:
- Algorithm 1, Algorithm 2 standalone block
- Complexity analysis independent段: "The complexity is O(n log n)"
- Experimental verification: ablation tables prove theorem assumptions

## 4. Abstract must include 5 items

- [ ] Problem (1-2 sentences)
- [ ] Limitation of existing methods (1 sentence)
- [ ] Your method (2 sentences)
- [ ] Key numbers (1-2 sentences)
- [ ] Verification / result significance (1 sentence)

**Difference from Nature**: IEEE abstract is 1 paragraph (200-300 words), not 5 sections

## 5. Related Work standalone section (IEEE required)

**Style**:
- Sub-divided by topic, not by time
- Each sub-section ending "Despite these advances, [your problem] remains open."
- Don't do "author list" citation (X proposed Y, then跳到 next one)

## 6. References style

- 50-100 条 (TPAMI journals 80-100 common)
- Numeric方括号: [1], [2]
- Self-cite比例 ≤ 20%
- Must cite IEEE flagship (TPAMI/TIP/TSP) + cross-disciplinary flagship (Nature/Science)
- IEEEtran.bst controls format

## 7. Tables and Figures

- **Table caption above table**, short description (1-2 sentences)
- **Figure caption below figure**, long description (4-6 sentences)
- Double column IEEEtran: single column 89mm, double column 183mm
- Tables must use booktabs, toprule midrule bottomrule

## 8. Visual specifications

- Font size 10pt (TPAMI default)
- Two-column layout
- Times New Roman font
- Algorithm block use algorithm environment
- Key formulas don't write "Eq. (1)", write "Equation (1)" or "(1)"

## 9. Opening sentence library (14 papers stats, per paper)

- "We propose ..." (0.71) ← signature high frequency
- "Although ..." (0.50)
- "In this paper, we ..." (0.50)
- "In this work, we ..." (0.21)
- "We describe ..." (0.21)
- "We introduce ..." (0.14)
- "This paper ..." (0.14)
- "We demonstrate ..." (0.07)

## 10. Differences from CS top-tier / Nature

| Dimension | CS top-tier | IEEE | Nature |
|---|---|---|---|
| "We propose" | 0.20-0.50 | **0.71** | 0.31 |
| "We present" | 0.50-1.00 | 0.21 | 0.54 |
| "Although" | 0.65 | 0.50 | 0.15 |
| Abstract sentence mean | 19.7-23.4 | 25.6 | 20.7 |
| Related Work section | Short/merged | Standalone big section | Usually not set单独 |
| Theorem | Rare | Required | Occasional |
| Abstract sections | 1 | 1 | 5 |

## 11. Real corpus opening

| Paper | Opening |
|---|---|
| Swin (Liu 2021) | "This paper presents a new vision Transformer, called Swin Transformer..." |
| Restormer (TIP 2022) | "Since convolutional neural networks (CNNs) perform well at learning generalizable image priors..." |
| MWFormer (TIP 2024) | "Images captured in real-world scenarios often suffer from multiple weather-related degradations..." |
| Compressed Sensing (Donoho) | "Suppose x is an unknown vector in R^m..." |

## 12. IEEE pre-submission checklist

- [ ] Use IEEEtran.cls (documentclass[journal]IEEEtran)
- [ ] 1段 abstract, 200-300 words
- [ ] Related Work standalone as Section II
- [ ] Theorem/Lemma numbering throughout
- [ ] Algorithm 1, 2 standalone blocks
- [ ] At least 3 SOTA baselines + 1 ablation + 1 efficiency comparison
- [ ] 50-100 条 References, IEEEtran.bst
- [ ] Table caption above table, Figure caption below figure
- [ ] Use booktabs (toprule, midrule, bottomrule) not hline
- [ ] Two-column layout, single column 89mm
- [ ] Keywords 3-5, alphabetical
- [ ] **Don't write future work**

---

*Generated*

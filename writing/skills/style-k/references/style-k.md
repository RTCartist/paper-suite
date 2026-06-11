# Style K — Cross-venue Universal Writing Guide

> "Style K" = 12 rules + 4-philosophy distilled from a 96-paper corpus (Kaiming He papers, classic papers, cross-disciplinary papers) by **median statistics** that exclude supplementary material.
> **Statistical limitations**: see end of file. 6 groups with 9-20 papers each; some conclusions (especially cross-disciplinary n=9) have wide error bars.

---

## 0. Style K — 4-philosophy

> **One claim per paragraph. Numbers, not adjectives. Figures first, words after. No filler.**

These 4 sentences are the highest-frequency consensus from 96 papers — not a single-school preference, but what all good papers share.

---

## 1. Quantitative baseline (across 96 papers, median)

| Metric | Median | Range | Meaning |
|---|---|---|---|
| Abstract sentence mean | 23.0 words | 21-26 | Short, direct into method |
| Full-text sentence P90 | 36.0 words | 32-39 | No more than 40 words |
| Paragraph mean length | 472 words | 416-557 | 1 idea per paragraph |
| Page count (main text) | 17.0 | 13-30 | Excluding supplementary |
| Table count | 4 | 2-9 | |
| Figure count | 5 | 4-7 | |
| Refs (numeric only) | 50 | 26-64 | author-year citations not counted |

---

## 2. Style K's 12 ironclad rules

### 2.1 One claim per paragraph

- 4-8 lines per paragraph
- First sentence is the topic sentence, no topic switch mid-para
- ≥ 3 sentences, but ≤ 8 sentences per paragraph (split if too long)

### 2.2 Numbers, not adjectives

- ❌ "Our method significantly improves performance"
- ✅ "Our method improves accuracy by 3.7%"

Numbers must come with ± std or sample size.

### 2.3 Figures first, words after

- Don't write text descriptions of figures before drawing the figure
- Figure 1 must be self-contained: caption ≥ 200 words (Nature style) / 100 words (CS style)
- When referencing figures, give specific numbers: "Fig. 1(b) shows that accuracy reaches 92.3%"

### 2.4 No filler connectives

**Forbidden**:
- "Furthermore", "Moreover", "Additionally", "In addition"
- "Firstly, ... Secondly, ... Finally, ..."
- "It is worth noting that ..."
- "It should be pointed out that ..."
- "We believe that ..."
- "It can be seen from Fig. 1 that ..."

**Use sentence flow instead**:
- Causal: "as", "because", "so", "thus", "therefore"
- Concessive: "although", "but" (use sparingly)
- Listing: just list, no connective

### 2.5 No future tense speculation

- ❌ "This will be useful for ..."
- ❌ "We might be able to ..."
- ✅ "This enables ..."
- ✅ "Our approach can ..."

### 2.6 Tense rules

| Section | Tense | Example |
|---|---|---|
| Abstract | Present | "We propose a method that ..." |
| Intro background | Present | "Deep learning has achieved ..." |
| Intro prior work | Present or past | "Smith et al. (2020) proposed ..." |
| Methods | Present | "We train the model for 100 epochs" |
| Results | Past | "The accuracy reached 92.3%" |
| Discussion | Present (claims) or speculative | "The result suggests that ..." |

### 2.7 No empty future work

- ❌ "In the future, we plan to extend ..."
- ✅ "Several open questions remain. (1) How to handle ... (2) Whether ..."

### 2.8 Number precision

- Report ≥ 3 significant digits: 92.3% not 92%
- Percentages: 0.923 not 92.3% (in tables)
- Ranges: 95% CI [0.83, 0.97]

### 2.9 No "novel"

- ❌ "We propose a novel method for ..."
- ✅ "We propose a method for ..."
- (Nature editors: "novel is what we decide, not what you write")

### 2.10 Author voice

- "We observe", "We find", "The result shows" (restrained)
- "We argue that ..." (strong claim, only with full evidence)
- "We suspect" (weak claim, avoid)
- Not "obviously", "clearly", "of course"

### 2.11 Citation style

- Numeric [1], [2] (mainstream) or author-year (Smith et al., 2020)
- Same spot ≤ 3 refs, otherwise use review [1-3]
- Self-cite ≤ 20%
- **Distribution in our corpus**: numeric 54% / author-year 39% / mixed 17%

### 2.12 Table vs Figure choice

| Data | Expression | Example |
|---|---|---|
| 1-2 metrics × many methods | **Table** | 4 baselines × 1 metric |
| 3+ metrics × many methods | **Figure (heatmap)** | ablation table too big, switch to heatmap |
| Time series / trend | **Line plot** | training loss vs epoch |
| Distribution | **Violin / box** | accuracy distribution |
| Key qualitative result | **Bar plot with ±std** | single-method comparison |
| Visual display | **Scatter / grid** | attention map, segmentation samples |

---

## 3. Abstract template (Style K)

**4-6 sentences, 80-150 words**:

```
[Problem 1-2 sentences]
[Existing method limitation 1 sentence]
[Your method 1 sentence]
[Key numbers 1-2 sentences]
[Significance 1 sentence, optional]
```

**Real example (ResNet simplified)**:
> "Deeper neural networks are more difficult to train. We present a residual learning framework to ease the training of networks that are substantially deeper than those used previously. We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions. ... On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers — 8× deeper than VGG nets but still having lower complexity. ... our ensemble entry has 3.57% error on the ImageNet test set, and won the 1st place at the ILSVRC 2015 classification task."

**Forbidden openings** (5 worst):
- "In recent years, ..."
- "X has attracted increasing attention, ..."
- "Many researchers have studied ..."
- "With the rapid development of ..."
- "It is well known that ..."

---

## 4. Introduction template (Style K 4-paragraph)

| Paragraph | Length | Content | Sentence pattern |
|---|---|---|---|
| 1 | 3-4 sentences | Problem direct | "X is important but challenging because Y." |
| 2 | 4-5 sentences | Prior + limitation | "Existing methods fall into two categories: A [...] and B [...]. However, A suffers from ...; B requires ..." |
| 3 | 4-5 sentences | Your approach | "In this work, we address ... by ..." |
| 4 | 3-5 sentences | Contributions + structure | "Our main contributions are: (1) ... (2) ... (3) ..." |

**Forbidden**:
- First paragraph铺 3 段历史背景
- Put Related Work inside Introduction
- Use "we believe" / "we feel"
- "In this paper, we will ..."

---

## 5. Methods template (Style K)

**3-5 pages, ≤ 2 levels of section headings**:

```
3. Method
3.1 Overall framework
3.2 Key technique 1
3.3 Key technique 2
3.4 Training details
```

**Required**:
- ≤ 5 lines per equation, numbered
- Each trick has a matching ablation
- Algorithm block (IEEE/statistics) or pseudocode block (CS)
- Complexity analysis

---

## 6. Experiments template (Style K)

**5 categories of tables/figures** (at least 4):

1. **Main results table** — vs SOTA, 3-5 baselines
2. **Ablation table** — remove X module, performance change
3. **Parameter sensitivity** — line plot
4. **Visualization** — attention / segmentation samples
5. **Efficiency comparison** — FLOPs / memory / latency

**Baseline selection**:
- Current SOTA (at least 1)
- Classic representative (ResNet, BERT) (at least 1)
- Same/recent year's top conferences (1-2)

**Report**:
- Numbers with ± std
- At least 3 runs
- Training time / GPU type

---

## 7. Conclusion template (Style K)

**1 paragraph, 3-5 sentences**:

```
[Restate what you did 1 sentence]
[Key numbers 1 sentence]
[Limitations 1-2 sentences]
[Open questions (optional) 1 sentence]
```

**Don't write**:
- "Future work" lists
- "We hope this work will ..."
- Long "contributions" lists

---

## 8. Style K opening sentence library (across 96 papers)

By frequency, with venue hints:

| Opening | Frequency (per paper) | Best venue |
|---|---|---|
| "In this work, we [propose/present/introduce] ..." | 0.7-1.1 | All, strongest in CS-Other |
| "We propose [a method/model/framework] for ..." | 0.3-0.7 | IEEE strongly preferred |
| "We present [a system/approach/result] ..." | 0.5-1.0 | CS-Vision + Nature |
| "Although [prior work] achieves ..., it [fails to / cannot / suffers from] ..." | 0.5-2.1 | Cross-disciplinary (highest) > CS-Vision (1.0) > IEEE (1.4) > Nature (0.15) |
| "X is a [core/fundamental/long-standing] problem in Y." | 0.3 | All, intro paragraph 1 |
| "Recent advances in [field] have led to ..." | 0.2 | All, intro background paragraph |
| "Motivated by [observation/challenge/limitation], we ..." | 0.2 | CS-Vision, intro paragraph 3 |
| "This paper presents a [study/analysis/survey] of ..." | 0.2 | Survey-type |
| "Building on [prior work], we ..." | 0.1 | Incremental contribution |
| "To address this gap, we ..." | 0.2 | Nature, intro closing |

**Avoid** (frequency 0/group):
- ❌ "In this paper, we will ..." (use present tense)
- ❌ "We strongly believe that ..." (use "we observe" / "we find")
- ❌ "It is obvious that ..." (change to "the result shows")
- ❌ "There is no doubt that ..." (change to "we observe")
- ❌ "It is worth noting that ..." (just state it)

---

## 9. Style K paragraph length guide

| Paragraph type | Word count | Lines | Example |
|---|---|---|---|
| Topic sentence | 10-20 words | 1 line | "Deep networks suffer from a degradation problem." |
| Standard paragraph | 60-100 words | 4-6 lines | ResNet paragraphs average 80 words |
| Long paragraph (rare) | 150-200 words | 8-12 lines | Methods chapter explanation |
| List paragraph (avoid) | 50-200 words | multiple lines | Convert to list, not paragraph |
| Conclusion paragraph | 40-60 words | 3-4 lines | Conclusion paragraph |

**Judgment standard**:
- Paragraph length > 200 words → must split
- Paragraph length < 30 words → not enough content, merge with previous

---

## 10. Style K visual specifications

**Figure 1 (the hero)**:
- Self-contained: caption ≥ 100 words (CS) / 200 words (Nature)
- Includes method overview + key results
- Sub-panels (a)/(b)/(c) use same color family or color-blind safe (Okabe-Ito)

**Color palette** (Wong 2011 / Okabe-Ito):
- Black `#000000`
- Orange `#E69F00`
- Sky blue `#56B4E9`
- Bluish green `#009E73`
- Yellow `#F0E442`
- Blue `#0072B2`
- Vermillion `#D55E00`
- Reddish purple `#CC79A7`

**Font size**:
- Two-column (CVPR/ICCV): 8-9 pt labels
- Single column (arXiv): 10-12 pt
- Poster / Talk: ≥ 24 pt

**Fonts**:
- Body: Times New Roman / Latin Modern
- Numbers: Times / Helvetica
- Code: Courier / Consolas

---

## 11. Style K cross-venue compatibility table

| Style K rule | NeurIPS | CVPR | Nature | Science | TPAMI | TIP | AER |
|---|---|---|---|---|---|---|---|
| 4-5 sentence Abstract | ✅ | ✅ | ❌→1-section-long (arXiv) or 5-section (final) | ❌→5-section | ✅ 1-section | ✅ 1-section | ✅ 1-section |
| Short paragraphs 4-6 lines | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ Can be longer |
| "We propose" 0.5-0.7 | ✅ | ✅ | ✅ | ✅ | ✅ 0.71 | ✅ | ✅ 0.33 |
| "Although" 0.5-2.1 | ✅ | ✅ | ⚠️ 0.15 | ⚠️ | ✅ 1.43 | ✅ | ✅ 2.11 |
| Figure 1 self-contained | ✅ | ✅ | ✅✅ | ✅✅ | ✅ | ✅ | ✅ |
| Related Work single section | ⚠️ Can merge | ⚠️ | ❌ not set | ❌ | ✅ required | ✅ | ✅ |
| Theorem numbering | ❌ | ❌ | ⚠️ | ⚠️ | ✅ required | ✅ | ❌ |
| Don't write future work | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |
| Code availability | ✅ | ✅ | ✅✅ required | ✅✅ | ⚠️ encouraged | ⚠️ | ❌ |
| Data availability | ✅ | ✅ | ✅✅ required | ✅✅ | ⚠️ | ⚠️ | ⚠️ |
| Limitations section | ✅✅ (ICML strong) | ✅ | ✅ separate | ✅ | ⚠️ | ⚠️ | ❌ |

✅ = recommended, ⚠️ = optional/flexible, ❌ = not applicable

**Using Style K**:
- Submitting to NeurIPS/CVPR: 90% applicable
- Submitting to Nature: replace 1-section-long or 5-section abstract, add Data/Code availability
- Submitting to IEEE TPAMI: add Theorem, Related Work separate, 50-100 references
- Submitting to AER: weight "Although", institutional background

---

## 12. Style K self-check list (last pass before submission)

When writing is complete and ready to submit, use this list for self-check:

### 12.1 Content layer
- [ ] Abstract ≤ 200 words (CS) / 1-section-long 200-300 words (Nature arXiv) / 5-section (Nature 期刊终稿)
- [ ] Introduction 4-paragraph, ≤ 2 pages
- [ ] Methods ≤ 5 pages, key tricks all have ablations
- [ ] Experiments includes 5 categories (main results / ablation / sensitivity / visualization / efficiency)
- [ ] Baseline ≥ 3 SOTA
- [ ] Numbers with ± std
- [ ] Limitations separate section (≥ 3 items)

### 12.2 Style layer
- [ ] Paragraph length 60-100 words (average)
- [ ] Sentence length P90 ≤ 40 words
- [ ] No "Furthermore" / "Moreover" / "Additionally"
- [ ] No "novel" / "breakthrough" / "first time"
- [ ] No "we believe" / "we feel"
- [ ] No "it is worth noting"
- [ ] Tense: Abstract/Meth present, Results past

### 12.3 Citation layer
- [ ] References 30-100 (per venue)
- [ ] Self-cite ≤ 20%
- [ ] Cited 1-2 papers from target venue (polite)

### 12.4 Visual layer
- [ ] Figure 1 self-contained, caption ≥ 100 words
- [ ] Color-blind safe palette (Okabe-Ito / Wong 2011)
- [ ] Vector graphics (PDF/EPS), not PNG
- [ ] Tables use booktabs (toprule/midrule/bottomrule)
- [ ] Figure caption below figure, Table caption above table

### 12.5 Metadata layer (CS / Nature)
- [ ] Code availability section (Nature required)
- [ ] Data availability section (Nature required)
- [ ] Author Contributions section (Nature required)
- [ ] Acknowledgments not missing
- [ ] Keywords 3-5 (CS/IEEE)

---

## 13. Style K vs 4 other style families

| Style K element | A: Engineer | B: Producer | C: Teacher/Coach (recommended) | D: Minimal |
|---|---|---|---|---|
| Opening | "We implement X" | "Cut to the chase" | "Today we'll convert Y to Z" | "X." |
| Paragraph length | 60-80 words | 50-80 words | 60-100 words | 30-50 words |
| Sentence length | Medium | Short | Medium | Extremely short |
| Tone | Objective statement | Film script | Teaching dialogue | Minimal |
| Use for | Engineering reports | Story-type papers | Teaching-type papers | High-density info |

**Style K = C (teacher/coach) + Kaiming派 minimalism**

---

## 14. Real corpus vs Style K

| Paper | Follows Style K | Deviates from Style K |
|---|---|---|
| ResNet | ✅ 4-paragraph intro, numbers first | No obvious deviation |
| MAE | ✅ "Our MAE is simple" | Abstract slightly long (250 words) |
| MoCo | ✅ Short paragraphs, numbers | 5-paragraph intro (one more than Style K) |
| AlphaFold 1 | ✅ Nature 5-section | "Here we" multiple (limited by 30-page stat window) |
| Swin | ✅ IEEE style, Theorem | Intro slightly long |
| Donoho CS | ✅ Theorem numbering | Old-school, paragraph length slightly long |
| Card & Krueger | ✅ Economics school, concise | Old-school formatting |

---

## 15. Style K applicable scope

**Style K applicable to**:
- Academic papers (CS / medical / economics / statistics)
- Technical reports (company-internal / industry whitepapers)
- arXiv preprints

**Style K NOT applicable to**:
- Blog posts (use Style A magazine)
- Textbooks (use Style D minimal)
- Talk slides (use Style B producer)
- Policy reports (use Style C teacher)

---

## 16. Statistical limitations (important!)

**Be honest with yourself when using this guide**:

1. **Sample size**: 6 groups with 9-20 papers each; some conclusions (especially cross-disciplinary n=9) have wide error bars, do not represent the entire field absolutely.
2. **Supplementary exclusion**: using first 30 pages split, not perfect (a few papers' Methods跨过 30-page boundary, but CS-Vision/超经典 13-15 pages main text, will not have problems).
3. **Refs numbers**:
   - 39% of papers use author-year citations (DINOv2, Adam, BN, BERT, VGG, GCN, AER, etc.)
   - Numbers not fully captured, median used only numeric篇, **absolute value may be underestimated 1.5-2x**
   - Real refs range: CS-Vision 60-100, IEEE TPAMI 50-100, Nature 30-50
4. **Paragraph mean**: includes formula/table-line paragraphs, word count偏高; pure-text paragraphs actually shorter
5. **"Here we show" count**: actual occurrence rate is higher than script stat, because many Nature papers' "Here we" is in the abstract段
6. **Industry LLM reports** (GPT-4/Gemini/Grok/Qwen/Llama/Mistral): internal structure与论文不同, will pull the statistics
7. **Citation mode distribution** (per group):
   - CS-Vision: numeric 70% / mixed 10% / unknown 20%
   - CS-Other: numeric 30% / mixed 25% / unknown 45% (含 5 篇 LLM 报告)
   - IEEE: numeric 64% / unknown 36%
   - Nature: numeric 62% / unknown 31%
8. **markers numbers**: "Although" / "We propose" etc. are按 frequency, repeated count (same paragraph appears 2 times counts as 2)

---

## 17. Style source acknowledgment

Style K is distilled from the following 96 corpus papers:
- Kaiming He papers (ResNet, MAE, MoCo, Focal, PReLU)
- Classic papers (LeNet, AlexNet, VGG, GoogLeNet, Dropout, BN, Adam, GAN, VAE)
- Diffusion papers (DDPM, CLIP, DALL-E)
- LLM papers (GPT-4, Gemini, Llama 3, Mistral, Qwen, Gemma, CogVLM, InternVL, SAM, SAM2, EVA, DINOv2, InternImage, ConvNeXt)
- Nature/Sci papers (AlphaFold 1+3, AlphaGo, AlphaZero, U-Net, ESM3, AlphaMissense, RoseTTAFold, BiomedGPT, MedSAM, Med-PaLM, TxGNN)
- IEEE papers (Swin, Restormer, MWFormer, Compressed Sensing, Deep Learning, Open Vocab Survey, Diffusion Survey)
- Cross-disciplinary papers (Card & Krueger, Athey & Imbens, Rudin, ChemFM, OOD Survey, Prediction-Powered Inference)

**Real corpus-driven, not prompt-engineered.**

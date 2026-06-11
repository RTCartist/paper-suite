# Venue Rules: CS Top-tier Vision (NeurIPS / CVPR / ICCV)

**Based on 20 CS vision corpus papers' statistics + real reading distillation**
**Statistics source**: word-stats/by_group.json (96 papers跨 6 组 actual measurement)

## 0. Quantitative baseline (CS-Vision)

| Metric | Mean | P90 | Notes |
|---|---|---|---|
| Page count | 19.9 | 42 | Main text + refs + supplementary separated |
| Abstract sentence mean | 19.7 words | 26.2 words | Short, direct into method |
| Full-text sentence P90 | 37.9 words | — | No more than 40 words |
| Paragraph mean length | 540.4 words | 820.8 words (max avg) | Long paragraphs慎用, 4-6 lines best |
| Table count | 11.8 | — | Many ablation tables |
| Figure count | 10.2 | — | High density (1 figure/page) |
| Opening word top | "We present" 0.65, "Although" 0.65, "In this work" 0.55 | | |

## 1. Abstract strategy

**3-paragraph abstract** (4-6 sentences, 80-150 words):
1. Phenomenon/problem 1-2 sentences
2. Limitation of existing methods 1 sentence
3. Your method 1 sentence + key numbers 1-2 sentences
4. (Optional) impact 1 sentence

**Real example**: ResNet abstract's first sentence is direct "Deeper neural networks are more difficult to train."

**Forbidden openings**:
- "In recent years, ..." (废话起手)
- "Deep learning has shown great success in ..." (background铺垫)
- "X has attracted increasing attention" (empty)

## 2. Introduction structure (Kaiming style = 4 paragraphs)

| Paragraph | Content | Typical sentence pattern |
|---|---|---|
| 1 | Problem direct | "Deeper networks are harder to train." |
| 2 | Prior approaches and limitations | "Existing methods have largely focused on ..." |
| 3 | Our observation | "In this work, we ..." / "We observe that ..." |
| 4 | Contributions + figure | "Our main contribution is ..." (numbered list) |

**Taboos**:
- Put Related Work inside Introduction (separate section, but ICML/NeurIPS now merge)
- First paragraph铺 3 段历史背景
- Use "we believe" (use "we observe" / "the result suggests")

## 3. Method / Model sections

- **No 1.1.1.1 nesting** (≤ 2 levels)
- Each trick has a matching ablation verification
- Equation ≤ 5 lines
- Use `\\begin{equation}` standalone, important equations numbered

## 4. Experiments section (CS top-tier命门)

- **Must include 5 categories of tables/figures**:
  1. **Main results table** (vs SOTA, multiple datasets)
  2. **Ablation table** (ablation: remove module X, performance change)
  3. **Parameter sensitivity** (line plot)
  4. **Visualization** (attention map / segmentation results)
  5. **Efficiency comparison** (FLOPs / latency / GPU memory)
- Baseline choose current SOTA + classic representative (don't only compare to last year)
- Report standard deviation (at least 3 runs)

## 5. Opening sentence library (from 20 corpus papers)

By frequency:
- "We present..." (0.65/paper)
- "Although..." (0.65/paper)
- "In this work, we..." (0.55/paper)
- "In this paper, we..." (0.50/paper)
- "We introduce..." (0.35/paper)
- "This paper..." (0.35/paper)

## 6. Visual specifications

- Figure use vector graphics (PDF/EPS), not PNG
- Color scheme Okabe-Ito or Wong 2011 color-blind safe
- Two-column (CVPR/ICCV strict 6.875 inch wide)
- Figure 1 must include method overview, let viewers understand 80% without正文

## 7. Real corpus (5 papers)

| Paper | Opening | Contribution statement | Key trick |
|---|---|---|---|
| ResNet (He 2016) | "Deeper networks..." | "We address the degradation problem..." | residual block |
| MAE (He 2022) | "This paper shows..." | "Our MAE is simple..." | masked autoencoding |
| MoCo (He 2019) | "We present Momentum Contrast..." | dictionary as queue | momentum update |
| Focal Loss (Lin 2017) | "One-stage detectors..." | "We propose focal loss..." | down-weight easy examples |
| PReLU (He 2015) | "Rectified ReLU..." | "We propose PReLU..." | learnable slope |

## 8. Reviewer signal (difference between high/low scoring papers)

✅ High score features:
- Figure 1 self-contained (one glance understands entire method)
- 3-5 SOTA baselines all defeated
- Each module in ablation has +X.X% number
- Limitations separate section admits boundaries

❌ Low score features:
- Numbers look "too good to be true"
- SOTA baseline count < 2
- No reproducibility info (random seed / training time)
- Lots of "we believe" / "we feel"

---

*Generated: based on by_group.json + 20 real readings*

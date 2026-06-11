# Venue Rules: Classic (1998-2014 Classic Papers)

**Based on 10 classic papers: LeNet/AlexNet/VGG/GoogLeNet/Dropout/BN/Adam/GAN/VAE + 1 ImageNet dataset paper**

## 0. Quantitative baseline (Classic)

| Metric | Mean |
|---|---|
| Page count | 16.8 |
| Abstract sentence mean | 20.4 words |
| Full-text sentence P90 | 38.1 words |
| Paragraph length | 423.7 words |
| References (numeric) | 816 |
| Table count | 4.4 |
| Figure count | 5.7 |
| Opening word top | "Although" 0.70, "We propose" 0.60, "In this paper" 0.60 |

## 1. Old-school writing style features

These 10-20 year old papers have a clear "old-school pattern":

- **Paragraphs shorter** (4-8 lines, modern papers 6-10 lines)
- **More use of "Although"** (0.70/paper) ← old-school transition pattern
- **More use of "We propose"** (0.60/paper) ← no "we present" / "we introduce"
- **Fewer data tables** (4.4/paper), because fewer benchmarks back then
- **Few but big figures** (5.7/paper), single figure often占 1/4 page
- **More theory formulas**, even for experimental papers

## 2. Corpus速览

| Paper | Year | Key opening | Historical significance |
|---|---|---|---|
| LeNet-5 (LeCun) | 1998 | "Multilayer neural networks... back-propagation..." | CNN origin |
| AlexNet (Krizhevsky) | 2012 | "We trained a large, deep CNN..." | Deep learning explosion |
| VGG (Simonyan) | 2015 | "In this work we address..." | 3x3 convolution paradigm |
| GoogLeNet (Szegedy) | 2015 | "We propose a deep convolutional neural network..." | Inception |
| Dropout (Srivastava) | 2014 | "Dropout is a technique..." | Regularization |
| BatchNorm (Ioffe) | 2015 | "Training Deep Neural Networks is complicated..." | Training paradigm |
| Adam (Kingma) | 2015 | "We introduce Adam, an algorithm..." | Optimizer |
| GAN (Goodfellow) | 2014 | "We propose a new framework..." | Generative paradigm |
| VAE (Kingma) | 2014 | "How can we perform efficient inference..." | Probabilistic generation |
| ImageNet (Deng) | 2009 | "This paper presents a new dataset..." | Dataset |

## 3. Old-school writing worth borrowing (essence)

1. **"We propose ..." still golden** — modern papers can also use this opening
2. **"Although ... cannot" transition pattern** — classic派 uses 3x more than modern派
3. **Short paragraphs** (4-8 lines) — suitable for phone/tablet reading
4. **Theory + experiment combination** — early papers high theory ratio, modern completely experiment-driven
5. **Few but big figures** — each figure says one thing thoroughly, no拼图

## 4. Old-school not to learn

- ❌ Don't write Related Work as separate section (now顶会 requires it)
- ❌ Don't skip ablation table (now审稿人 requires each module to have ablation)
- ❌ Numbers without error (now requires ± std)
- ❌ Few references (now requires 30-60 条)

---

*Generated*

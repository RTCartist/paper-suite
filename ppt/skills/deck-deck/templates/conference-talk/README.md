# Conference Talk Deck Template (12 slides, 18 min)

> 用途: 顶会 oral (NeurIPS / ICML / CVPR / ICLR), 18 min 中等长度
> 风格: 正式、清晰、1 figure / 1.5 slides 平均密度
> 独立设计 12 张结构

## 12 张结构

| # | 类型 | 标题模板 | 内容大纲 |
|---|---|---|---|
| 1 | cover | (paper title) | title / authors / affiliation / date / venue="NeurIPS 2026 Oral" |
| 2 | one_idea | "Why this matters" | domain 1-2 sentences, why it's important |
| 3 | section_header | "Method" | section divider (was one_idea in v0.1) |
| 4 | pipeline | "Our 4-step pipeline" | 3-5 named steps with one-line descriptions (v0.2 addition) |
| 5 | one_idea | "Architecture / Pipeline" | (optional) figure showing model structure |
| 6 | data_hero | "Main result on [benchmark]" | 3-4 KPI cards: accuracy, params, FLOPs, vs SOTA gap (v0.2 addition) |
| 7 | before_after | "Prior work vs ours" | 2-column: baseline bullets + our bullets (v0.2 addition) |
| 8 | one_idea | "Ablation" | 2-3 ablation rows |
| 9 | figure_only | "Qualitative result" | one full-width figure with caption (v0.2 addition) |
| 10 | one_idea | "Limitations" | 1-2 honest limitations (Nature-style) |
| 11 | quote | "If you remember one thing: ..." | single-sentence takeaway (v0.2 addition) |
| 12 | closing | "Thanks! Code at github.com/..." | thanks, code link, contact |

## 时间分配 (18 min)

| Slide | Min |
|---|---|
| 1 | 0.5 |
| 2 | 1.0 |
| 3 | 1.0 |
| 4 | 1.5 |
| 5 | 2.0 |
| 6 | 2.0 |
| 7 | 2.0 |
| 8 | 1.5 |
| 9 | 1.5 |
| 10 | 1.0 |
| 11 | 1.0 |
| 12 | 0.5 (Q&A starts here, typically 5 min) |

## 风格

- 1 figure / 1.5 slides 平均 (12 张约 8 张有 figure)
- 短 bullet (≤ 5 个 / slide)
- 用"present tense" (描述方法)
- 数字要具体: "3.57%" not "significant"
- "Limitations" 单独 1 张 (Nature 风格, 不藏)

## 真实例子

参考 AlphaGo 2016 Nature 论文 (公开 talk slides):
- 12 张, 8 张有 figure
- 1 main result slide (vs prior best)
- 1 ablation slide
- 1 limitations slide
- Q&A 5 min

## 不用做的

- ❌ 详细 related work (≥2 张, 浪费, 摘要里都有)
- ❌ "Future work" slide (跟 "Limitations" 重复)
- ❌ 大段公式 (听众跟不上)
- ❌ 鲜艳色 (学术正式)

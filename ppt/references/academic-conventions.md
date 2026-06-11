# Academic PPT General Rules

> Rules derived from a 96-real-paper corpus, public agency (NSF/NIH/DARPA) talk guidelines, and Nature/Science oral presentation conventions.

## 4 大场景的页数 / 时长

| 场景 | Slides | Duration (min) | Pace (min/slide) | 典型 venue |
|---|---|---|---|---|
| **lab-meeting** | 8 | 10-15 | 1.5 | 组会 / 实验室周会 |
| **conference-talk** | 12 | 15-20 | 1.5 | NeurIPS oral (15-20 min) / ICML (15-20 min) |
| **thesis-defense** | 25 | 45-60 | 2.0 | PhD / Master's 答辩 |
| **funding-pitch** | 10 | 10-15 | 1.2 | NSFC 青年基金答辩 / NIH R01 / DARPA |

**经验法则**:
- 短汇报（10-15 min）: 8-10 slides
- 会议 oral（15-20 min）: 10-15 slides
- 答辩（45-60 min）: 20-30 slides
- 基金（10-15 min）: 8-12 slides

## 1 张 slide 应该有

- **1 个核心 idea** (不是 3-5 个)
- 1 个标题（10-15 词）
- 3-5 个 bullet（每 bullet ≤ 15 词）
- 1-2 个 figure / table
- 字号 ≥ 24 pt (从座位最远能看)

## Slide 标题的写法

❌ "Section 3.2: Methodology Details"
❌ "Discussion"
✅ "Why depth matters: ImageNet degradation problem"
✅ "We propose: Residual learning framework"

经验：标题 = **一句话的 takeaway**，不是 section 编号。

## Bullet 的写法

❌ 长句: "We have shown that the proposed method achieves state-of-the-art performance on multiple benchmark datasets"
✅ 短词组: "SOTA on 5 benchmarks"

经验：bullet = **词组，不是句子**。把完整句子留给 speaker 讲。

## Figure 在 slide 上的规则

- 1 张 slide 1 个主 figure (Figure 1 类)
- 字号 ≥ 14 pt (在 figure 内)
- 不超过 6 个 sub-panel
- legend 一定要 (如果没有 caption 自含)

## Color 用法

学术 PPT 颜色**保守**:
- 主: 深蓝 `#1F4E79` 或 蓝 `#0072B2` (Okabe-Ito)
- 强调: 红 `#D55E00` (Okabe-Ito)
- 灰: 浅灰 `#999999`

❌ **不用**:
- 鲜艳原色
- 渐变
- 阴影
- emoji
- 动效 (除非会议 talk 必须)

## 字号经验

| 元素 | 最小字号 |
|---|---|
| Slide 标题 | 28 pt |
| Bullet 文字 | 24 pt |
| Figure caption | 14 pt |
| Footer / 引用 | 12 pt |
| 表格 | 18 pt (能看清) |

经验: **永远不要小于 18 pt** (人坐最后 1-2 排看不清)。

## Slide 数量与节奏

- **≤ 5 张 / 10 min**: 太空, 显得没东西
- **≥ 20 张 / 10 min**: 太密, 没时间讲清楚
- **理想**: 1 张 slide = 1-1.5 min (会议 / 答辩)
- **慢场景 (funding pitch)**: 1 张 = 1.2 min (留 Q&A)
- **长场景 (defense)**: 1 张 = 2 min (允许提问打断)

## 96 篇范本里观察到的 PPT 范式

| Venue | Slide 范式 | 字号 |
|---|---|---|
| Kaiming 派会议 talk (ResNet, MAE) | 1 图/slide, 大图占 80% slide 面积, 短 bullet | 28 pt title / 24 pt body |
| AlphaFold series conference | 多 panel 复杂 figure, 长 bullet, 4-5 张结果 | 24 pt title / 18 pt body |
| NeurIPS oral 标准 | 12-15 slides, 节奏明快, 1 figure / 2 slides 平均 | 28 pt / 24 pt |
| IEEE conference | 偏技术, 多公式截图, 长 table 展示 | 24 pt / 20 pt |
| 基金答辩 (NSFC/NIH) | 重"创新点" (3-5 张), "团队" (1-2 张), "预期成果" (1-2 张) | 28 pt / 24 pt |

## 学术 deck 通用结构 (8 段)

1. **Cover** (1 张)
2. **Background / Motivation** (1-2 张)
3. **Problem / Gap** (1 张)
4. **Prior work** (1-2 张)
5. **Method / Approach** (1-3 张)
6. **Results** (2-4 张)
7. **Discussion / Limitations** (1-2 张)
8. **Conclusion + Q&A** (1 张)

## 演讲节奏

- **第 1 张**: 30 sec (自我介绍)
- **背景**: 1.5 min (1-2 张)
- **方法**: 4-5 min (3-5 张) — **核心**，多花时间
- **结果**: 4-5 min (3-4 张) — **数字要讲清楚**
- **讨论 + 结论**: 1.5 min (1-2 张)
- **Q&A**: 1-2 min

## 演讲时不要

- ❌ 念 PPT (念 bullet) — 听众会走神
- ❌ 60 秒内说不到核心 idea — 听众会走神
- ❌ 用太多 jargon — 听众跟不上
- ❌ "Uh" / "Like" / "You know" 太多次
- ❌ 站在投影前挡住屏幕
- ❌ 念公式 (除非是真做理论的)
- ❌ 念整个 table (只讲关键数字)

## 演讲时要

- ✅ 看听众 (不是看屏幕)
- ✅ 1 张 slide 1 idea, 重点讲
- ✅ 数字具体: "3.7% improvement" 不是 "improved significantly"
- ✅ "Here is what we'll cover" 提纲
- ✅ "If you remember one thing" 重点
- ✅ Q&A 主动说 "I don't know" / "good question" / "let me think"

## 来源

- Nature/Science public author presentation guidelines (公开网页)
- NSF/NIH public funding talk examples (公开视频)
- 96-paper corpus: actual practice of paper authors at conferences
- Public conference talks (e.g. Kaiming He, Andrew Ng on YouTube)

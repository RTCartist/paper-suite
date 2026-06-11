# Lab Meeting Deck Template (8 slides, 12 min)

> 用途: 实验室周会 / 小组会, 12 min 短汇报
> 风格: 快速、聚焦、Q&A 多
> 独立设计 8 张结构

## 8 张结构

| # | 类型 | 标题模板 | 内容大纲 |
|---|---|---|---|
| 1 | cover | (paper title + 你 + 日期) | title / authors / affiliation / date / venue="Lab meeting" |
| 2 | one-idea | "Why this matters" | background 1-2 sentences, hook 1 sentence |
| 3 | one-idea | "What's the problem" | specific gap, 1-2 prior work attempts |
| 4 | one-idea | "Our approach" | 1 sentence method, key trick 1 sentence |
| 5 | one-idea | "Main result" | 1-2 specific numbers, comparison to baseline |
| 6 | one-idea | "Next step" | what you'll do in the next 2 weeks |
| 7 | section-header | "Open questions" | divider slide for Q&A |
| 8 | one-idea | "Discussion" | 2-3 specific questions for the lab |

## 时间分配 (12 min)

| Slide | Min | Speaker action |
|---|---|---|
| 1 | 0.5 | Introduce yourself + paper |
| 2 | 1.5 | Why it matters |
| 3 | 1.5 | What's the problem |
| 4 | 2.0 | Method, Q&A 可能 |
| 5 | 2.5 | Main result, Q&A 可能 |
| 6 | 1.5 | Next step |
| 7 | 0.5 | Pause for Q&A |
| 8 | 2.0 | Discussion with lab |

## 用法

```bash
# 输入: paper + notes
# 输出: 8 张 HTML slides
mkdir -p lab_meeting/slides
# 然后用 deck-page 模板生成 cover.html, one-idea.html (×6), section-header.html, one-idea.html
```

## 真实例子

参考 ResNet 作者 2015 年组会汇报（公开 slides）:
- 8 张, 每张 1 figure
- bullet ≤ 5 个
- 时间卡在 12 min
- Q&A 5 min

## 不用做的

- ❌ 加 "Thank you" slide (lab meeting 没用)
- ❌ 加 详细 background (>1 张, 浪费)
- ❌ 加 "Future work" slide (跟 Next step 重复)
- ❌ 加 References slide (lab meeting 听众都在组里, 都知道引用)

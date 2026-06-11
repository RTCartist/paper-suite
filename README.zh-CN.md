# Paper Suite

[English](README.md) | 中文

面向 Codex 和 Claude Code 的学术写作、论文图和学术汇报技能套件。它基于 96 篇真实论文语料（CVPR / NeurIPS / Nature / IEEE / classic papers）自底向上整理，并把高频工作流做成可复用脚本和 contract-first 流程，让 agent 不只是给建议，而是能稳定地产出可检查、可编辑的文件。

## 这是什么

Paper Suite 是一个包含 **17 个子技能** 的 monorepo，覆盖论文工作流的三条主线：写作、画图、PPT。规则和模板已经打包在各 skill 的 `references/` 中，不需要用户额外准备语料库。用户也可以提供目标期刊/会议的 example papers 或 PDF，Paper Suite 会提取写作风格、配色、版式和图表习惯，再用于校准下一段文字、下一张图或下一份 deck。

**三大入口，各自覆盖多个学术场景：**

| Skill | 子技能 | 能做什么 |
|---|---|---|
| **writing** | style-k, prose-polish, venue-fit, venue-adapt, abstract-craft, reviewer-eyes, deai-taste, rebuttal-helper | 润色论文段落、去 AI 味、适配 venue 风格、从 example PDF 学习风格、写 abstract、投稿前自查、写 rebuttal |
| **figure** | plot-mpl, diagram-tikz, diagram-drawio, venue-switch, figure-anti-defect | 生成 contract-first 的 matplotlib / TikZ / draw.io 学术图，切换 Nature/IEEE/CVPR 等风格，检查图像缺陷 |
| **ppt** | deck-outline, deck-page, speaker-notes, deck-deck | 生成可编辑 PPTX：组会、conference talk、答辩、funding pitch、单页 slide 和讲稿 |

## 调用关键词

公开安装后建议使用带 `paper-` 前缀的名字，避免和别人已有的通用 skill 撞名：

| 公开关键词 | 用途 |
|---|---|
| `$paper-suite` | 总路由：自动分发到 writing / figure / PPT |
| `$paper-writing` | 论文润色、去 AI 味、venue-fit、从 example PDF 学习风格、abstract、review、rebuttal |
| `$paper-figure` | contract-first 画图、Nature/NMI/IEEE/CVPR 图风格、TikZ/draw.io、figure defect check |
| `$paper-ppt` | 可编辑学术 PPTX、slide outline、单页 slide、speaker notes |

## 和常见同类技能有什么不同

| 常见问题 | Paper Suite 的处理方式 |
|---|---|
| 润色后像 marketing blog | 12 条通用写作规则 + 140 词 AI-tell blacklist，来自 96 篇真实论文统计 |
| claim 很像 SOTA，但没有数字支撑 | Rule 2: numbers, not adjectives. Rule 9: no "novel". Rule 12: no empty future work. |
| 图像像 Jupyter 默认输出 | 5 个 matplotlib 模板 + venue-specific 字号/线宽/栏宽配置，并经过真实图表测试 |
| 画图时偏离用户真实意图 | contract-first：先确认数据语义、列映射、panel、统计方式、venue 约束，再写代码 |
| PPT 全是 bullet point | 可编辑 PPTX 模板，包含学术版式、timing notes、speaker notes 和 PowerPoint 兼容性检查 |
| rebuttal 写了没有实际做过的承诺 | 5 类 comment + 5 类 action，每条 response 都要求映射到稿件 section/line |
| 风格迁移时改丢原始 claim | `venue-fit` 读取 6 个 venue rule docs；`venue-adapt` 可从用户 example/PDF 学习动态风格，但不新增未经提供的科学内容 |

## 数据基础

- **96 篇真实论文**，分为 6 组：CS-vision 20、CS-other 20、classic 10、Nature 13、IEEE 14、cross-disciplinary 9
- **已蒸馏规则** 打包在各 skill 的 `references/` 中
- **可选外部语料支持**：用户可以提供目标 venue 的 papers/PDFs 做动态校准
- **2,609 张全文页面图片**，用于视觉参考
- **6 组统计数据**：页数、句子数、参考文献数、marker 频率等
- 原始数据总量约 **1.5 GB**

## 仓库结构

```text
paper-suite/
├── README.md                        ← 英文 README
├── README.zh-CN.md                  ← 中文 README
├── LICENSE                          ← MIT
├── CHANGELOG.md
├── SKILL.md                         ← monorepo router
├── paper-suite.SKILL.md             ← legacy router copy
├── install.py                       ← 一键安装到 Claude Code / Codex
│
├── writing/                         ← 8 个写作子技能
│   ├── SKILL.md
│   ├── skills/{style-k, prose-polish, venue-fit, venue-adapt, abstract-craft, reviewer-eyes, deai-taste, rebuttal-helper}/
│   ├── docs/
│   ├── examples/
│   └── tests/
│
├── figure/                          ← 5 个图表子技能
│   ├── SKILL.md
│   ├── skills/{plot-mpl, diagram-tikz, diagram-drawio, venue-switch, figure-anti-defect}/
│   ├── docs/
│   ├── examples/
│   └── tests/
│
└── ppt/                             ← 4 个 PPT 子技能
    ├── SKILL.md
    ├── skills/{deck-outline, deck-page, speaker-notes, deck-deck}/
    ├── references/academic-conventions.md
    ├── docs/
    ├── examples/
    └── tests/
```

## 安装

### 一条命令安装（推荐）

```bash
cd paper-suite
python install.py                      # 自动检测 Claude Code / Codex，安装 paper-suite + 三个领域 skill
python install.py --target both        # 同时安装到 Claude Code 和 Codex
python install.py --only paper-writing # 只安装某一个领域 skill
python install.py --dry-run            # 只预览，不写入
```

### 手动安装

```bash
# Claude Code
mkdir -p ~/.claude/skills
cp -R writing/ ~/.claude/skills/paper-writing
cp -R figure/  ~/.claude/skills/paper-figure
cp -R ppt/     ~/.claude/skills/paper-ppt

# Codex
mkdir -p ~/.codex/skills
cp -R writing/ ~/.codex/skills/paper-writing
# ...
```

手动安装时，记得把复制后的 `SKILL.md` frontmatter 中的 `name:` 改成目标目录名（`paper-writing`、`paper-figure` 或 `paper-ppt`）。`install.py` 会自动完成这一步。

每个 skill 都可以单独使用：你可以只安装 `$paper-suite` 作为总路由，也可以只安装 `$paper-writing` 做写作。安装器会自动跳过 `__pycache__/`、`out/`、`out_v2/`、`test_outputs/` 等生成产物。

## 验证

```bash
# 一条命令跑完整自测
cd paper-suite && python tests/test_monorepo.py

# 或者按领域测试
cd writing  && python tests/test_abstract_craft.py
cd figure   && python tests/test_anti_defect.py
cd ppt      && python tests/test_deck_outline.py
```

## 典型工作流

| 场景 | 使用的子技能 |
|---|---|
| 润色论文段落 | `prose-polish` |
| 检查“是否像论文” | `style-k` |
| 让 intro 更像 Nature 风格 | `venue-fit` |
| 从目标期刊 example PDFs 学习写作和视觉风格 | `venue-adapt` |
| 根据论文内容写 abstract | `abstract-craft` |
| 回复 R1/R2/R3 reviewer comments | `rebuttal-helper` |
| 画 line/bar/scatter 图 | `plot-mpl` |
| 把图改成 IEEE 风格 | `venue-switch` |
| 检查图有没有问题 | `figure-anti-defect` |
| 做 12 分钟 conference deck | `deck-deck` (conference-talk) |
| 做 thesis defense | `deck-deck` (thesis-defense) |
| 给 slide 5 写讲稿 | `speaker-notes` |

## 限制

- **样本量**：96 篇论文，6 个分组；cross-disciplinary 只有 9 篇，是最小分组
- **PDF 解析**：约 39% 论文使用 author-year citation，参考文献计数可能低估 1.5-2 倍
- **工业 LLM report**：GPT-4、Gemini、Llama 3 等 technical report 的结构和普通论文不同，统计规则未必适用
- **风格规则是启发式**：不是投稿要求本身；最终投稿前仍要阅读 venue 官方 author guidelines

## License

**MIT**。三个领域 skill、monorepo wrapper 和安装脚本均为 MIT 许可。

每个 skill 的 `docs/` 中包含设计说明。

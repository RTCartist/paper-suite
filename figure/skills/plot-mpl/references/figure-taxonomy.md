# Figure Taxonomy

> Based on 96 corpus papers' observation + general data visualization principles.

## Decision Tree

```
What to display?
│
├── 1-2 metrics × many methods comparison ──→ Table (not figure)
├── 3+ metrics × many methods comparison ──→ Heatmap
│
├── Time series / trend ──────────────────→ Line plot
├── Single metric × many category ─────────→ Bar / Horizontal bar
├── Two continuous variables relationship ──→ Scatter / Bubble
│
├── Categorical distribution ──────────────→ Violin / Box
├── Key qualitative result ────────────────→ Bar with error
│
├── Training process (loss/acc) ───────────→ Line plot (x=epoch, y=metric)
├── Attention / segmentation samples ─────→ Image grid (8-16 panels)
├── Model structure ─────────────────────→ TikZ architecture diagram
├── Data flow / pipeline ─────────────────→ TikZ pipeline diagram
│
└── Overall framework (Fig 1) ─────────────→ Multi-panel self-contained
```

## 5 Major Categories in Detail

### 1. Data plots (plot-mpl)

| Type | Use | Template |
|---|---|---|
| Line | Time series / trend | `templates/line.py` |
| Bar | Single metric × many category | `templates/bar.py` |
| Horizontal Bar | Method names long (>10 chars) | `templates/bar_h.py` (use bar.py to adjust orient) |
| Scatter | Two continuous variables | `templates/scatter.py` |
| Bubble | scatter + 3rd dim (size) | `templates/scatter.py` (adjust size) |
| Heatmap | Many metrics × methods | `templates/heatmap.py` |
| Violin | Distribution (3+ categories) | `templates/violin.py` |
| Box | Distribution (2-3 categories) | `templates/violin.py` (change kind) |
| Image grid | Attention/segmentation samples | `templates/image_grid.py` |
| Pareto | Two dim tradeoff (top-right is best) | `templates/scatter.py` (add diagonal) |

### 2. Structural diagrams (diagram-tikz)

| Type | Use | Template |
|---|---|---|
| Architecture | Model structure (e.g. ResNet block) | `references/templates.tex#arch` |
| Pipeline | Data flow (e.g. training pipeline) | `references/templates.tex#pipeline` |
| Geometry | Geometric示意 (e.g. augmentation) | `references/templates.tex#geometry` |

### 3. Decoration diagrams (diagram-drawio)

| Type | Use |
|---|---|
| Graphical abstract | Paper's 1-figure overall示意图 |
| Roadmap | Project roadmap |
| Tech stack | Tech stack diagram |
| Org chart | Team/collaboration diagram |

### 4. Multi-panel (sub-figure)

| Mode | Use |
|---|---|
| (a) (b) (c) horizontal | Fig 1 common |
| 2x2 grid | 4 related sub-figures |
| 1 big + 3 small (right) | 1 main + 3 auxiliary |
| 1 big + 1 sidebar | Main + text annotation |

## 5 Common Mistakes

1. **Line chart where you should use bar**: when categories ≥ 5, bar is clearer than line
2. **3D pie chart**: never use, hard to read
3. **Rainbow colormap**: not color-blind safe
4. **Legend outside plot area**: wastes space, should be inside plot's empty area
5. **Y axis doesn't start at 0**: mandatory for bar chart, not for line/scatter

## When to Use Table Instead of Figure

- 1-2 numbers (accuracy, F1)
- Method count ≤ 5
- Main purpose is to give reviewer specific numbers
- Tables are more precise than figures

**Heuristic**: Can be expressed in table? Use table. Reviewers love tables.

## 96 Corpus Observation

| Venue | Main result | Ablation | Sensitivity | Visualization | Efficiency |
|---|---|---|---|---|---|
| CS top-tier (20 papers) | 1 table required | 1-3 tables | line plot | image grid | optional |
| Nature (13 papers) | Number in figure, few tables | 1-2 tables | figure | required | few |
| IEEE (14 papers) | 1 table required | 1-2 tables | line plot | optional | required 1 |

**Baseline**: Whatever venue you're submitting to, look at 5 most recent papers from that venue, count how many main results tables + ablation tables + figures they have.

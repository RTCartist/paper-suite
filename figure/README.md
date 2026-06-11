# paper-suite / figure

Academic paper figure suite. Five sub-skills covering matplotlib data plots, TikZ diagrams, drawio free-form diagrams, venue-style switching, and automatic defect checking. **v0.2 is Nature-compatible** — every matplotlib output follows the same hard rules as `Yuan1z0825/nature-skills/nature-figure` (editable SVG, three-font Arial/DejaVu/Liberation stack, NMI pastel multi-panel palette, no top/right spines).

## Sub-skills

| Sub-skill | Purpose | Trigger words |
|---|---|---|
| `plot-mpl` | Generate matplotlib data plots (line / bar / scatter / heatmap / violin / multi-panel / image-grid). CLI: `plot_mpl.py line --venue nature --out fig.svg` | "plot a line", "matplotlib figure", "Nature multi-panel", "data plot" |
| `diagram-tikz` | Generate TikZ LaTeX code for architecture / pipeline / geometry diagrams | "TikZ 架构图", "TikZ 流程图", "tikz diagram" |
| `diagram-drawio` | Generate drawio XML for graphical abstracts / roadmaps | "graphical abstract", "roadmap", "draw.io 路线图" |
| `venue-switch` | Restyle an existing figure for a target venue (NeurIPS / CVPR / Nature / IEEE / NMI / cs_top). CLI: `venue_switch.py nature out.pdf` | "改成 NeurIPS 风格", "fit to Nature", "fit to NMI", "fit to IEEE" |
| `figure-anti-defect` | Run the 15-item defect catalog on a PNG / SVG / .py source. Auto-patch with `fix_figure.py`. | "check figure", "图有什么问题", "verify figure", "fix this figure" |

## Why these 5

Academic figures have 5 distinct jobs: **plot data**, **draw architecture**, **draw free-form**, **fit the venue**, **catch your own mistakes**. Each sub-skill handles one and they share a common style layer (color palette, font sizes, column widths).

## v0.2 Highlights (Nature-compatible)

- **6 supported venues**: neurips, cvpr, ieee_tpami, nature, **nature_nmi** (NMI pastel multi-panel), cs_top
- **9 figure templates**: line, bar, scatter, heatmap, violin, **multi_panel** (4-panel GridSpec), **image_grid** (8-16 panels)
- **Unified `figure_venue.py` entry point** with all 6 venue style sheets + 3 palettes (Okabe-Ito / NMI pastel / semantic)
- **Real CLI**: `plot_mpl.py` and `venue_switch.py` — no Python knowledge required
- **Real lint**: `lint_figure.py` actually runs 13 of the 15 catalog checks (was only 5 file-level before)
- **Real auto-fix**: `fix_figure.py` patches 7 P0 defects (font size, color names, rotation, units, missing labels, tight bbox, close fig) and re-lints
- **Every matplotlib output is editable SVG** with `svg.fonttype='none'`

## Data this is built on

- **96 real papers** in 6 groups
- **96 Figure 1's** extracted as PNG (the visual reference for all style decisions)
- **Okabe-Ito color palette** (8 colorblind-safe colors, from public Wong 2011 Nature Methods) + NMI pastel + semantic mapping
- **6 venue configs** with measured column widths and font sizes
- **15-item defect catalog** derived from anti-patterns observed in real papers

## How to use

```
→ Read SKILL.md (the router)
→ It picks the right sub-skill (plot-mpl, diagram-tikz, ...)
→ Read that sub-skill's SKILL.md
→ For data plots: import figure_venue, set venue, use template or plot_mpl.py CLI
→ For diagrams: describe nodes + edges, get LaTeX or XML
→ For defect check: python lint_figure.py path/to/fig.png
→ For auto-fix:   python fix_figure.py path/to/script.py
```

## Repository layout

```
figure/
├── README.md
├── LICENSE                              MIT
├── SKILL.md                              Monorepo entry, routes to 5 sub-skills (v0.2)
├── skills/
│   ├── plot-mpl/
│   │   ├── SKILL.md
│   │   ├── figure_venue.py              Unified apply_venue() entry point (NEW v0.2)
│   │   ├── plot_mpl.py                  CLI: line/bar/scatter/heatmap/violin (NEW v0.2)
│   │   ├── templates/                   7 templates: line, bar, scatter, heatmap, violin, multi_panel, image_grid
│   │   └── references/                  palette, widths, taxonomy
│   ├── diagram-tikz/
│   │   ├── SKILL.md
│   │   └── references/templates.tex     1 TikZ template
│   ├── diagram-drawio/
│   │   ├── SKILL.md
│   │   └── references/template.xml      1 drawio XML
│   ├── venue-switch/
│   │   ├── SKILL.md
│   │   ├── venue_switch.py              CLI: reconfigure_figure() helper (NEW v0.2)
│   │   └── references/                  4 venue rule docs
│   └── figure-anti-defect/
│       ├── SKILL.md
│       ├── lint_figure.py               Real 15-item defect checker (REWRITTEN v0.2)
│       ├── fix_figure.py                Auto-patcher (NEW v0.2)
│       └── references/defect-catalog.md  15 defects
├── docs/                                 Internal notes + legal
├── examples/                             5 end-to-end demos
└── tests/                                Self-test on 96 real figures
```

## Install

```bash
# Claude Code
cp -R figure/ ~/.claude/skills/figure

# Or via monorepo
cd paper-suite && python install.py --only figure
```

## Verify

```bash
# Anti-defect on 96 real figures
cd figure
python tests/test_anti_defect.py
# Expected: ~89-92 / 96 pass basic file-level checks

# New in v0.2: full 15-item defect catalog on a single figure
python skills/figure-anti-defect/lint_figure.py path/to/fig.png
python skills/figure-anti-defect/lint_figure.py path/to/script.py

# Auto-fix common defects
python skills/figure-anti-defect/fix_figure.py path/to/script.py
```

## CLI quick reference

```bash
# Render a demo line plot for any of 6 venues
python skills/plot-mpl/plot_mpl.py demo line --venue nature_nmi --out fig.svg

# Render a 4-panel Nature NMI multi-panel demo
python skills/plot-mpl/templates/multi_panel.py --venue nature_nmi --out fig.svg

# Reconfigure an existing figure to a different venue
python skills/venue-switch/venue_switch.py neurips fig.svg
python skills/venue-switch/venue_switch.py --list
```

## Limitations

- 96 Figure 1's is a *visual* reference, not a labeled dataset
- TikZ templates cover only basic structures; complex custom diagrams may need hand-coding
- drawio output is XML; user edits in app.diagrams.net
- 6 venue configs (NeurIPS-CVPR / Nature / IEEE / NMI / cs_top / Classic); other venues not yet supported
- R backend for `apply_venue(backend='r')` emits rcParams-style dict but does not run ggplot2 itself (translation only)
- See each sub-skill for its own "Limitations" section

## License

MIT.


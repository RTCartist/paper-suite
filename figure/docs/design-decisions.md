# Figure Skill — Design Decisions

> Internal design notes. Not in user-facing README.

## 5 sub-skill scope

| Sub-skill | Input | Output | Does NOT do |
|---|---|---|---|
| **plot-mpl** | Data + chart type | matplotlib Python script + PNG/PDF | Diagrams, roadmaps |
| **diagram-tikz** | Node/edge description | TikZ LaTeX code + PDF | Data plots, decoration |
| **diagram-drawio** | Node/edge description | draw.io XML file | Same as tikz, but for editable UI |
| **venue-switch** | Existing figure + target venue | Reconfigured Python script | Redraw, change content |
| **figure-anti-defect** | 1 PNG/SVG/PDF | Defect report with severity + fix | Draw, auto-fix |

## Trigger words (non-overlapping)

```
"画个 line/bar/scatter/heatmap"            → plot-mpl
"画个架构/流程/几何"                       → diagram-tikz (LaTeX) or diagram-drawio (editable)
"改成 NeurIPS/Nature/IEEE 风格"           → venue-switch
"检查/审一下/has issue"                  → figure-anti-defect
```

## Shared resources

- `../../writing-style-corpus/figures/figure1/` — 96 real figures (visual reference)
- `references/figure-taxonomy.md` — chart type decision tree
- `references/palette-okabe-ito.md` — color-blind safe palette
- `references/venue-widths.md` — 4 venues' column widths and font sizes

## Main SKILL.md role

Router only.

## Decision log

1. **MIT license**
2. **5 sub-skills** (not more, not less): right granularity for academic figure work
3. **plot-mpl uses templates (.py), not prompts**: matplotlib templates are more reliable than prompt-described plots
4. **TikZ uses LaTeX templates (.tex)**: same reasoning
5. **draw.io outputs XML**: user opens in app.diagrams.net to edit
6. **venue-switch doesn't auto-run**: always produce a script, user runs it

## Scope: academic only

This skill does NOT cover:
- Marketing charts
- Infographics
- Web animations

If a user wants any of these, they should use a general-purpose tool.

## Future work

- 3D plots (matplotlib supports them but academic papers don't use them much)
- Animation / GIF (not common in static papers)
- More venues (currently 4: NeurIPS, Nature, IEEE, Classic)

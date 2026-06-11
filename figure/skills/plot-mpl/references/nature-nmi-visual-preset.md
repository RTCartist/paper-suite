# Nature/NMI Visual Preset

Use when the target is Nature, Nature Portfolio, Nature Machine Intelligence, Nature Methods, Science-like journals, or when the user asks for high-impact journal visual quality.

## Design Goal

Make figures look quiet, precise, and publication-ready:
- low-saturation colors
- clean axes
- strong panel hierarchy
- editable SVG
- legends that never cover data
- captions and panel labels that survive resizing

## Matplotlib Defaults

Set these before plotting:

```python
import matplotlib as mpl

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "DejaVu Sans", "Liberation Sans"],
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.7,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 3,
    "ytick.major.size": 3,
    "legend.frameon": False,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.02,
})
```

## Palette

Use low-saturation colors unless the user needs Okabe-Ito contrast:

| Role | Hex |
|---|---|
| primary blue | `#4C78A8` |
| muted orange | `#F58518` |
| muted green | `#54A24B` |
| muted red | `#E45756` |
| muted purple | `#B279A2` |
| neutral gray | `#6B7280` |
| light gray | `#D1D5DB` |

Rules:
- Use gray for baselines and secondary methods.
- Use one accent color for the main method.
- Avoid rainbow, jet, neon, and default saturated red/green pairs.
- Keep heatmaps perceptually ordered but restrained. Prefer a low-saturation custom map over bright `viridis` yellow when the heatmap is one panel in a Nature/NMI multi-panel figure.

## Layout

Single panel:
- width: 89 mm or 3.5 in as default single-column
- height: 2.2-2.8 in for line/bar/scatter
- axis label: 7-8 pt
- tick label: 6-7 pt
- line width: 1.0-1.5 pt

Multi-panel:
- Use GridSpec, not manual axes coordinates.
- Panel labels: lowercase bold `a`, `b`, `c`, placed at top-left outside each panel.
- Align y-labels and panel tops.
- Keep at least 0.22 in between panels unless axes share labels.
- Put shared legends above or to the right; never inside dense data.
- Avoid redundant "OURS" labels on bars when the x-axis label, legend, or color already identifies the method. Redundant labels collide with value labels easily.

## Panel Labels

Use a helper:

```python
def add_panel_label(ax, label):
    ax.text(
        -0.14, 1.06, label,
        transform=ax.transAxes,
        fontsize=9,
        fontweight="bold",
        va="top",
        ha="left",
    )
```

## Visual QA

Before returning a figure, check:
- editable SVG was written and `svg.fonttype` is `none`
- PNG preview exists for visual inspection
- panel labels exist for multi-panel figures
- no text below 6 pt
- legend does not cover data
- axis labels include units when units exist
- bar charts start at zero unless there is a defensible reason
- error bars, confidence intervals, or replicate counts are shown for empirical comparisons
- no non-uniform image stretching

## Output Note

When this preset is used, include:

```
### Visual preset
Nature/NMI: low-saturation palette, editable SVG, clean axes, panel-label QA.
```

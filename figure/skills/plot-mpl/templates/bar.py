#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
bar.py — Bar plot template (v0.2, Nature-style compliant)

Hard rules enforced (via figure_venue.apply_venue):
  - Three-font Arial/DejaVu/Liberation stack
  - svg.fonttype='none' (editable text)
  - Right + top spines off
  - Legend frame off
  - Y starts at 0 for bar charts (anti-defect rule #8)
  - "Ours" highlighted in red, baselines in gray
  - Error bars
  - Tightened x-limits to category range

Usage:  edit DATA / OUT_PATH / VENUE, then `python bar.py`
        (or use plot_mpl.py --type bar for CLI entry)
"""
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))  # .../plot-mpl/

from figure_venue import apply_venue, save_figure, PALETTE_OKABE_ITO  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


# ===== DATA (user edits here) =====
categories = ["Method A", "Method B", "Method C", "Method D", "Ours"]
values = [0.85, 0.88, 0.82, 0.91, 0.94]
errors = [0.01, 0.02, 0.015, 0.012, 0.008]
x_label = "Method"
y_label = "Accuracy (%)"

# ===== Venue =====
venue = "neurips"     # neurips | cvpr | ieee_tpami | nature | nature_nmi | cs_top
out_path = Path("out/bar_figure")
apply_venue(venue=venue, backend="python")

# ===== Plot =====
fig, ax = plt.subplots()
n = len(categories)
x_pos = np.arange(n)
OURS_IDX = n - 1   # last category is "Ours"

# Color scheme: baselines in gray, ours in vermillion-red
colors = [
    PALETTE_OKABE_ITO["vermilion"] if i == OURS_IDX else PALETTE_OKABE_ITO["blue"]
    for i in range(n)
]
# Last bar: "Ours" — make it stand out (vermillion + thicker edge)
edgewidths = [1.5 if i == OURS_IDX else 0.5 for i in range(n)]

bars = ax.bar(
    x_pos, values,
    yerr=errors,
    color=colors,
    edgecolor="black",
    linewidth=0.5,
    capsize=3,
    error_kw={"linewidth": 0.8},
)
for i, bar in enumerate(bars):
    bar.set_linewidth(edgewidths[i])

ax.set_xticks(x_pos)
ax.set_xticklabels(categories, rotation=20, ha="right")
ax.set_xlabel(x_label)
ax.set_ylabel(y_label)
ax.set_ylim(0, 1.0)  # Bar chart MUST start at 0 (anti-defect #8)
ax.grid(True, axis="y", linestyle="--", alpha=0.3)

fig.tight_layout(pad=2)
save_figure(fig, out_path / "figure.svg", close=False)
save_figure(fig, out_path / "figure.png", close=True)
print(f"Saved: {out_path}/figure.svg (editable) + figure.png (raster preview)")

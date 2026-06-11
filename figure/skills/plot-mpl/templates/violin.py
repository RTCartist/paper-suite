#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
violin.py — Violin plot template (v0.2, Nature-style compliant)

Usage:  edit DATA / OUT_PATH / VENUE, then `python violin.py`
"""
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))

from figure_venue import apply_venue, save_figure, PALETTE_OKABE_ITO  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


# ===== DATA (user edits here) =====
categories = ["Group A", "Group B", "Group C", "Group D"]
n_per_cat = 50
np.random.seed(42)
data = [np.random.normal(i, 0.5 + i * 0.2, n_per_cat) for i in range(len(categories))]
y_label = "Score"

venue = "neurips"
out_path = Path("out/violin_figure")
apply_venue(venue=venue, backend="python")

# ===== Plot =====
fig, ax = plt.subplots()
parts = ax.violinplot(
    data, positions=range(len(categories)),
    showmeans=True, showmedians=True, widths=0.7,
)
for pc in parts["bodies"]:
    pc.set_facecolor(PALETTE_OKABE_ITO["blue"])
    pc.set_alpha(0.6)
    pc.set_edgecolor("black")
    pc.set_linewidth(0.5)

ax.set_xticks(range(len(categories)))
ax.set_xticklabels(categories)
ax.set_ylabel(y_label)
ax.grid(True, axis="y", linestyle="--", alpha=0.3)

fig.tight_layout(pad=2)
save_figure(fig, out_path / "figure.svg", close=False)
save_figure(fig, out_path / "figure.png", close=True)
print(f"Saved: {out_path}/figure.svg (editable) + figure.png (raster preview)")

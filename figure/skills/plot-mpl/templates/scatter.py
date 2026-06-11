#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
scatter.py — Scatter plot template (v0.2, Nature-style compliant)

Usage:  edit DATA / OUT_PATH / VENUE, then `python scatter.py`
        (or use plot_mpl.py --type scatter for CLI entry)
"""
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))

from figure_venue import apply_venue, save_figure, PALETTE_OKABE_ITO  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


# ===== DATA (user edits here) =====
x = np.random.randn(50) * 2 + 5
y = x * 0.5 + np.random.randn(50) * 0.8 + 3
sizes = np.random.uniform(20, 200, 50)
x_label = "Variable X"
y_label = "Variable Y"

venue = "neurips"
out_path = Path("out/scatter_figure")
apply_venue(venue=venue, backend="python")

# ===== Plot =====
fig, ax = plt.subplots()
ax.scatter(
    x, y, s=sizes,
    c=PALETTE_OKABE_ITO["blue"],
    alpha=0.6,
    edgecolor="black",
    linewidth=0.3,
)

# Optional: linear fit (vermillion-red for emphasis)
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
x_line = np.linspace(x.min(), x.max(), 100)
ax.plot(
    x_line, p(x_line), "--",
    color=PALETTE_OKABE_ITO["vermilion"], linewidth=1.5,
    label=f"fit: y={z[0]:.2f}x+{z[1]:.2f}",
)
ax.legend(loc="upper left")

ax.set_xlabel(x_label)
ax.set_ylabel(y_label)

# Tighten limits to data range
ax.set_xlim(x.min() - 0.5, x.max() + 0.5)
ax.set_ylim(y.min() - 0.5, y.max() + 0.5)
ax.grid(True, linestyle="--", alpha=0.3)

fig.tight_layout(pad=2)
save_figure(fig, out_path / "figure.svg", close=False)
save_figure(fig, out_path / "figure.png", close=True)
print(f"Saved: {out_path}/figure.svg (editable) + figure.png (raster preview)")

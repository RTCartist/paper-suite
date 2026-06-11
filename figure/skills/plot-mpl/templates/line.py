#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
line.py — Line plot template (v0.2, Nature-style compliant)

Changes from v0.1:
  - All hard rules enforced via figure_venue.apply_venue() (no duplicated rcParams)
  - Three-font Arial/DejaVu/Liberation stack (Nature rule)
  - svg.fonttype='none' + pdf.fonttype=42 (editable text in SVG/PDF)
  - Right + top spines off, legend frame off
  - Primary output: SVG; secondary: PNG (300 dpi)
  - plt.close(fig) at the end
  - "Our method" highlighted in red, baselines in gray (Kaiming / Nature style)
  - Tightened y-limits to data range (no 0-100 sprawl)
  - Filled CI ribbon (Nature-style uncertainty)

Usage:
    # As a template — copy and replace DATA / OUT_PATH / VENUE
    # As a CLI:  see plot_mpl.py --type line
"""
import sys
from pathlib import Path

# Make the figure_venue module importable when running this template directly.
_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))  # .../plot-mpl/

from figure_venue import apply_venue, save_figure, PALETTE_OKABE_ITO  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


# ===== DATA (user edits here) =====
x = np.linspace(0, 100, 50)
y1 = 1 - 0.8 * np.exp(-x / 20) + np.random.normal(0, 0.01, len(x))
y2 = 1 - 0.6 * np.exp(-x / 25) + np.random.normal(0, 0.01, len(x))
y3 = 1 - 0.4 * np.exp(-x / 30) + np.random.normal(0, 0.01, len(x))
yerr1 = np.random.uniform(0.005, 0.02, len(x))
yerr2 = np.random.uniform(0.005, 0.02, len(x))
yerr3 = np.random.uniform(0.005, 0.02, len(x))
labels = ["Baseline", "Method A", "Ours"]
x_label = "Epoch"
y_label = "Accuracy (%)"
n_series = 3

# ===== Venue style (user picks one) =====
venue = "neurips"     # neurips | cvpr | ieee_tpami | nature | nature_nmi | cs_top
out_path = Path("out/line_figure")
apply_venue(venue=venue, backend="python")

# ===== Plot =====
fig, ax = plt.subplots()
series = [(y1, yerr1), (y2, yerr2), (y3, yerr3)][:n_series]

# Kaiming / Nature style: baselines in gray, ours in vermillion-red emphasis.
COLORS = [PALETTE_OKABE_ITO["gray"], PALETTE_OKABE_ITO["blue"], PALETTE_OKABE_ITO["vermilion"]]
LINEWIDTHS = [1.0, 1.0, 1.8]   # ours is thicker

for i, ((y, yerr), label, color, lw) in enumerate(zip(series, labels, COLORS, LINEWIDTHS)):
    ax.plot(x, y, color=color, label=label, linewidth=lw)
    if yerr is not None:
        ax.fill_between(x, y - yerr, y + yerr, color=color, alpha=0.15)

ax.set_xlabel(x_label)
ax.set_ylabel(y_label)

# Tighten y-limits to data range (Nature rule: never 0-100 when data is 80-95)
y_data_all = np.concatenate([s[0] for s in series])
y_min, y_max = y_data_all.min(), y_data_all.max()
y_pad = (y_max - y_min) * 0.1
ax.set_ylim(y_min - y_pad, min(1.0, y_max + y_pad))

ax.legend(loc="lower right")
ax.grid(True, linestyle="--", alpha=0.3)

fig.tight_layout(pad=2)
save_figure(fig, out_path / "figure.svg", close=False)
save_figure(fig, out_path / "figure.png", close=True)
print(f"Saved: {out_path}/figure.svg (editable) + figure.png (raster preview)")

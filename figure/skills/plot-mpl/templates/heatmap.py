#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
heatmap.py — Heatmap template (v0.2, Nature-style compliant)

Cell colors use 'Blues' (sequential) or 'RdBu_r' (diverging / z-score).
Luminance-checked text color so cells with dark backgrounds get white text.

Usage:  edit DATA / OUT_PATH / VENUE, then `python heatmap.py`
"""
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))

from figure_venue import apply_venue, save_figure, luminance_text_color  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


# ===== DATA (user edits here) =====
methods = ["Ours", "Method A", "Method B", "Method C", "Method D"]
tasks = ["Task 1", "Task 2", "Task 3", "Task 4", "Task 5", "Task 6"]
np.random.seed(42)
data = np.random.uniform(0.6, 0.95, (len(tasks), len(methods)))
data[:, 0] += 0.05  # "Ours" is slightly better

venue = "neurips"
out_path = Path("out/heatmap_figure")
apply_venue(venue=venue, backend="python")

# ===== Plot =====
fig, ax = plt.subplots()
im = ax.imshow(data, cmap="Blues", aspect="auto", vmin=0.5, vmax=1.0)

# Cell annotations with luminance-checked text color (Nature rule)
for i in range(len(tasks)):
    for j in range(len(methods)):
        # Sample the Blues colormap at this value to determine the cell color
        cell_hex = plt.get_cmap("Blues")((data[i, j] - 0.5) / 0.5)
        # Convert RGBA -> hex
        r, g, b, _ = cell_hex
        cell_hex_str = f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"
        text_color = luminance_text_color(cell_hex_str)
        ax.text(
            j, i, f"{data[i, j]:.2f}",
            ha="center", va="center",
            color=text_color, fontsize=8,
        )

ax.set_xticks(np.arange(len(methods)))
ax.set_xticklabels(methods, rotation=20, ha="right")
ax.set_yticks(np.arange(len(tasks)))
ax.set_yticklabels(tasks)

cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
cbar.ax.tick_params(labelsize=7)
cbar.set_label("Score", fontsize=8)

fig.tight_layout(pad=2)
save_figure(fig, out_path / "figure.svg", close=False)
save_figure(fig, out_path / "figure.png", close=True)
print(f"Saved: {out_path}/figure.svg (editable) + figure.png (raster preview)")

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Live demo: run plot-mpl + venue-switch to produce 1 figure that flips between NeurIPS and Nature style.

Output:
  out/training_neurips.pdf
  out/training_nature.pdf
"""

import sys
from pathlib import Path

# Add plot-mpl to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "skills" / "plot-mpl" / "templates"))
# Actually, just use the line.py template directly
TEMPLATE = Path(__file__).parent.parent.parent / "skills" / "plot-mpl" / "templates" / "line.py"

# Read the template
template_text = TEMPLATE.read_text(encoding="utf-8")

# Substitute the data section (first 10 lines) with our real data
# Simulated: 3 methods, 50 epochs, training loss
import numpy as np
np.random.seed(42)  # reproducible

x = np.arange(50)
acc_resnet = 0.55 + 0.30 * (1 - np.exp(-x / 12)) + np.random.normal(0, 0.008, 50)
acc_vit    = 0.50 + 0.35 * (1 - np.exp(-x / 16)) + np.random.normal(0, 0.008, 50)
acc_ours   = 0.45 + 0.45 * (1 - np.exp(-x / 14)) + np.random.normal(0, 0.005, 50)

# Run template
import matplotlib.pyplot as plt

def apply_venue_style(venue='neurips'):
    if venue == 'neurips':
        plt.rcParams.update({
            'font.size': 10, 'axes.titlesize': 10, 'axes.labelsize': 10,
            'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8,
            'lines.linewidth': 1.5, 'lines.markersize': 5,
            'figure.figsize': (3.33, 2.5),
        })
    elif venue == 'nature':
        plt.rcParams.update({
            'font.size': 7, 'axes.titlesize': 7, 'axes.labelsize': 6,
            'xtick.labelsize': 5, 'ytick.labelsize': 5, 'legend.fontsize': 6,
            'lines.linewidth': 0.5, 'lines.markersize': 3,
            'figure.figsize': (3.5, 2.6),
        })

def plot_for_venue(venue, out_path):
    apply_venue_style(venue)
    fig, ax = plt.subplots()
    n_series = 3
    series = [(acc_resnet, 0.01), (acc_vit, 0.01), (acc_ours, 0.005)]
    labels = ['ResNet-50', 'ViT-B/16', 'Ours']
    colors = ['#999999', '#0072B2', '#D55E00']  # Okabe-Ito
    for i, ((y, yerr), label, color) in enumerate(zip(series, labels, colors)):
        ax.plot(x, y, color=color, label=label, linewidth=plt.rcParams['lines.linewidth'])
        ax.fill_between(x, y - yerr, y + yerr, color=color, alpha=0.15)
    ax.set_xlabel('Epoch')
    ax.set_ylabel('Top-1 Accuracy')
    ax.legend(loc='lower right', fontsize=plt.rcParams['legend.fontsize'])
    ax.grid(True, linestyle='--', alpha=0.3)
    plt.tight_layout()
    plt.savefig(out_path, bbox_inches='tight')
    plt.close()

# Output
out_dir = Path(__file__).parent / "out"
out_dir.mkdir(exist_ok=True)
plot_for_venue('neurips', out_dir / "training_neurips.pdf")
plot_for_venue('nature', out_dir / "training_nature.pdf")
print(f"Saved:")
print(f"  {out_dir / 'training_neurips.pdf'}")
print(f"  {out_dir / 'training_nature.pdf'}")
print()
print("Open in browser or PDF viewer to compare:")
print("  - training_neurips.pdf: 3.33x2.5 in, 10pt, line 1.5pt")
print("  - training_nature.pdf:  3.5x2.6 in, 7pt,  line 0.5pt")

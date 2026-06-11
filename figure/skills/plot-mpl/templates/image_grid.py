#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
image_grid.py — Image grid template (v0.2, Nature-style compliant)

For "Attention/segmentation samples" / "Qualitative result" Nature figures —
typically 4-16 panels of small images arranged in a grid, with optional row
labels and a single shared colorbar.

Usage:
    # Edit DATA list below (each entry is a path to a PNG / JPG).
    # Or import and pass programmatically.

Three layouts:
  - 'NxN'        : square grid (default 4x4)
  - 'rows'       : N rows, M cols (rows = n_samples, cols = views)
  - 'one-big'    : 1 main image left + 3-4 small images right

Hard rules (via figure_venue.apply_venue):
  - SVG with editable text (svg.fonttype='none')
  - Arial/DejaVu/Liberation font stack
  - No top/right spines
  - panel labels 'a', 'b', 'c' bold lowercase top-left
  - tight_layout before save
"""
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))

from figure_venue import apply_venue, save_figure, PALETTE_OKABE_ITO  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


def render_image_grid(
    image_paths,
    labels=None,
    n_cols: int = 4,
    layout: str = "NxN",
    titles: list[str] | None = None,
    venue: str = "nature_nmi",
    out_path: str = "out/image_grid.svg",
    show_colorbar: bool = False,
    colorbar_label: str = "",
):
    """
    Args:
        image_paths: list of paths (PNG / JPG). Each is loaded as RGB.
        labels: optional list of strings, one per image (rendered below).
        n_cols: number of columns (NxN or rows mode).
        layout: 'NxN' | 'rows' | 'one-big'
        titles: optional list, one per image (rendered above).
        venue: passed to apply_venue.
        out_path: output .svg (PNG also written).
        show_colorbar: if True, assume all images are 2D and share a colorbar.
    Returns: fig, axs
    """
    n = len(image_paths)
    assert n > 0, "no image paths provided"

    apply_venue(venue=venue, backend="python")

    if layout == "NxN":
        n_rows = (n + n_cols - 1) // n_cols
        fig, axs = plt.subplots(n_rows, n_cols, figsize=(2.5 * n_cols, 2.5 * n_rows))
        axs = np.atleast_2d(axs)
    elif layout == "rows":
        n_rows = n
        fig, axs = plt.subplots(n_rows, n_cols, figsize=(2.5 * n_cols, 2.5 * n_rows))
        axs = np.atleast_2d(axs)
    elif layout == "one-big":
        n_rows = (n - 1 + n_cols - 1) // n_cols
        fig = plt.figure(figsize=(2.5 * (n_cols + 1), 2.5 * n_rows))
        gs = fig.add_gridspec(n_rows, n_cols + 1, wspace=0.3, hspace=0.3)
        axs = np.empty((n_rows, n_cols + 1), dtype=object)
        axs[0, 0] = fig.add_subplot(gs[:, 0])  # big left
        for r in range(n_rows):
            for c in range(1, n_cols + 1):
                axs[r, c] = fig.add_subplot(gs[r, c])
    else:
        raise ValueError(f"Unknown layout: {layout}")

    # Load all images
    from PIL import Image as PILImage
    imgs = []
    for p in image_paths:
        p = Path(p)
        if not p.exists():
            # Use a placeholder
            arr = np.full((100, 100, 3), 230, dtype=np.uint8)
            imgs.append(arr)
        else:
            imgs.append(np.asarray(PILImage.open(p).convert("RGB")))

    # If show_colorbar, all images must be 2D (or flattened to 2D)
    if show_colorbar:
        from PIL import Image as PILImage
        imgs_2d = []
        for p in image_paths:
            p = Path(p)
            if not p.exists():
                imgs_2d.append(np.full((100, 100), 128, dtype=np.uint8))
            else:
                # If RGB, convert to grayscale for the colorbar
                imgs_2d.append(np.asarray(PILImage.open(p).convert("L")))
        imgs = imgs_2d

    flat_axes = axs.flatten() if hasattr(axs, "flatten") else [axs]
    for i, ax in enumerate(flat_axes):
        if i >= n:
            ax.set_axis_off()
            continue
        if show_colorbar:
            im = ax.imshow(imgs[i], cmap="viridis", aspect="auto")
        else:
            im = ax.imshow(imgs[i], aspect="auto")
        ax.set_xticks([])
        ax.set_yticks([])
        # Panel label
        if labels and i < len(labels) and labels[i]:
            label_char = chr(ord("a") + i)
            ax.text(
                -0.05, 1.06, label_char,
                transform=ax.transAxes,
                fontsize=18, fontweight="bold",
                va="top", ha="right",
            )
        if titles and i < len(titles) and titles[i]:
            ax.set_title(titles[i], fontsize=10)
        if show_colorbar and i == n - 1:
            cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
            cbar.ax.tick_params(labelsize=7)
            if colorbar_label:
                cbar.set_label(colorbar_label, fontsize=8)

    fig.tight_layout(pad=2)
    save_figure(fig, out_path, close=False)
    png = str(Path(out_path).with_suffix(".png"))
    save_figure(fig, png, close=True)
    print(f"Saved: {out_path} (+ {png})")
    return fig, axs


def example(out_path: str = "out/image_grid.svg"):
    """Build a 2x4 grid of fake 4-channel 'sample' images (no real images required)."""
    from PIL import Image as PILImage
    import numpy as np
    rng = np.random.default_rng(42)
    paths = []
    tmp = Path("out/_grid_examples")
    tmp.mkdir(parents=True, exist_ok=True)
    for i in range(8):
        arr = (rng.uniform(0, 255, (80, 80, 3))).astype(np.uint8)
        p = tmp / f"sample_{i+1}.png"
        PILImage.fromarray(arr).save(p)
        paths.append(str(p))
    render_image_grid(
        image_paths=paths,
        labels=[f"sample {i+1}" for i in range(8)],
        n_cols=4, layout="NxN",
        titles=[f"view {i+1}" for i in range(8)],
        out_path=out_path,
    )


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Render an image grid (Nature-style qualitative result figure).")
    ap.add_argument("--venue", default="nature_nmi", choices=["neurips", "cvpr", "nature", "nature_nmi", "ieee_tpami", "cs_top"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--n-cols", type=int, default=4)
    ap.add_argument("--layout", default="NxN", choices=["NxN", "rows", "one-big"])
    ap.add_argument("--demo", action="store_true", help="run with synthetic 8-image demo data")
    args = ap.parse_args()

    apply_venue(venue=args.venue, backend="python")
    if args.demo:
        example(args.out)
    else:
        raise SystemExit("Pass --demo to use synthetic 8-image demo data; or import render_image_grid()")


if __name__ == "__main__":
    main()

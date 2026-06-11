#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
multi_panel.py — Multi-panel GridSpec template (v0.2, Nature-style compliant)

A 4-panel figure for "Comparison + Ablation + Detail + Summary" — the most common
Nature figure-1 archetype. The user fills in 4 sub-figures (each is a dict with
type + kwargs passed to the per-panel renderers).

Hard rules enforced (via figure_venue.apply_venue + Nature reproduction checklist):
  - Bold lowercase panel labels ('a', 'b', 'c', 'd') via ax.text + transAxes
  - 3-level info hierarchy: overview / deviation / relationship (anti-redundancy)
  - Y-limits tightened per panel
  - Legend frame off
  - Primary output: SVG (editable text)

Usage:
    # Edit PANELS list below, or import from a notebook.
    # For CLI usage see multi_panel_cli.py (or pass --data-json).

Three layouts are supported out of the box:
  - 2x2 grid (default):                  .-----.-----.
                                          |  a  |  b  |
                                          .-----.-----.
                                          |  c  |  d  |
                                          .-----.-----.
  - 'top-wide' (overview + 3 small):     .-------------------.
                                          |         a          |
                                          .--------.----------.
                                          |   b    |    c     |
                                          .--------.----------.
                                          |        d          |
                                          .-------------------.
  - 'side-wide' (3 stacked + summary):   .--------.----------.
                                          |   a    |          |
                                          |   b    |    d     |
                                          |   c    |          |
                                          .--------.----------.
"""
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent.parent))

from figure_venue import apply_venue, save_figure, PALETTE_NMI_PASTEL, PALETTE_NATURE_SCIENCE, PALETTE_OKABE_ITO, style_panel_label, set_text_typography  # noqa: E402

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np


# ============================================================================
# Typography helpers (Nature / Nature-Science style is built from these)
# ============================================================================
# These wrappers ensure every renderer's axes labels, tick labels, and
# titles get the venue-correct weight + letter-spacing — not just the
# rcParams defaults. The same is true for in-bar / in-cell text.

def apply_axes_typography(ax, kind: str = "body"):
    """Apply typography to an axes' standard text elements.
    `kind` is the NATURE_TYPOGRAPHY key (heading / body / display / caption / small_caps)
    for the axis labels + title. Tick labels always use 'body'."""
    for txt in (ax.xaxis.label, ax.yaxis.label, ax.title):
        set_text_typography(txt, kind)
    for label in ax.get_xticklabels() + ax.get_yticklabels():
        set_text_typography(label, "body")


def add_in_bar_text(ax, x, y, text, *, color=None, bar_color="#FFFFFF",
                    size: int = 9, kind: str = "body"):
    """Add text inside a bar (luminance-checked), with the right typography."""
    if color is None:
        color = luminance_text_color(bar_color)
    t = ax.text(x, y, text, ha="center", va="center", color=color, fontsize=size)
    set_text_typography(t, kind)
    return t


def add_caption(ax, x_frac, y_frac, text, **kwargs):
    """Add a small caption (figure legend / sub-caption) in the figure coordinates."""
    from matplotlib.transforms import blended_transform_factory
    t = ax.text(
        x_frac, y_frac, text,
        transform=blended_transform_factory(ax.transAxes, ax.transAxes),
        **kwargs,
    )
    set_text_typography(t, "caption")
    return t


def add_small_caps(ax, x_frac, y_frac, text, **kwargs):
    """Add 'OURS' / 'BASELINE' style small-caps text in axes-fraction coordinates."""
    t = ax.text(
        x_frac, y_frac, text,
        transform=ax.transAxes,
        **kwargs,
    )
    set_text_typography(t, "small_caps")
    return t


def luminance_text_color(hex_color: str) -> str:
    """Return 'white' for dark backgrounds, ink_2 charcoal for light.
    Used for in-cell / in-bar text contrast (Nature-Science rule)."""
    c = hex_color.lstrip("#")
    if len(c) != 6:
        return "#333333"
    r = int(c[0:2], 16) / 255.0
    g = int(c[2:4], 16) / 255.0
    b = int(c[4:6], 16) / 255.0
    return "white" if 0.299 * r + 0.587 * g + 0.114 * b < 0.5 else "#1A1A1A"


# ============================================================================
# Mini-renderers (one per panel). Each takes (ax, data_dict) and draws.
# ============================================================================


# ============================================================================
# Mini-renderers (one per panel). Each takes (ax, data_dict) and draws.
# ============================================================================

def render_line(ax, data):
    x = np.asarray(data["x"], dtype=float)
    y = np.asarray(data["y"], dtype=float)
    yerr = np.asarray(data["yerr"], dtype=float) if data.get("yerr") is not None else None
    color = data.get("color", PALETTE_OKABE_ITO["blue"])
    lw = data.get("linewidth", 1.5)
    ax.plot(x, y, color=color, linewidth=lw)
    if yerr is not None:
        ax.fill_between(x, y - yerr, y + yerr, color=color, alpha=0.15)
    ax.set_xlabel(data.get("x_label", ""))
    ax.set_ylabel(data.get("y_label", ""))
    y_pad = (y.max() - y.min()) * 0.1
    ax.set_ylim(y.min() - y_pad, y.max() + y_pad)
    if data.get("grid", True):
        ax.grid(True, linestyle="--", alpha=0.3)
    # Optional: end-of-line value annotation (Nature style)
    if data.get("end_value"):
        end_x, end_y = x[-1], y[-1]
        # Offset 8 px to the right of the last data point so the value sits
        # NEXT to the curve end, not on top of it. ink_2 charcoal per
        # Nature style guide (not the line color, which would be loud).
        ax.annotate(
            f" {data['end_value']}",
            xy=(end_x, end_y),
            xytext=(8, 0),
            textcoords="offset points",
            color=PALETTE_NATURE_SCIENCE.get("ink_2", "#333333"),
            fontsize=9, va="center", ha="left",
        )
    apply_axes_typography(ax)
    return ax


def render_bar(ax, data):
    cats = data["categories"]
    ys = np.asarray(data["values"], dtype=float)
    yerrs = np.asarray(data["errors"], dtype=float) if data.get("errors") is not None else None
    n = len(cats)
    x = np.arange(n)
    # Auto-detect Nature palette vs Okabe-Ito: Nature-Science uses ink-blue
    # baseline + terracotta hero (vs Okabe-Ito's bright vermillion + blue).
    if data.get("colors"):
        colors = data["colors"]
    else:
        try:
            colors = [
                PALETTE_NATURE_SCIENCE["hero_dark"] if i == n - 1
                else PALETTE_NATURE_SCIENCE["baseline_1"]
                for i in range(n)
            ]
        except KeyError:
            colors = [
                PALETTE_OKABE_ITO["vermilion"] if i == n - 1
                else PALETTE_OKABE_ITO["blue"]
                for i in range(n)
            ]
    bars = ax.bar(x, ys, yerr=yerrs, color=colors, edgecolor="black", linewidth=0.5,
                  capsize=3, error_kw={"linewidth": 0.8})
    ax.set_xticks(x)
    ax.set_xticklabels(cats, rotation=20, ha="right")
    ax.set_xlabel(data.get("x_label", ""))
    ax.set_ylabel(data.get("y_label", ""))
    ax.set_ylim(0, 1.0)
    ax.grid(True, axis="y", linestyle="--", alpha=0.3)

    # In-bar value labels (Nature: top of bar, body weight, ink_1)
    if data.get("in_bar_values", True):
        for i, (bar, val) in enumerate(zip(bars, ys)):
            add_in_bar_text(
                ax, bar.get_x() + bar.get_width() / 2, val + 0.012,
                f"{val:.2f}",
                size=8.5, kind="body",
            )

    # Highlight "Ours" with a small-caps annotation above the *last* bar.
    # Use axes-fraction coordinates (add_small_caps expects 0-1) so the label
    # is anchored relative to the panel itself, not to data x values that
    # could put the label outside the visible axis.
    #
    # Color: ink_2 charcoal #333333 (NOT hero_dark red). Nature style guide
    # explicitly says ❌ "Big OURS labels in red" — small-caps should be quiet
    # and let the colored bar speak for itself. The +1.5 letter-spacing from
    # set_text_typography(small_caps) gives it the typeset feel.
    if n >= 2 and data.get("highlight_ours", True):
        # Center of the last bar in axes-fraction coordinates.
        # IMPORTANT: divide by ax.bbox.width (the axes' own pixel width),
        # NOT ax.figure.bbox.width (the full figure width) — otherwise
        # the OURS tag drifts to the middle of the figure when the panel
        # only spans a small fraction of it.
        x_data_last = x[-1]
        x_disp_last = ax.transData.transform((x_data_last, 0))[0]
        x_frac_last = (x_disp_last - ax.bbox.x0) / ax.bbox.width
        # Clamp into (0, 1) so a bar at the very right edge can't overflow
        x_frac_last = max(0.0, min(1.0, x_frac_last))
        # Just above the bar (use a fixed 0.04 padding in axes y)
        add_small_caps(
            ax, x_frac_last, 0.94, "OURS",
            ha="center", va="top",
            color=PALETTE_NATURE_SCIENCE.get("ink_2", "#333333"),
            fontsize=7.5,
        )

    # Optional n= / p= statistical annotation (italic, ink_3) — axes fraction
    # so it stays inside the panel even with categorical x.
    if data.get("stat"):
        ax.text(
            0.97, 0.04, data["stat"],
            ha="right", va="bottom",
            transform=ax.transAxes,
            color=PALETTE_NATURE_SCIENCE.get("ink_3", "#595959"),
            fontsize=7.5, style="italic",
        )
    apply_axes_typography(ax)
    return ax


def render_scatter(ax, data):
    x = np.asarray(data["x"], dtype=float)
    y = np.asarray(data["y"], dtype=float)
    sizes = np.asarray(data.get("sizes", [40] * len(x)), dtype=float)
    color = data.get("color", PALETTE_OKABE_ITO["blue"])
    ax.scatter(x, y, s=sizes, c=color, alpha=0.6, edgecolor="black", linewidth=0.3)
    ax.set_xlabel(data.get("x_label", ""))
    ax.set_ylabel(data.get("y_label", ""))
    ax.grid(True, linestyle="--", alpha=0.3)
    apply_axes_typography(ax)
    return ax


def render_heatmap(ax, data):
    arr = np.asarray(data["values"], dtype=float)
    im = ax.imshow(arr, cmap=data.get("cmap", "Blues"), aspect="auto",
                   vmin=data.get("vmin"), vmax=data.get("vmax"))
    if data.get("row_labels") and data.get("col_labels"):
        ax.set_xticks(np.arange(len(data["col_labels"])))
        ax.set_xticklabels(data["col_labels"], rotation=20, ha="right")
        ax.set_yticks(np.arange(len(data["row_labels"])))
        ax.set_yticklabels(data["row_labels"])
    if data.get("annotate", True):
        for i in range(arr.shape[0]):
            for j in range(arr.shape[1]):
                rgba = plt.get_cmap(data.get("cmap", "Blues"))(
                    (arr[i, j] - (data.get("vmin") or arr.min())) /
                    max(1e-9, (data.get("vmax") or arr.max()) - (data.get("vmin") or arr.min()))
                )
                cell_hex = f"#{int(rgba[0]*255):02x}{int(rgba[1]*255):02x}{int(rgba[2]*255):02x}"
                t = ax.text(j, i, f"{arr[i, j]:.2f}", ha="center", va="center",
                            color=luminance_text_color(cell_hex), fontsize=8)
                set_text_typography(t, "body")
    # Mark "Ours" column with a small-caps header (terracotta, top)
    if data.get("col_labels"):
        col_idx = 0
        if data["col_labels"][col_idx].lower() in ("ours", "method (ours)", "proposed"):
            add_small_caps(
                ax, col_idx, -0.55, data["col_labels"][col_idx],
                ha="center", va="bottom",
                color=PALETTE_NATURE_SCIENCE.get("hero_dark", "#B33A29"),
                fontsize=7.5,
            )
    cbar = ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.ax.tick_params(labelsize=7)
    cbar.set_label(data.get("cbar_label", ""), fontsize=8.5)
    apply_axes_typography(ax)
    return ax


def render_kpi(ax, data):
    """One big headline number + label, in Nature-Science display style.
    data: {"value": "87.8%", "label": "Top-1 fine-tuned", "delta": "+1.8"}"""
    value = str(data.get("value", "—"))
    label = data.get("label", "")
    delta = data.get("delta", "")

    ax.set_axis_off()  # KPI card has no axis frame
    # Big value (light weight, ~34 pt, negative tracking)
    t = ax.text(0.5, 0.62, value, ha="center", va="center",
                fontsize=34,
                color=PALETTE_NATURE_SCIENCE.get("ink_1", "#1A1A1A"))
    set_text_typography(t, "display")
    # Delta (small italic, with sign)
    if delta:
        delta_color = (
            PALETTE_NATURE_SCIENCE.get("positive", "#2E6F40")
            if str(delta).startswith("+")
            else PALETTE_NATURE_SCIENCE.get("negative", "#9C2A1F")
        )
        t = ax.text(0.5, 0.42, delta, ha="center", va="center",
                    fontsize=11, color=delta_color, style="italic")
        set_text_typography(t, "caption")
    # Label (small caps, body weight)
    t = ax.text(0.5, 0.22, label, ha="center", va="center",
                fontsize=9,
                color=PALETTE_NATURE_SCIENCE.get("ink_2", "#333333"))
    set_text_typography(t, "small_caps")
    return ax


RENDERERS = {
    "line": render_line,
    "bar": render_bar,
    "scatter": render_scatter,
    "heatmap": render_heatmap,
    "kpi": render_kpi,
}


# ============================================================================
# Panel label helper — bold lowercase 'a', 'b', 'c' top-left of each subplot
# ============================================================================

def label_panel(ax, label: str, fontsize: int = 22, venue: str = "nature_nmi"):
    """Style a panel label with the venue's typography (heading weight +
    tracking). Defaults to NMI 22pt SemiBold; Science uses 16pt.
    Delegates to figure_venue.style_panel_label for consistency."""
    return style_panel_label(ax, label, venue=venue, fontsize=fontsize)


# ============================================================================
# 4-panel GridSpec orchestrator
# ============================================================================

def render_multipanel(panels, layout: str = "2x2", venue: str = "nature_nmi",
                      figsize=(22, 17)):
    """
    panels: list of 4 dicts: {"type": "line"|"bar"|..., "data": {...}, "label": "a"}
    layout: "2x2" | "top-wide" | "side-wide"
    Returns: fig, axs
    """
    assert len(panels) == 4, f"Need exactly 4 panels, got {len(panels)}"
    apply_venue(venue=venue, backend="python")
    fig = plt.figure(figsize=figsize)

    if layout == "2x2":
        gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.35, wspace=0.25)
        axs = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
               fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]
    elif layout == "top-wide":
        gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.35, wspace=0.25,
                               height_ratios=[1.5, 1, 1])
        axs = [fig.add_subplot(gs[0, :]),
               fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1]),
               fig.add_subplot(gs[2, :])]
    elif layout == "side-wide":
        gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.35, wspace=0.25,
                               width_ratios=[1, 1.4])
        axs = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
               fig.add_subplot(gs[1, 0]),
               fig.add_subplot(gs[2, 0])]
        # The last panel becomes the side-wide span
        # Re-purpose gs[1:,1] for the summary; for simplicity here, 4 panels only.
        axs[3] = fig.add_subplot(gs[1:, 1])
    else:
        raise ValueError(f"Unknown layout: {layout}")

    for ax, panel in zip(axs, panels):
        rtype = panel["type"]
        RENDERERS[rtype](ax, panel["data"])
        if panel.get("label"):
            label_panel(ax, panel["label"], venue=venue)

    return fig, axs


# ============================================================================
# Example (4-panel Nature-style figure-1 mockup)
# ============================================================================

def example_panels(venue: str = "nature_science"):
    """A 4-panel 'Method + Main result + Ablation + Summary' mockup, with full
    Nature-Science typography (KPI callouts, in-bar value labels, small-caps
    "OURS" annotations, statistical n= / p= footers).
    """
    np.random.seed(42)

    # Use the active Nature-Science palette if present.
    try:
        line_color = PALETTE_NATURE_SCIENCE["hero_dark"]
        bar_baseline = PALETTE_NATURE_SCIENCE["baseline_1"]
        bar_hero = PALETTE_NATURE_SCIENCE["hero_dark"]
    except KeyError:
        line_color = PALETTE_OKABE_ITO["vermilion"]
        bar_baseline = PALETTE_OKABE_ITO["blue"]
        bar_hero = PALETTE_OKABE_ITO["vermilion"]

    # Panel a: training curve (line) — Nature style with end-of-line value label
    x = np.linspace(0, 50, 50)
    y_baseline = 0.55 + 0.30 * (1 - np.exp(-x / 12)) + np.random.normal(0, 0.005, 50)
    y_ours = 0.50 + 0.45 * (1 - np.exp(-x / 14)) + np.random.normal(0, 0.003, 50)
    panel_a = {
        "label": "a",
        "type": "line",
        "data": {
            "x": x.tolist(),
            "y": y_ours.tolist(),
            "yerr": (np.random.uniform(0.001, 0.005, 50)).tolist(),
            "color": line_color,
            "x_label": "Epoch",
            "y_label": "Top-1 Accuracy",
            "end_value": "89.2%",
        },
    }
    # Panel b: main result bar (Nature style with in-bar values + n= + OURS tag)
    panel_b = {
        "label": "b",
        "type": "bar",
        "data": {
            "categories": ["ResNet-50", "ViT-B/16", "Swin-T", "Ours"],
            "values": [0.762, 0.792, 0.811, 0.892],
            "errors": [0.004, 0.005, 0.004, 0.003],
            "x_label": "Method",
            "y_label": "ImageNet Top-1",
            "colors": [bar_baseline, bar_baseline, bar_baseline, bar_hero],
            "in_bar_values": True,
            "highlight_ours": True,
            "stat": "n=5 runs, p<0.001",
        },
    }
    # Panel c: ablation bar
    panel_c = {
        "label": "c",
        "type": "bar",
        "data": {
            "categories": ["baseline", "+ A", "+ A + B", "+ A + B + C", "Ours"],
            "values": [0.762, 0.791, 0.824, 0.857, 0.892],
            "errors": [0.005, 0.005, 0.005, 0.005, 0.004],
            "x_label": "Configuration",
            "y_label": "Accuracy",
            "colors": [bar_baseline, bar_baseline, bar_baseline, bar_baseline, bar_hero],
            "in_bar_values": True,
            "highlight_ours": True,
            "stat": "n=5 runs, p<0.001",
        },
    }
    # Panel d: heatmap summary (Nature style with luminance + "OURS" header)
    methods = ["Ours", "Swin-T", "ViT-B/16", "ResNet-50"]
    benchmarks = ["ImageNet", "COCO", "ADE20K", "Cityscapes"]
    arr = np.random.uniform(0.6, 0.95, (len(benchmarks), len(methods)))
    arr[:, 0] += 0.05  # boost Ours column
    panel_d = {
        "label": "d",
        "type": "heatmap",
        "data": {
            "values": arr.tolist(),
            "row_labels": benchmarks,
            "col_labels": methods,
            "vmin": 0.5, "vmax": 1.0,
            "cmap": "Blues",
            "annotate": True,
            "cbar_label": "Score",
        },
    }
    return [panel_a, panel_b, panel_c, panel_d]


def add_figure_caption(fig, caption_text: str, venue: str = "nature_science"):
    """
    Add a Nature-style figure caption below the figure.

    Nature captions are: "Figure 1 | The proposed method for ..."  — 200-400 words
    self-contained so a reader understands the figure without reading the body text.

    Here we render a short caption as a single text block below the figure,
    using the venue's caption typography (regular weight, ~7pt, ink_2 charcoal).
    """
    if not caption_text:
        return
    # Use figure-level text (not on an axes) so it sits below the figure
    # regardless of layout. We add bottom room via subplots_adjust.
    fig.text(
        0.05, 0.02,
        caption_text,
        ha="left", va="bottom",
        fontsize=7 if venue in ("nature", "nature_science") else 8,
        color=PALETTE_NATURE_SCIENCE.get("ink_2", "#333333")
              if venue in ("nature_science", "nature_nmi")
              else "#333333",
        wrap=True,
    )
    # Reserve room for the caption text
    fig.subplots_adjust(bottom=0.18 if venue in ("nature_science", "nature_nmi") else 0.12)


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Render a 4-panel Nature-style figure")
    ap.add_argument("--venue", default="nature_nmi", choices=["neurips", "cvpr", "nature", "nature_nmi", "nature_science", "ieee_tpami", "cs_top"])
    ap.add_argument("--layout", default="2x2", choices=["2x2", "top-wide", "side-wide"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--caption", default=None,
                    help="Nature-style figure caption (self-contained 1-2 sentence summary)")
    args = ap.parse_args()
    panels = example_panels(venue=args.venue)
    fig, _axs = render_multipanel(panels, layout=args.layout, venue=args.venue)
    if args.caption:
        add_figure_caption(fig, args.caption, venue=args.venue)
    else:
        fig.tight_layout(pad=2)
    save_figure(fig, args.out, close=False)
    png = str(Path(args.out).with_suffix(".png"))
    save_figure(fig, png, close=True)
    print(f"Saved: {args.out} (+ {png})")


if __name__ == "__main__":
    main()

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
plot_mpl.py — CLI wrapper for the 5 plot-mpl templates.

Lets the user generate a publication-grade figure without writing Python:

    python plot_mpl.py line \
        --x "0,1,2,3,4" --y "0.1,0.4,0.7,0.85,0.92" \
        --x-label "Epoch" --y-label "Accuracy" \
        --venue nature --out out/line.svg

Or pass data via a CSV file with --data-csv:

    python plot_mpl.py bar \
        --data-csv ablation.csv --col-x method --col-y acc --col-err std \
        --venue neurips --out out/ablation.svg

Or use one of the bundled demos:

    python plot_mpl.py demo line --venue nature_nmi --out out/line.svg

Backend: this CLI is Python (matplotlib) only. For R, see figure_venue.apply_venue
which supports backend='r' and emits an rcParams-style dict for translation.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

_THIS = Path(__file__).resolve()
sys.path.insert(0, str(_THIS.parent))

from figure_venue import apply_venue, save_figure, VENUE_STYLES, PALETTE_OKABE_ITO  # noqa: E402

import matplotlib.pyplot as plt
import numpy as np


# ============================================================================
# Plot implementations — one per chart type. Each accepts:
#   ax      : matplotlib axes
#   data    : dict with parsed CSV / CLI data (already typed)
# Returns the ax (so callers can post-process).
# ============================================================================

def plot_line(ax, data):
    x = np.asarray(data["x"], dtype=float)
    ys = [np.asarray(y, dtype=float) for y in data["ys"]]
    yerrs_raw = data.get("yerrs")
    if yerrs_raw is None:
        yerrs = [None] * len(ys)
    else:
        yerrs = [np.asarray(e, dtype=float) if e is not None else None for e in yerrs_raw]
    labels = data.get("labels") or [f"series {i+1}" for i in range(len(ys))]

    # Pull the current cycler so the line plot respects the venue's palette
    # (e.g. NMI pastel when venue='nature_nmi').
    cycle = plt.rcParams.get("axes.prop_cycle", None)
    palette = []
    if cycle is not None:
        try:
            palette = [c["color"] for c in cycle]
        except (TypeError, KeyError):
            palette = []
    if not palette:
        palette = [
            PALETTE_OKABE_ITO["gray"],
            PALETTE_OKABE_ITO["blue"],
            PALETTE_OKABE_ITO["vermilion"],
            PALETTE_OKABE_ITO["blu_grn"],
            PALETTE_OKABE_ITO["red_purp"],
        ]

    for i, (y, yerr, label) in enumerate(zip(ys, yerrs, labels)):
        color = palette[i % len(palette)]
        is_ours = (i == len(ys) - 1 and len(ys) > 1)  # last series is "ours" by default
        lw = 1.8 if is_ours else 1.0
        ax.plot(x, y, color=color, label=label, linewidth=lw)
        if yerr is not None:
            ax.fill_between(x, y - yerr, y + yerr, color=color, alpha=0.15)
    ax.set_xlabel(data.get("x_label", ""))
    ax.set_ylabel(data.get("y_label", ""))
    if len(ys) > 1:
        ax.legend(loc="lower right")
    # Tighten y-limits
    y_all = np.concatenate(ys)
    pad = (y_all.max() - y_all.min()) * 0.1
    ax.set_ylim(y_all.min() - pad, min(1.0, y_all.max() + pad))
    ax.grid(True, linestyle="--", alpha=0.3)
    return ax


def plot_bar(ax, data):
    cats = data["categories"]
    ys = np.asarray(data["values"], dtype=float)
    yerrs = np.asarray(data["errors"], dtype=float) if data.get("errors") else None
    n = len(cats)
    x = np.arange(n)
    COLORS = [PALETTE_OKABE_ITO["vermilion"] if i == n - 1 else PALETTE_OKABE_ITO["blue"] for i in range(n)]
    ax.bar(x, ys, yerr=yerrs, color=COLORS, edgecolor="black", linewidth=0.5,
           capsize=3, error_kw={"linewidth": 0.8})
    ax.set_xticks(x)
    ax.set_xticklabels(cats, rotation=20, ha="right")
    ax.set_xlabel(data.get("x_label", ""))
    ax.set_ylabel(data.get("y_label", ""))
    ax.set_ylim(0, 1.0)  # bar chart MUST start at 0
    ax.grid(True, axis="y", linestyle="--", alpha=0.3)
    return ax


def plot_scatter(ax, data):
    x = np.asarray(data["x"], dtype=float)
    y = np.asarray(data["y"], dtype=float)
    sizes = np.asarray(data.get("sizes", [40] * len(x)), dtype=float)
    ax.scatter(x, y, s=sizes, c=PALETTE_OKABE_ITO["blue"], alpha=0.6,
               edgecolor="black", linewidth=0.3)
    # Optional fit
    if data.get("fit", True):
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)
        x_line = np.linspace(x.min(), x.max(), 100)
        ax.plot(x_line, p(x_line), "--", color=PALETTE_OKABE_ITO["vermilion"],
                linewidth=1.5, label=f"fit: y={z[0]:.2f}x+{z[1]:.2f}")
        ax.legend(loc="upper left")
    ax.set_xlabel(data.get("x_label", ""))
    ax.set_ylabel(data.get("y_label", ""))
    ax.grid(True, linestyle="--", alpha=0.3)
    return ax


def plot_heatmap(ax, data):
    arr = np.asarray(data["values"], dtype=float)
    im = ax.imshow(arr, cmap=data.get("cmap", "Blues"), aspect="auto",
                   vmin=data.get("vmin"), vmax=data.get("vmax"))
    if data.get("row_labels") and data.get("col_labels"):
        ax.set_xticks(np.arange(len(data["col_labels"])))
        ax.set_xticklabels(data["col_labels"], rotation=20, ha="right")
        ax.set_yticks(np.arange(len(data["row_labels"])))
        ax.set_yticklabels(data["row_labels"])
    if data.get("annotate", True):
        from figure_venue import luminance_text_color
        for i in range(arr.shape[0]):
            for j in range(arr.shape[1]):
                # cell color from cmap
                rgba = plt.get_cmap(data.get("cmap", "Blues"))(
                    (arr[i, j] - (data.get("vmin") or arr.min())) /
                    max(1e-9, (data.get("vmax") or arr.max()) - (data.get("vmin") or arr.min()))
                )
                cell_hex = f"#{int(rgba[0]*255):02x}{int(rgba[1]*255):02x}{int(rgba[2]*255):02x}"
                ax.text(j, i, f"{arr[i, j]:.2f}", ha="center", va="center",
                        color=luminance_text_color(cell_hex), fontsize=8)
    cbar = ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.ax.tick_params(labelsize=7)
    return ax


def plot_violin(ax, data):
    arrs = [np.asarray(a, dtype=float) for a in data["arrays"]]
    labels = data.get("labels") or [f"group {i+1}" for i in range(len(arrs))]
    parts = ax.violinplot(arrs, positions=range(len(arrs)),
                          showmeans=True, showmedians=True, widths=0.7)
    for pc in parts["bodies"]:
        pc.set_facecolor(PALETTE_OKABE_ITO["blue"])
        pc.set_alpha(0.6)
        pc.set_edgecolor("black")
        pc.set_linewidth(0.5)
    ax.set_xticks(range(len(arrs)))
    ax.set_xticklabels(labels)
    ax.set_ylabel(data.get("y_label", ""))
    ax.grid(True, axis="y", linestyle="--", alpha=0.3)
    return ax


PLOTTERS = {
    "line": plot_line,
    "bar": plot_bar,
    "scatter": plot_scatter,
    "heatmap": plot_heatmap,
    "violin": plot_violin,
}


# ============================================================================
# Demo data (so the CLI works without --data-csv too)
# ============================================================================

def demo_data(plot_type: str, seed: int = 42) -> dict:
    np.random.seed(seed)
    if plot_type == "line":
        x = np.linspace(0, 50, 50)
        return {
            "x": x.tolist(),
            "ys": [
                (0.55 + 0.30 * (1 - np.exp(-x / 12)) + np.random.normal(0, 0.008, 50)).tolist(),
                (0.50 + 0.35 * (1 - np.exp(-x / 16)) + np.random.normal(0, 0.008, 50)).tolist(),
                (0.45 + 0.45 * (1 - np.exp(-x / 14)) + np.random.normal(0, 0.005, 50)).tolist(),
            ],
            "yerrs": [None, None, None],
            "labels": ["ResNet-50", "ViT-B/16", "Ours"],
            "x_label": "Epoch",
            "y_label": "Top-1 Accuracy",
        }
    if plot_type == "bar":
        return {
            "categories": ["Baseline", "+ A", "+ A + B", "+ A + B + C", "Ours"],
            "values": [0.752, 0.781, 0.804, 0.827, 0.843],
            "errors": [0.005, 0.005, 0.005, 0.005, 0.005],
            "x_label": "Configuration",
            "y_label": "Accuracy",
        }
    if plot_type == "scatter":
        x = np.random.randn(50) * 2 + 5
        return {
            "x": x.tolist(),
            "y": (x * 0.5 + np.random.randn(50) * 0.8 + 3).tolist(),
            "sizes": np.random.uniform(20, 200, 50).tolist(),
            "x_label": "Variable X",
            "y_label": "Variable Y",
            "fit": True,
        }
    if plot_type == "heatmap":
        methods = ["Ours", "Method A", "Method B", "Method C", "Method D"]
        tasks = ["Task 1", "Task 2", "Task 3", "Task 4", "Task 5", "Task 6"]
        data = np.random.uniform(0.6, 0.95, (len(tasks), len(methods)))
        data[:, 0] += 0.05
        return {
            "values": data.tolist(),
            "row_labels": tasks,
            "col_labels": methods,
            "vmin": 0.5, "vmax": 1.0, "cmap": "Blues",
            "annotate": True,
        }
    if plot_type == "violin":
        return {
            "arrays": [
                np.random.normal(0, 0.5, 50).tolist(),
                np.random.normal(1, 0.7, 50).tolist(),
                np.random.normal(2, 0.9, 50).tolist(),
                np.random.normal(3, 1.1, 50).tolist(),
            ],
            "labels": ["Group A", "Group B", "Group C", "Group D"],
            "y_label": "Score",
        }
    raise ValueError(f"Unknown demo plot type: {plot_type}")


# ============================================================================
# CSV loader
# ============================================================================

def load_csv(path: str, plot_type: str) -> dict:
    """Load CSV with --col-x / --col-y / --col-err hints and convert to
    plot-type-specific data dict."""
    rows = []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append(r)
    if not rows:
        raise SystemExit(f"Empty CSV: {path}")

    def col(name):
        return [r[name] for r in rows]

    def colf(name):
        return [float(x) for x in col(name)]

    if plot_type == "line":
        return {
            "x": colf("x"),
            "ys": [colf("y")],
            "labels": [rows[0].get("label", "series 1")],
            "x_label": rows[0].get("x_label", ""),
            "y_label": rows[0].get("y_label", ""),
        }
    if plot_type == "bar":
        return {
            "categories": col("category") if "category" in rows[0] else col("x"),
            "values": colf("y"),
            "errors": colf("err") if "err" in rows[0] else None,
            "x_label": rows[0].get("x_label", ""),
            "y_label": rows[0].get("y_label", ""),
        }
    if plot_type == "scatter":
        return {
            "x": colf("x"),
            "y": colf("y"),
            "sizes": colf("size") if "size" in rows[0] else None,
            "x_label": rows[0].get("x_label", ""),
            "y_label": rows[0].get("y_label", ""),
            "fit": True,
        }
    raise SystemExit(f"CSV loading not implemented for plot type: {plot_type}")


# ============================================================================
# CLI
# ============================================================================

def _parse_floats(s: str):
    return [float(x.strip()) for x in s.split(",") if x.strip()]


def build_cli_parser():
    p = argparse.ArgumentParser(
        description="Generate publication-grade matplotlib figure. Backend: Python only.",
    )
    sub = p.add_subparsers(dest="command", required=True)

    # Direct: python plot_mpl.py line --x "..." --y "..." --venue nature
    def add_common(sp, plot_type):
        sp.add_argument("--data-csv", help="path to CSV (overrides --x/--y)")
        sp.add_argument("--venue", default="neurips", choices=sorted(VENUE_STYLES.keys()))
        sp.add_argument("--out", required=True, help="output file (.svg / .pdf / .png)")
        sp.add_argument("--title", default=None)

    # line
    sp = sub.add_parser("line", help="line plot")
    add_common(sp, "line")
    sp.add_argument("--x", help="comma-separated x values")
    sp.add_argument("--y", action="append", help="comma-separated y values (repeat for multiple series)")
    sp.add_argument("--yerr", action="append", help="comma-separated yerr values")
    sp.add_argument("--label", action="append", help="series label (repeat for each series)")
    sp.add_argument("--x-label", dest="x_label", default="")
    sp.add_argument("--y-label", dest="y_label", default="")

    # bar
    sp = sub.add_parser("bar", help="bar plot")
    add_common(sp, "bar")
    sp.add_argument("--categories", help="comma-separated category names")
    sp.add_argument("--values", help="comma-separated bar values")
    sp.add_argument("--errors", help="comma-separated bar errors (optional)")
    sp.add_argument("--x-label", dest="x_label", default="")
    sp.add_argument("--y-label", dest="y_label", default="")

    # scatter
    sp = sub.add_parser("scatter", help="scatter plot")
    add_common(sp, "scatter")
    sp.add_argument("--x", help="comma-separated x values")
    sp.add_argument("--y", help="comma-separated y values")
    sp.add_argument("--x-label", dest="x_label", default="")
    sp.add_argument("--y-label", dest="y_label", default="")
    sp.add_argument("--no-fit", dest="fit", action="store_false")

    # heatmap
    sp = sub.add_parser("heatmap", help="heatmap")
    add_common(sp, "heatmap")
    sp.add_argument("--matrix-json", help="JSON file with 2D array of values")
    sp.add_argument("--row-labels", help="comma-separated row labels")
    sp.add_argument("--col-labels", help="comma-separated col labels")
    sp.add_argument("--cmap", default="Blues")
    sp.add_argument("--vmin", type=float, default=None)
    sp.add_argument("--vmax", type=float, default=None)

    # violin
    sp = sub.add_parser("violin", help="violin plot")
    add_common(sp, "violin")
    sp.add_argument("--arrays-json", help="JSON file with list of arrays")
    sp.add_argument("--labels", help="comma-separated group labels")
    sp.add_argument("--y-label", dest="y_label", default="")

    # demo: just run with mock data
    sp = sub.add_parser("demo", help="run a built-in demo")
    sp.add_argument("type", choices=sorted(PLOTTERS.keys()))
    sp.add_argument("--venue", default="neurips", choices=sorted(VENUE_STYLES.keys()))
    sp.add_argument("--out", required=True)
    sp.add_argument("--seed", type=int, default=42)

    return p


def main():
    args = build_cli_parser().parse_args()

    # DEMO shortcut
    if args.command == "demo":
        data = demo_data(args.type, seed=args.seed)
        plot_one(args.type, data, args.venue, args.out, title=None)
        return

    venue = args.venue
    if args.command == "line":
        if args.data_csv:
            data = load_csv(args.data_csv, "line")
        else:
            if not args.x or not args.y:
                raise SystemExit("line: --x and --y required (or use --data-csv)")
            data = {
                "x": _parse_floats(args.x),
                "ys": [_parse_floats(y) for y in args.y],
                "yerrs": [_parse_floats(e) for e in (args.yerr or [])] or None,
                "labels": args.label or None,
                "x_label": args.x_label,
                "y_label": args.y_label,
            }
        plot_one("line", data, venue, args.out, title=getattr(args, "title", None))
    elif args.command == "bar":
        if args.data_csv:
            data = load_csv(args.data_csv, "bar")
        else:
            if not args.categories or not args.values:
                raise SystemExit("bar: --categories and --values required (or --data-csv)")
            data = {
                "categories": [c.strip() for c in args.categories.split(",")],
                "values": _parse_floats(args.values),
                "errors": _parse_floats(args.errors) if args.errors else None,
                "x_label": args.x_label,
                "y_label": args.y_label,
            }
        plot_one("bar", data, venue, args.out, title=getattr(args, "title", None))
    elif args.command == "scatter":
        if args.data_csv:
            data = load_csv(args.data_csv, "scatter")
        else:
            if not args.x or not args.y:
                raise SystemExit("scatter: --x and --y required (or --data-csv)")
            data = {
                "x": _parse_floats(args.x),
                "y": _parse_floats(args.y),
                "sizes": None,
                "x_label": args.x_label,
                "y_label": args.y_label,
                "fit": args.fit,
            }
        plot_one("scatter", data, venue, args.out, title=getattr(args, "title", None))
    elif args.command == "heatmap":
        if args.matrix_json:
            with open(args.matrix_json, encoding="utf-8") as f:
                data = {"values": json.load(f)}
        else:
            raise SystemExit("heatmap: --matrix-json required")
        if args.row_labels:
            data["row_labels"] = [x.strip() for x in args.row_labels.split(",")]
        if args.col_labels:
            data["col_labels"] = [x.strip() for x in args.col_labels.split(",")]
        data["cmap"] = args.cmap
        data["vmin"] = args.vmin
        data["vmax"] = args.vmax
        data["annotate"] = True
        plot_one("heatmap", data, venue, args.out, title=getattr(args, "title", None))
    elif args.command == "violin":
        if args.arrays_json:
            with open(args.arrays_json, encoding="utf-8") as f:
                data = {"arrays": json.load(f)}
        else:
            raise SystemExit("violin: --arrays-json required")
        if args.labels:
            data["labels"] = [x.strip() for x in args.labels.split(",")]
        data["y_label"] = args.y_label
        plot_one("violin", data, venue, args.out, title=getattr(args, "title", None))


def plot_one(plot_type: str, data: dict, venue: str, out_path: str, title: str | None = None):
    apply_venue(venue=venue, backend="python")
    fig, ax = plt.subplots()
    PLOTTERS[plot_type](ax, data)
    if title:
        ax.set_title(title)
    fig.tight_layout(pad=2)
    save_figure(fig, out_path, close=False)
    # Also save PNG preview
    png_path = str(Path(out_path).with_suffix(".png"))
    save_figure(fig, png_path, close=True)
    print(f"Saved: {out_path} (+ {png_path})")
    print(f"Venue: {venue}")


if __name__ == "__main__":
    main()

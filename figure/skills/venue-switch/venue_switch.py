"""
venue_switch.py — Programmatically switch a figure between 4 academic venues.

Mirrors the README of the venue-switch sub-skill. Use this when you have an
existing matplotlib script and want to reconfigure it for a different venue,
or when you want to *guarantee* the venue-style block is identical to the
paper-suite rule doc (no hand-editing rcParams).

Usage:
    from venue_switch import reconfigure_figure

    reconfigure_figure("neurips")       # apply 01-neurips-cvpr.md style
    reconfigure_figure("nature")        # apply 02-nature.md style
    reconfigure_figure("nature_nmi")    # apply NMI pastel multi-panel style
    reconfigure_figure("ieee_tpami")    # apply 03-ieee-tpami.md style
    reconfigure_figure("cs_top")        # single column Kaiming style

CLI:
    python venue_switch.py neurips out.pdf
    python venue_switch.py nature_nmi --print   # print rcParams dict, no render

This module defers the actual rcParams to figure_venue (single source of truth).
"""
import sys
from pathlib import Path

# Make figure_venue importable
_SKILLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_SKILLS / "plot-mpl"))

from figure_venue import apply_venue, save_figure, VENUE_STYLES, PALETTE_FOR_VENUE  # noqa: E402

import matplotlib.pyplot as plt


def reconfigure_figure(venue: str, backend: str = "python") -> dict:
    """Apply venue style. Returns the applied rcParams dict for inspection.
    Equivalent to figure_venue.apply_venue(venue, backend)."""
    return apply_venue(venue=venue, backend=backend)


def list_venues() -> list[str]:
    return sorted(VENUE_STYLES.keys())


def describe_venue(venue: str) -> dict:
    """Return a {name, palette, key_rcparams} description for the venue."""
    if venue not in VENUE_STYLES:
        raise SystemExit(f"Unknown venue: {venue!r}. Use one of: {list_venues()}")
    return {
        "venue": venue,
        "palette": PALETTE_FOR_VENUE[venue],
        "key_rcparams": VENUE_STYLES[venue],
    }


# Demo: render a simple line plot in each venue to /tmp/venue_switch_*.svg
def render_demo(out_dir: str = "."):
    """Render the same demo data with each venue style. Useful for visual diff."""
    import numpy as np
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    np.random.seed(42)
    x = np.linspace(0, 50, 50)
    y = 0.5 + 0.45 * (1 - np.exp(-x / 14)) + np.random.normal(0, 0.005, 50)

    for venue in list_venues():
        apply_venue(venue=venue, backend="python")
        fig, ax = plt.subplots()
        ax.plot(x, y, color="#D55E00", linewidth=1.5)
        ax.set_xlabel("Epoch")
        ax.set_ylabel("Accuracy")
        ax.set_title(f"venue = {venue}", fontsize=12)
        ax.grid(True, linestyle="--", alpha=0.3)
        fig.tight_layout(pad=2)
        save_figure(fig, out / f"venue_switch_{venue}.svg", close=False)
        save_figure(fig, out / f"venue_switch_{venue}.png", close=True)
        print(f"  + {venue}: {out / f'venue_switch_{venue}.svg'}")


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Reconfigure a matplotlib figure for a target venue.")
    ap.add_argument("venue", nargs="?", help="venue name (see list_venues())")
    ap.add_argument("out", nargs="?", help="output file (.svg / .pdf / .png) for the demo")
    ap.add_argument("--print", dest="print_only", action="store_true",
                    help="print rcParams dict for the venue, don't render")
    ap.add_argument("--list", action="store_true", help="list supported venues")
    args = ap.parse_args()

    if args.list:
        for v in list_venues():
            desc = describe_venue(v)
            print(f"  {v:14s}  palette={len(desc['palette'])} colors  "
                  f"figsize={desc['key_rcparams'].get('figure.figsize')}")
        return

    if args.print_only:
        if not args.venue:
            raise SystemExit("--print requires a venue name")
        import json
        print(json.dumps(reconfigure_figure(args.venue), indent=2))
        return

    if not args.venue or not args.out:
        ap.print_help()
        return

    # Render a single demo with the requested venue
    apply_venue(venue=args.venue, backend="python")
    import numpy as np
    np.random.seed(42)
    x = np.linspace(0, 50, 50)
    y = 0.5 + 0.45 * (1 - np.exp(-x / 14)) + np.random.normal(0, 0.005, 50)
    fig, ax = plt.subplots()
    ax.plot(x, y, color="#D55E00", linewidth=1.5)
    ax.set_xlabel("Epoch")
    ax.set_ylabel("Accuracy")
    ax.grid(True, linestyle="--", alpha=0.3)
    fig.tight_layout(pad=2)
    save_figure(fig, args.out, close=False)
    png = str(Path(args.out).with_suffix(".png"))
    save_figure(fig, png, close=True)
    print(f"Saved: {args.out} (+ {png})  venue={args.venue}")


if __name__ == "__main__":
    main()

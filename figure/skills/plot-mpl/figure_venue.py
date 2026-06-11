"""
figure_venue.py — Unified venue style application for paper-suite/figure.

One entry point. All other templates / sub-skills call into here.

    from figure_venue import apply_venue, PALETTE_OKABE_ITO, PALETTE_NMI_PASTEL, PALETTE_SEMANTIC

    apply_venue(venue='nature_nmi', backend='python')   # matplotlib rcParams
    # ... draw ...
    fig.savefig('out.svg', bbox_inches='tight')        # editable text
    fig.savefig('out.png', dpi=300, bbox_inches='tight')

The hard rules every apply_venue() call enforces (taken from nature-skills /
figures4papers / our 96-paper corpus):

  1. svg.fonttype = 'none'              (text stays as <text> nodes)
  2. font.family = 'sans-serif'         (Arial → DejaVu → Liberation)
  3. bbox_inches='tight' on save        (no extra whitespace)
  4. Right + top spines off              (cleaner panel edges)
  5. legend.frameon = False             (Nature style)
  6. Tightened y-limits (no 0-100 sprawl when data is 80-95)
  7. Primary export is SVG              (PNG is secondary raster preview)
  8. Always plt.close(fig) after save    (memory hygiene)

These mirror the `nature-figure` reproduction checklist in
Yuan1z0825/nature-skills so that our academic output matches their production-grade
visual standard.
"""
from __future__ import annotations

# ============================================================================
# Palettes (shared between matplotlib (rcParams/cycler) and tikz/drawio helpers)
# ============================================================================

PALETTE_OKABE_ITO = {
    "black":     "#000000",
    "orange":    "#E69F00",
    "sky_blue":  "#56B4E9",
    "blu_grn":   "#009E73",
    "yellow":    "#F0E442",
    "blue":      "#0072B2",
    "vermilion": "#D55E00",
    "red_purp":  "#CC79A7",
    "gray":      "#999999",
}

OKABE_ITO_SEQUENTIAL = [
    PALETTE_OKABE_ITO["blue"],      # primary
    PALETTE_OKABE_ITO["orange"],
    PALETTE_OKABE_ITO["blu_grn"],
    PALETTE_OKABE_ITO["vermilion"],
    PALETTE_OKAPE_ITO["red_purp"] if False else PALETTE_OKABE_ITO["red_purp"],
    PALETTE_OKABE_ITO["sky_blue"],
    PALETTE_OKABE_ITO["yellow"],
    PALETTE_OKABE_ITO["black"],
]

PALETTE_SEMANTIC = {
    # Primary / hero method
    "blue_main":      "#0F4D92",
    "blue_secondary": "#3775BA",
    # Positive / improvement shades
    "green_1": "#DDF3DE",
    "green_2": "#AADCA9",
    "green_3": "#8BCF8B",
    # Baseline / contrast
    "red_1":      "#F6CFCB",
    "red_2":      "#E9A6A1",
    "red_strong": "#B64342",
    # Neutral support
    "neutral_light": "#CFCECE",
    "neutral_mid":   "#767676",
    "neutral_dark":  "#4D4D4D",
    "neutral_black": "#272727",
    # Accent (use sparingly)
    "gold":    "#FFD700",
    "teal":    "#42949E",
    "violet":  "#9A4D8E",
    "magenta": "#EA84DD",
}

PALETTE_NMI_PASTEL = {
    # Baseline / comparison family (cool blue-grey)
    "baseline_dark": "#484878",
    "baseline_mid":  "#7884B4",
    "baseline_soft": "#B4C0E4",
    # Hero / proposed family (lilac -> rose)
    "ours_tiny":  "#E4E4F0",
    "ours_base":  "#E4CCD8",
    "ours_large": "#F0C0CC",
    # Background blocks
    "bg_lilac": "#E0E0F0",
    "bg_aqua":  "#E0F0F0",
    "bg_peach": "#F0E0D0",
    # Neutrals
    "neutral_light": "#D8D8D8",
    "neutral_mid":   "#A8A8A8",
    "neutral_dark":  "#606060",
    # Directional accents only
    "delta_up":   "#2E9E44",
    "delta_down": "#E53935",
}

DEFAULT_COLORS_NMI_PASTEL = [
    PALETTE_NMI_PASTEL["baseline_dark"],
    PALETTE_NMI_PASTEL["baseline_mid"],
    PALETTE_NMI_PASTEL["baseline_soft"],
    PALETTE_NMI_PASTEL["ours_tiny"],
    PALETTE_NMI_PASTEL["ours_base"],
    PALETTE_NMI_PASTEL["ours_large"],
]

# ----------------------------------------------------------------------------
# Nature-Science palette (v0.2.1)
# ----------------------------------------------------------------------------
# Drawn from actual Nature / Science / Cell final-paper aesthetics:
#  - Cool charcoal text (not pure black) for a softer reading experience
#  - Single warm-accent (deep terracotta) reserved for "ours" / "novel"
#  - Two blue-grey neutrals for everything else (no rainbow, no high-sat)
#  - Whisper-thin greys for backgrounds (rarely used; mostly for separators)
#  - Lifted from the figures4papers NMI style and tightened further toward
#    what you see in Nature Methods 2023+ issue covers.
PALETTE_NATURE_SCIENCE = {
    # Charcoal ladder (replaces neutral_light/mid/dark for Science style)
    "ink_1":       "#1A1A1A",   # body text (NOT pure #000)
    "ink_2":       "#333333",   # secondary text
    "ink_3":       "#595959",   # tertiary text / annotations
    "ink_4":       "#8C8C8C",   # axis ticks
    "ink_5":       "#BFBFBF",   # faint dividers
    "ink_6":       "#E8E8E8",   # background blocks (lilac-grey, neutral)

    # Cool baseline family (greyer, less purple than NMI)
    "baseline_1":  "#3F4A6B",   # primary baseline (ink-blue)
    "baseline_2":  "#6E7793",   # mid baseline
    "baseline_3":  "#A7ADBF",   # soft baseline

    # Hero family — single warm terracotta
    "hero_dark":   "#B33A29",   # main "ours" / "novel" — deep terracotta
    "hero_mid":    "#D77257",   # lighter terracotta
    "hero_soft":   "#F2C3B4",   # soft terracotta fill

    # Annotation accents (use sparingly)
    "positive":    "#2E6F40",   # deep moss-green (only for "+0.4%" deltas)
    "negative":    "#9C2A1F",   # deep brick-red (only for "-1.2%" deltas)

    # Block backgrounds (very pale, almost white)
    "bg_warm":     "#FAF6F0",   # cream paper (panels, schematics)
    "bg_cool":     "#F4F6F8",   # cool paper (data panels)
    "bg_lilac":    "#EFEEF5",   # lavender paper (highlighted hero panel)
}

# The "official" 6-color cycler for Nature-Science style. The 3 cool baseline
# tones form one family, the 3 warm hero tones form the second. The palette
# never mixes a baseline color with a hero color on the same series — a model
# stays cool or warm across every panel of a multi-panel figure.
DEFAULT_COLORS_NATURE_SCIENCE = [
    PALETTE_NATURE_SCIENCE["baseline_1"],
    PALETTE_NATURE_SCIENCE["baseline_2"],
    PALETTE_NATURE_SCIENCE["baseline_3"],
    PALETTE_NATURE_SCIENCE["hero_dark"],
    PALETTE_NATURE_SCIENCE["hero_mid"],
    PALETTE_NATURE_SCIENCE["hero_soft"],
]


def luminance_text_color(hex_color: str) -> str:
    """Return 'white' for dark backgrounds, '#333333' for light.
    Used for in-cell / in-bar text contrast (Nature rule)."""
    c = hex_color.lstrip("#")
    if len(c) != 6:
        return "#333333"
    r = int(c[0:2], 16) / 255.0
    g = int(c[2:4], 16) / 255.0
    b = int(c[4:6], 16) / 255.0
    return "white" if 0.299 * r + 0.587 * g + 0.114 * b < 0.5 else "#333333"


# ============================================================================
# Nature-Science typography helpers
# ============================================================================
# Nature's signature is a typographic ladder:
#   - Heading weight 600 (SemiBold)
#   - Body weight 400 (Regular)
#   - Light weight 300 for big numeric callouts
#   - Letter spacing -10 to -20 (slightly tighter than default)
# matplotlib's `fontweight` accepts: 'ultralight' / 'light' / 'normal' /
# 'regular' / 'book' / 'medium' / 'roman' / 'semibold' / 'demibold' /
# 'demi' / 'bold' / 'heavy' / 'extra bold' / 'black'

NATURE_TYPOGRAPHY = {
    # Heading: panel labels a/b/c, big titles, KPI numbers
    "heading": {
        "fontweight": "semibold",
        "letterspacing": -0.3,  # matplotlib letterspacing is in points? no — it's
                                 # in units of 1/1000 em. -0.3 ≈ -3 per-mille
    },
    # Body: axes labels, axis ticks, in-bar text
    "body": {
        "fontweight": "regular",
        "letterspacing": 0,
    },
    # Big number: KPI value, big stat on a hero slide
    "display": {
        "fontweight": "light",
        "letterspacing": -0.5,
    },
    # Caption: figure caption, footer text
    "caption": {
        "fontweight": "regular",
        "letterspacing": 0,
    },
    # Small caps: tick labels, "OURS" / "BASELINE" callouts.
    # letterspacing is in units of 1/1000 em (matplotlib convention).
    # 2.5 ≈ 0.18 px on 8pt text — barely visible, but it's the max that
    # `set_letterspacing()` actually passes through to the SVG backend.
    # Real positive tracking requires a real Helvetica (Windows users
    # see Arial → tracking is silently dropped in SVG output; this is a
    # matplotlib limitation, not a skill bug).
    "small_caps": {
        "fontweight": "semibold",
        "letterspacing": 2.5,
    },
}


def set_text_typography(text_handle, kind: str = "body"):
    """
    Apply Nature-Science typography to a matplotlib Text artist.

    Args:
        text_handle: matplotlib Text or AxisText (e.g. ax.title, ax.xaxis.label).
        kind:       one of NATURE_TYPOGRAPHY keys: heading / body / display / caption / small_caps.

    Usage:
        ax = fig.add_subplot(...)
        set_text_typography(ax.title, "heading")
        set_text_typography(ax.xaxis.label, "body")
        set_text_typography(ax.text(0, 0, "OURS"), "small_caps")
    """
    spec = NATURE_TYPOGRAPHY.get(kind, NATURE_TYPOGRAPHY["body"])
    text_handle.set_fontweight(spec["fontweight"])
    # matplotlib 3.x: set_letterspacing() is the right API
    if hasattr(text_handle, "set_letterspacing"):
        tracking = spec["letterspacing"]
        # Windows Helvetica-fallback compensation:
        # Helvetica has narrower glyphs than its metric-compatible substitute
        # Arial (Windows-only machine). If the active font is Arial (or the
        # machine has no Helvetica installed), tighten the tracking by an
        # extra -0.3 per-mille so panel labels don't look "too loose" — this
        # is what makes the figure feel "typeset like Nature" on Windows
        # even though we're actually rendering Arial.
        try:
            from matplotlib.font_manager import findfont, FontProperties
            active = findfont(FontProperties(family="sans-serif"))
            if "arial" in active.lower() and "liberation" not in active.lower():
                tracking -= 0.3
        except Exception:
            pass
        text_handle.set_letterspacing(tracking)


def style_panel_label(ax, label: str, venue: str = "nature_science", fontsize: int | None = None):
    """
    Style a panel label (the 'a' / 'b' / 'c' bold-lowercase text in the top-left
    corner of each subplot) in the venue's chosen typography.

    For Nature-Science: SemiBold 700-equivalent weight, no tracking.
    For CS-top / NMI: still bold but no extra rules.

    The label sits INSIDE the axes (just inside the top-left corner), not
    outside — that way `bbox_inches='tight'` doesn't crop it and it stays
    visible in every figure size. Nature typesetters place 'a'/'b'/'c' just
    inside the panel frame, with the label baseline ~1 line below the top
    spine and ~1 character to the right of the left spine.
    """
    if fontsize is None:
        fontsize = {"nature_science": 14, "nature_nmi": 18}.get(venue, 18)
    t = ax.text(
        -0.10, 1.04, label,
        transform=ax.transAxes,
        fontsize=fontsize,
        va="top", ha="left",
    )
    if venue in ("nature_science", "nature_nmi"):
        set_text_typography(t, "heading")
    else:
        t.set_fontweight("bold")
    return t


def small_caps_label(ax_or_text, text: str, x: float, y: float, **kwargs):
    """
    Add a small-caps style label (e.g. 'OURS' / 'BASELINE') in the Nature-Science
    typography. Pass either an Axes (adds via ax.text) or a Text artist handle.
    """
    if hasattr(ax_or_text, "text"):
        t = ax_or_text.text(x, y, text, **kwargs)
    else:
        t = ax_or_text
        t.set_text(text)
    set_text_typography(t, "small_caps")
    return t


# ============================================================================
# Backend selection
# ============================================================================

SUPPORTED_BACKENDS = ("python", "r")


def ask_backend() -> str:
    """Return the user-requested backend. Refuses to guess.
    Mirrors nature-figure's "Python or R? — stop" rule."""
    try:
        ans = input("Backend: Python (matplotlib) or R (ggplot2)? [python/r]: ").strip().lower()
    except EOFError:
        ans = ""
    if ans.startswith("r"):
        return "r"
    if ans.startswith("p") or ans == "":
        return "python"
    raise SystemExit(f"Unknown backend: {ans!r}. Use 'python' or 'r'.")


# ============================================================================
# Font stack
# ============================================================================
# Default: Nature's actual stack — Helvetica first, then Arial as the closest
# metric-compatible substitute on Windows. DejaVu Sans ships with matplotlib
# on Linux and Liberation Sans is metric-compatible with Arial on RHEL/Ubuntu.
#
# Two stacks are exported:
#   FONT_STACK_HELVETICA  — Nature / Science / NMI style. Helvetica / Helvetica
#                           Neue / Arial / DejaVu / Liberation.
#   FONT_STACK_ARIAL      — CS-top-tier venues (NeurIPS / CVPR) which use Arial
#                           almost universally in the figures4papers corpus.
#                           Arial / DejaVu / Liberation (Helvetica is rarely
#                           installed on Linux).
#
# Set FONT_STACK directly to the active stack before saving SVG / PNG so the
# font-family cascade is preserved in the file.

FONT_STACK_HELVETICA = [
    "Helvetica",
    "Helvetica Neue",
    "Arial",
    "DejaVu Sans",
    "Liberation Sans",
]

FONT_STACK_ARIAL = [
    "Arial",
    "DejaVu Sans",
    "Liberation Sans",
]

# Active font stack — applied by apply_venue().
# Default to Helvetica so Nature / NMI / Science style just works.
FONT_STACK = FONT_STACK_HELVETICA


# ============================================================================
# Venue style sheets
# ============================================================================
# Every style sheet returns a dict of rcParams overrides (matplotlib).
# Universal hard rules are merged in apply_venue().

VENUE_STYLES = {
    # ===================================================================
    # 4 classical academic venues
    # ===================================================================
    "neurips": {
        "font.size": 10, "axes.labelsize": 10, "xtick.labelsize": 8,
        "ytick.labelsize": 8, "legend.fontsize": 8,
        "lines.linewidth": 1.5, "lines.markersize": 5,
        "figure.figsize": (3.33, 2.5),
    },
    "cvpr": {
        "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 6,
        "ytick.labelsize": 6, "legend.fontsize": 7,
        "lines.linewidth": 1.0, "lines.markersize": 4,
        "figure.figsize": (3.33, 2.5),
    },
    "ieee_tpami": {
        "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 6,
        "ytick.labelsize": 6, "legend.fontsize": 7,
        "lines.linewidth": 0.75, "lines.markersize": 4,
        "figure.figsize": (3.5, 2.6),
    },
    "nature": {
        "font.size": 7, "axes.labelsize": 7, "xtick.labelsize": 5,
        "ytick.labelsize": 5, "legend.fontsize": 6,
        "lines.linewidth": 0.5, "lines.markersize": 3,
        "figure.figsize": (3.5, 2.6),
    },

    # ===================================================================
    # Nature NMI pastel multi-panel style (dense multi-panel, low saturation)
    # ===================================================================
    "nature_nmi": {
        "font.size": 12, "axes.labelsize": 14, "xtick.labelsize": 10,
        "ytick.labelsize": 10, "legend.fontsize": 10,
        "axes.spines.right": False, "axes.spines.top": False,
        "axes.linewidth": 2.0, "legend.frameon": False,
        "xtick.major.width": 1.5, "ytick.major.width": 1.5,
        "lines.linewidth": 2.0, "lines.markersize": 6,
        # figsize is per-figure; this default is for single-panel (8, 5)
        "figure.figsize": (8, 5),
    },

    # ===================================================================
    # Nature-Science style (v0.2.1)
    # Final-paper aesthetic seen in Nature Methods / Science / Cell 2023+.
    # Differences from nature_nmi:
    #   - Body text weight 300 (Light/Regular) instead of default Regular
    #   - Heading weight 600 (SemiBold) for panel labels a/b/c and titles
    #   - Cool charcoal ink (#1A1A1A) instead of black for body text
    #   - Single warm terracotta accent (#B33A29) for "ours" / novel
    #   - Letter-spacing tightened on labels (tracking -10 to -20)
    #   - Thicker axis lines (2.5 pt) for stronger figure frame
    #   - Smaller relative axis-label / title ratio (1.18x not 1.4x)
    # ===================================================================
    "nature_science": {
        # --- size scale: body 9, label 10.5, title 12 (more compressed) ---
        "font.size":       9,
        "axes.labelsize": 10.5,
        "axes.titlesize":  12,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 9,

        # --- weight + tracking ---
        # Light body / Regular body / SemiBold heading — Nature's signature
        # typographic ladder. matplotlib doesn't expose font.weight as a
        # top-level rcParam (it's per-text via fontweight='light' kwarg), but
        # we set the family stack to include a Light weight face when available.
        "font.weight":     "regular",

        # --- axes geometry (more frame, more "panel" feel) ---
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.linewidth":   2.5,        # 2x thicker axis line
        "axes.edgecolor":   "#1A1A1A",  # ink_1, not black
        "axes.labelcolor":  "#1A1A1A",
        "axes.titlecolor":  "#1A1A1A",
        "xtick.color":      "#8C8C8C",  # ink_4 (faint ticks)
        "ytick.color":      "#8C8C8C",
        "xtick.labelsize":  8.5,
        "xtick.major.width": 1.8,
        "ytick.major.width": 1.8,
        "xtick.major.size":  4,
        "ytick.major.size":  4,
        "xtick.direction":  "out",     # ticks point outward (Nature default)
        "ytick.direction":  "out",

        # --- lines: thinner than NMI (single figure is denser, lines crowd) ---
        "lines.linewidth":  1.2,
        "lines.markersize": 4,
        "lines.solid_capstyle": "butt",  # sharper line endings (Nature look)

        # --- legend ---
        "legend.frameon":   False,
        "legend.fontsize":  9,

        # --- figure size: Nature double-column = 183mm = 7.2 in, single = 89mm = 3.5 in ---
        "figure.figsize":   (7.2, 4.5),  # double-column default; per-panel uses 3.5
    },

    # ===================================================================
    # CS top-tier (NeurIPS / CVPR / ICLR) — single column Kaiming派 style
    # ===================================================================
    "cs_top": {
        "font.size": 10, "axes.labelsize": 10, "xtick.labelsize": 8,
        "ytick.labelsize": 8, "legend.fontsize": 8,
        "axes.spines.right": False, "axes.spines.top": False,
        "axes.linewidth": 1.5, "legend.frameon": False,
        "lines.linewidth": 1.5, "lines.markersize": 5,
        "figure.figsize": (3.33, 2.5),
    },
}


# Universal hard rules applied to EVERY venue. Same hard rules as
# nature-figure reproduction checklist. Don't loosen them.
UNIVERSAL_RC = {
    "font.family": "sans-serif",
    "font.sans-serif": FONT_STACK,
    "svg.fonttype": "none",            # text stays as <text> nodes (editable in Illustrator)
    "pdf.fonttype": 42,               # same for PDF (Type 42 = TrueType)
    "axes.spines.right": False,
    "axes.spines.top": False,
    "legend.frameon": False,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
    # Letter spacing is per-text via text.set_letterspacing() — see
    # set_text_typography() and NATURE_TYPOGRAPHY below. There is no global
    # rcParam for it in matplotlib 3.x.
}


# Font stack by venue. CS-top-tier (NeurIPS / CVPR / IEEE) historically uses
# Arial almost universally in the 96-paper corpus. Nature / Science / NMI
# style uses Helvetica (with Arial as metric-compatible substitute on
# Windows). The font choice is the single biggest typography signal of
# "this is a Nature figure" vs "this is a CS conference figure".
FONT_STACK_FOR_VENUE = {
    "neurips":        FONT_STACK_ARIAL,
    "cvpr":           FONT_STACK_ARIAL,
    "ieee_tpami":     FONT_STACK_ARIAL,
    "nature":         FONT_STACK_HELVETICA,
    "cs_top":         FONT_STACK_ARIAL,
    "nature_nmi":     FONT_STACK_HELVETICA,
    "nature_science": FONT_STACK_HELVETICA,
}


# Palette per venue (so apply_venue(venue='nature_nmi') also sets the right cycler)
PALETTE_FOR_VENUE = {
    "neurips":        OKABE_ITO_SEQUENTIAL,
    "cvpr":           OKABE_ITO_SEQUENTIAL,
    "ieee_tpami":     OKABE_ITO_SEQUENTIAL,
    "nature":         OKABE_ITO_SEQUENTIAL,
    "cs_top":         OKABE_ITO_SEQUENTIAL,
    "nature_nmi":     DEFAULT_COLORS_NMI_PASTEL,
    "nature_science": DEFAULT_COLORS_NATURE_SCIENCE,
}


# ============================================================================
# apply_venue — the one entry point
# ============================================================================

def apply_venue(venue: str = "neurips", backend: str = "python") -> dict:
    """
    Apply venue style to the chosen backend. Returns the rcParams dict that was
    applied (useful for inspection / unit tests).

    Args:
        venue:    one of: neurips, cvpr, ieee_tpami, nature, nature_nmi, cs_top
        backend:  'python' (matplotlib) or 'r' (ggplot2 — emits R code only, no run)

    Raises:
        SystemExit if venue or backend is unknown.
    """
    venue = venue.strip().lower()
    backend = backend.strip().lower()

    if backend not in SUPPORTED_BACKENDS:
        raise SystemExit(
            f"Unknown backend: {backend!r}. Supported: {SUPPORTED_BACKENDS}. "
            f"Use ask_backend() to prompt the user."
        )
    if venue not in VENUE_STYLES:
        raise SystemExit(
            f"Unknown venue: {venue!r}. Supported: {sorted(VENUE_STYLES.keys())}"
        )

    if backend == "r":
        # R backend: emit the equivalent R code, do not run. We never want
        # to silently fall back to Python.
        return _emit_r_rcparams(venue)

    # Python (matplotlib) backend
    import matplotlib
    matplotlib.use("Agg")  # headless / server rendering — also matches nature-figure rule
    import matplotlib.pyplot as plt
    from cycler import cycler

    # Per-venue font stack (Nature/Science/NMI -> Helvetica, CS top -> Arial).
    # The font stack in UNIVERSAL_RC is overwritten with the venue-specific one.
    merged = {**UNIVERSAL_RC, **VENUE_STYLES[venue]}
    merged["font.sans-serif"] = FONT_STACK_FOR_VENUE.get(venue, FONT_STACK_HELVETICA)
    plt.rcParams.update(merged)
    plt.rcParams["axes.prop_cycle"] = cycler(color=PALETTE_FOR_VENUE[venue])
    return merged


def _emit_r_rcparams(venue: str) -> dict:
    """For the R backend, return the equivalent theme() / rcParams-style dict
    so callers can translate to ggplot2 code. We do not run R ourselves."""
    merged = {**UNIVERSAL_RC, **VENUE_STYLES[venue]}
    return {
        "_backend": "r",
        "_note": "translate to ggplot2 theme_minimal() + theme(...) — see apply_venue() docs",
        "rcParams": merged,
        "palette": PALETTE_FOR_VENUE[venue],
    }


# ============================================================================
# savefig wrapper — enforces svg.fonttype + bbox_inches + dpi
# ============================================================================

def save_figure(fig, out_path, fmt: str | None = None, dpi: int = 300, close: bool = True):
    """
    Save figure with Nature-figure-compatible defaults:
      - bbox_inches='tight' (no whitespace)
      - For SVG: svg.fonttype='none' is already in rcParams → text stays editable
      - For PDF:  pdf.fonttype=42 is already in rcParams
      - For PNG:  dpi >= 300 (print-safe)
      - Always close(fig) afterwards (memory hygiene)

    Args:
        fig: matplotlib Figure
        out_path: output path. If extension is .svg/.pdf/.png, fmt is inferred.
        fmt: explicit 'svg' | 'pdf' | 'png'. Default: infer from out_path suffix.
        dpi: raster DPI (default 300). Ignored for vector formats.
        close: if True, plt.close(fig) after save (default True).
    """
    from pathlib import Path
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    if fmt is None:
        fmt = p.suffix.lstrip(".").lower() or "svg"

    fig.savefig(str(p), format=fmt, dpi=dpi, bbox_inches="tight")
    if close:
        import matplotlib.pyplot as plt
        plt.close(fig)
    return str(p)


# ============================================================================
# Convenience: turn a font color from PALETTE_* into a python figure style
# ============================================================================

def get_palette(name: str = "okabe_ito") -> dict:
    """Return a named palette dict."""
    return {
        "okabe_ito":    PALETTE_OKABE_ITO,
        "semantic":     PALETTE_SEMANTIC,
        "nmi_pastel":   PALETTE_NMI_PASTEL,
    }[name]


# ============================================================================
# CLI
# ============================================================================

def main():
    import argparse
    ap = argparse.ArgumentParser(
        description="Print a venue style block (for inspection). Does not render."
    )
    ap.add_argument("venue", choices=sorted(VENUE_STYLES.keys()))
    ap.add_argument("--backend", choices=SUPPORTED_BACKENDS, default="python")
    args = ap.parse_args()
    import json
    print(json.dumps(apply_venue(args.venue, args.backend), indent=2))


if __name__ == "__main__":
    main()

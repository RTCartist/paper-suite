#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
fix_figure.py — Apply Nature-style fixes to a matplotlib script.

Reads a .py file, runs lint_figure on it, and applies targeted text-level patches
to the most common issues. Outputs the patched script to <input>_fixed.py.

Fixes applied (P0-only by default, --aggressive enables P1):

  P0-1  Add 3 mandatory rcParams (font.family / sans-serif / svg.fonttype)
        if any are missing.
  P0-2  Bump any font.size / fontsize in [1, 6] to 8 (within venue range).
  P0-3  Add rotation=20 to set_xticklabels if rotation not already set.
  P0-4  Replace bare color names ('red', 'green', etc.) in matplotlib kwargs
        with the Okabe-Ito equivalents.
  P0-5  Add set_ylabel / set_xlabel if missing for any plot.
  P0-6  Add '%' units to y_label if no units present.
  P0-7  Add set_ylim(0, ...) if ax.bar / barh is called without one.
  P0-8  Add bbox_inches='tight' to savefig if not present.
  P0-9  Add plt.close(fig) after savefig if not present.

CLI:
    python fix_figure.py path/to/script.py
    python fix_figure.py path/to/script.py --aggressive   # also P1
    python fix_figure.py path/to/script.py --dry-run      # show diff, don't write
"""
import argparse
import difflib
import re
import sys
from pathlib import Path

# We need to import the lint catalog from lint_figure
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lint_figure  # noqa: E402

# Color replacements come from the shared palette in figure_venue.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "plot-mpl"))
import figure_venue  # noqa: E402
OKABE_ITO = figure_venue.PALETTE_OKABE_ITO

# Color name -> Okabe-Ito hex. We pick the *first* match, so a manual Okabe
# color won't be re-substituted.
COLOR_REPLACEMENTS = {
    # exact (case-insensitive) matplotlib color names
    "red":       OKABE_ITO["vermilion"],
    "green":     OKABE_ITO["blu_grn"],
    "lime":      OKABE_ITO["blu_grn"],
    "yellow":    OKABE_ITO["yellow"],
    "cyan":      OKABE_ITO["sky_blue"],
    "magenta":   OKABE_ITO["red_purp"],
    "purple":    OKABE_ITO["red_purp"],
    "orange":    OKABE_ITO["orange"],
}


# ============================================================================
# Patch helpers
# ============================================================================

def _ensure_universal_rcparams(text: str) -> str:
    """Insert the 3 mandatory Nature rcParams if missing."""
    lines = text.splitlines(keepends=True)
    has_font = "font.family" in text
    has_svg = "svg.fonttype" in text
    has_apply = "apply_venue" in text or "from figure_venue" in text

    if has_apply:
        return text  # user already uses apply_venue(); don't double-add

    insertions = []
    if not has_font:
        insertions.append(
            "plt.rcParams['font.family'] = 'sans-serif'\n"
            "plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']\n"
        )
    if not has_svg:
        insertions.append("plt.rcParams['svg.fonttype'] = 'none'  # editable text in SVG\n")

    if not insertions:
        return text

    # Find first `import matplotlib.pyplot as plt` line
    for i, line in enumerate(lines):
        if re.match(r"^import matplotlib\.pyplot", line):
            insert_idx = i + 1
            # Skip empty lines / comments immediately after
            while insert_idx < len(lines) and lines[insert_idx].strip() == "":
                insert_idx += 1
            block = "".join(insertions)
            return "".join(lines[:insert_idx]) + "\n" + block + "".join(lines[insert_idx:])
    # Fallback: prepend at top
    return "".join(insertions) + "\n" + text


def _bump_small_fonts(text: str) -> str:
    """Bump fontsize=N where 0 < N < 7 to 8."""
    def repl(m):
        size_name = m.group(1)
        n = int(m.group(2))
        if 0 < n < 7:
            return f"{size_name}=8"
        return m.group(0)
    return re.sub(r"(fontsize|font\.size|labelsize)\s*=\s*(\d+)", repl, text)


def _add_rotation_to_xticks(text: str) -> str:
    """If set_xticklabels is called without rotation, append rotation=20."""
    if "set_xticklabels" not in text:
        return text
    # Look for lines that have set_xticklabels but no rotation=
    out_lines = []
    for line in text.splitlines(keepends=True):
        if "set_xticklabels" in line and "rotation" not in line:
            # Insert ", rotation=20, ha='right'" before the closing paren
            line = re.sub(r"\)\s*$", ", rotation=20, ha='right')", line.rstrip()) + "\n"
        out_lines.append(line)
    return "".join(out_lines)


def _replace_color_names(text: str) -> str:
    """In matplotlib kwargs, replace bare color names with Okabe-Ito hex."""
    pat = re.compile(
        r"(\b(?:c|color|facecolor|edgecolor|fc|ec)\s*=\s*['\"])(red|green|lime|yellow|cyan|magenta|purple|orange)(['\"])",
        re.IGNORECASE,
    )
    return pat.sub(
        lambda m: m.group(1) + COLOR_REPLACEMENTS[m.group(2).lower()] + m.group(3),
        text,
    )


def _add_missing_xylabel(text: str) -> str:
    """If a plot is made but no set_xlabel/set_ylabel, add generic ones at the end."""
    has_xlabel = "set_xlabel" in text
    has_ylabel = "set_ylabel" in text
    has_plot = re.search(r"\b(?:plot|bar|scatter|barh|imshow|hist|violinplot)\(", text)
    if not has_plot:
        return text
    block = ""
    if not has_xlabel:
        block += "ax.set_xlabel('x')\n"
    if not has_ylabel:
        block += "ax.set_ylabel('y')\n"
    if not block:
        return text
    # Insert before the first savefig / plt.show / plt.close(fig)
    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if re.search(r"\b(?:savefig|plt\.show|plt\.close)\b", line):
            return "".join(lines[:i]) + block + "".join(lines[i:])
    return text + "\n" + block


def _add_units_to_ylabel(text: str) -> str:
    """If set_ylabel is called with a unit-less string, append '%'."""
    def repl(m):
        label = m.group(1)
        if "%" in label or "(" in label or "[" in label or "/" in label or "log" in label.lower() or "count" in label.lower() or label in ("",):
            return m.group(0)
        return f"set_ylabel('{label} (%)')"
    return re.sub(r"set_ylabel\(\s*['\"]([^'\"]+)['\"]\s*\)", repl, text)


def _enforce_ylim_zero_for_bars(text: str) -> str:
    """If ax.bar is called but no set_ylim(0, ...) is present, add one."""
    if "ax.bar" not in text and "plt.bar" not in text and "bar(" not in text:
        return text
    if "set_ylim" in text:
        return text
    # Insert set_ylim(0, ...) right after the first ax.bar / barh / plt.bar call
    out = []
    inserted = False
    for line in text.splitlines(keepends=True):
        out.append(line)
        if not inserted and re.search(r"\.(?:bar|barh)\(", line) or (not inserted and re.match(r"^plt\.(?:bar|barh)\(", line)):
            out.append("ax.set_ylim(0, max(values) * 1.1 if 'values' in dir() else 1.0)\n")
            inserted = True
    return "".join(out)


def _ensure_tight_bbox(text: str) -> str:
    """Add bbox_inches='tight' to savefig if not present."""
    if "bbox_inches" in text:
        return text
    return re.sub(
        r"savefig\(([^)]*)\)",
        r"savefig(\1, bbox_inches='tight')",
        text,
    )


def _ensure_close_fig(text: str) -> str:
    """Add plt.close(fig) after each savefig if not present."""
    out = []
    for line in text.splitlines(keepends=True):
        out.append(line)
        if "savefig(" in line and "plt.close" not in text:
            out.append("plt.close(fig)\n")
    return "".join(out)


# ============================================================================
# Pipeline
# ============================================================================

# Each (id, fn, severity) — applied in order. P0 patches are always applied.
P0_PATCHES = [
    ("rcparams",      _ensure_universal_rcparams),
    ("font-bump",     _bump_small_fonts),
    ("rotation",      _add_rotation_to_xticks),
    ("color-name",    _replace_color_names),
    ("missing-labels", _add_missing_xylabel),
    ("add-units",     _add_units_to_ylabel),
    ("bar-y0",        _enforce_ylim_zero_for_bars),
    ("tight-bbox",    _ensure_tight_bbox),
    ("close-fig",     _ensure_close_fig),
]

# P1 patches are stylistic; only applied with --aggressive.
P1_PATCHES = [
    # (none yet — the catalog's P1 items are mostly visual judgement)
]


def apply_patches(text: str, aggressive: bool = False) -> tuple[str, list[str]]:
    """Apply P0 (+ P1 if aggressive) patches. Returns (new_text, patch_log)."""
    log = []
    out = text
    for pid, fn in P0_PATCHES:
        new = fn(out)
        if new != out:
            log.append(f"applied {pid}")
            out = new
    if aggressive:
        for pid, fn in P1_PATCHES:
            new = fn(out)
            if new != out:
                log.append(f"applied {pid} (P1)")
                out = new
    return out, log


def main():
    ap = argparse.ArgumentParser(description="Apply Nature-style fixes to a matplotlib script.")
    ap.add_argument("input", help="path to a .py file")
    ap.add_argument("--aggressive", action="store_true", help="also apply P1 patches")
    ap.add_argument("--dry-run", action="store_true", help="print diff, do not write")
    ap.add_argument("--out", help="output path (default: <input>_fixed.py)")
    args = ap.parse_args()

    p = Path(args.input)
    if not p.exists():
        raise SystemExit(f"file not found: {p}")
    text = p.read_text(encoding="utf-8")
    fixed, log = apply_patches(text, aggressive=args.aggressive)
    if not log:
        print("No changes needed.")
        # Still run lint to confirm
        findings = lint_figure.lint(args.input)
        if findings:
            print("Remaining findings:")
            for lv, m in findings:
                print(f"  [{lv}] {m}")
        return

    if args.dry_run:
        print("--- diff ---")
        for line in difflib.unified_diff(
            text.splitlines(keepends=True),
            fixed.splitlines(keepends=True),
            fromfile=str(p),
            tofile="<fixed>",
        ):
            print(line, end="")
        print()
        print("Patches applied:")
        for entry in log:
            print(f"  + {entry}")
    else:
        out_path = Path(args.out or (str(p) + ".fixed.py"))
        out_path.write_text(fixed, encoding="utf-8")
        print(f"Wrote: {out_path}")
        print("Patches applied:")
        for entry in log:
            print(f"  + {entry}")
        # Re-lint
        findings = lint_figure.lint(str(out_path))
        if findings:
            print()
            print("Remaining findings after patch:")
            for lv, m in findings:
                print(f"  [{lv}] {m}")
        else:
            print()
            print("All P0 defects cleared.")


if __name__ == "__main__":
    main()

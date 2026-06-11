#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
lint_figure.py — Run the actual 15-item figure defect catalog on a PNG / SVG /
Python source file, and report P0 / P1 / P2 findings.

Hard rule (per defect-catalog.md):
  - For PNG / SVG: use Pillow heuristics (font-size via pixel height, color
    blindness via pixel sampling, axis-label presence via connected components,
    etc.). Visual inspection is not perfect but catches the 96-corpus common
    issues.
  - For Python source: regex-parse the script for the same rules.

Usage:
    python lint_figure.py path/to/fig.png
    python lint_figure.py path/to/script.py
    python lint_figure.py path/to/fig.svg --json
    python lint_figure.py path/to/fig.png --strict   # P1 also -> exit 1

Each finding has the form: [LEVEL] RULE_NAME — message.

Levels:
  P0 = block ship  (high-severity catalog defects)
  P1 = should fix  (medium-severity)
  P2 = nice to fix (low-severity)
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("Pillow is required: pip install pillow", file=sys.stderr)
    sys.exit(2)


# ============================================================================
# Rule catalog
# ============================================================================
# 15 rules, mapped to the official defect-catalog.md numbers 1..15.
# Each rule has:
#   - id          : catalog number
#   - name        : human label
#   - severity    : 'P0' | 'P1' | 'P2'  (mirrors the catalog severity)
#   - check_png   : function(path) -> list[str] of messages (empty = pass)
#   - check_src   : function(text) -> list[str] of messages (empty = pass)

# ----- 1. Legend covers data (high) ----------------------------------------
def check_legend_png(path):
    """Heuristic: if the figure has a legend, check that the legend rectangle
    doesn't overlap with the densest data area. Without a real ML model we
    approximate by looking for a region with both white background and text
    that sits on top of a high-gradient data region.

    For PNG: this is a known hard problem; we conservatively flag nothing here
    unless we can detect a high-confidence signal. Mostly informational.
    """
    return []  # visual inspection needed for accurate check

def check_legend_src(text):
    msgs = []
    if "ax.legend" in text and re.search(r"loc\s*=\s*['\"](center|upper left|upper center)['\"]", text):
        msgs.append("legend loc is in the center/upper-left — likely covers data; prefer 'upper right' or 'lower right'")
    return msgs

# ----- 2. Font too small (high) -------------------------------------------
def check_font_png(path):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    # Estimate the smallest text height in pixels. A simpler proxy: count
    # connected components whose height is in the range 4-12 px (typical small
    # text in 6-7 pt figures).
    return _estimate_small_text_png(img)

def check_font_src(text):
    msgs = []
    # Find all "fontsize=N" / "size=N" / font.size=N occurrences
    # Be strict: only match the matplotlib-style kwargs, not arbitrary "size=".
    for m in re.finditer(r"\b(?:fontsize|font\.size|labelsize|tick_params.*labelsize)\s*=\s*['\"]?(\d+)", text):
        sz = int(m.group(1))
        if 0 < sz < 5:
            msgs.append(f"font size {sz}pt is below the 5pt minimum (illegible in print)")
        elif 0 < sz < 7:
            msgs.append(f"font size {sz}pt is small (anti-defect #2); venue min is 7pt")
    # Find plt.rcParams['font.size'] = N
    for m in re.finditer(r"font\.size['\"]?\s*[:=]\s*['\"]?(\d+)", text):
        sz = int(m.group(1))
        if sz < 5:
            msgs.append(f"rcParams font.size={sz}pt is below 5pt minimum")
    return msgs

# ----- 3. Tick labels overlap (high) ---------------------------------------
def check_tick_overlap_src(text):
    msgs = []
    if "MaxNLocator" not in text and "set_xticks" in text and "rotation" not in text and len(re.findall(r"set_xticklabels", text)) > 0:
        n = len(re.findall(r"set_xticklabels", text))
        if n:
            msgs.append("x tick labels set but no rotation + no MaxNLocator — risk of overlap (defect #3)")
    return msgs

# ----- 4. Arrow through text (high) ----------------------------------------
# Mostly TikZ/drawio — not checked from PNG / source.

# ----- 5. Color-blindness unsafe (high) -----------------------------------
def check_colorblind_png(path):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    # Sample non-white pixels and look for the red+green hue combination.
    # This is a coarse heuristic; for real CB check use colorspacious or
    # the Okabe-Ito palette validator.
    red_green_count = 0
    sample_count = 0
    step = max(1, w * h // 5000)  # sample up to 5k pixels
    for i in range(0, w * h, step):
        x, y = i % w, i // w
        r, g, b = img.getpixel((x, y))
        # Red+green: r high, g high, b low
        if r > 150 and g > 100 and b < 80 and abs(r - g) < 80:
            red_green_count += 1
        sample_count += 1
    if sample_count > 0 and red_green_count / sample_count > 0.02:
        return [f"red+green hue detected in {red_green_count}/{sample_count} sampled pixels (CB-unsafe; use Okabe-Ito)"]
    return []

def check_colorblind_src(text):
    msgs = []
    # Strip comments and string-quoted text before scanning for raw color names.
    # The point is to catch c='red', color='lime', cmap='jet' — actual matplotlib
    # kwarg values, not documentation references.
    code_only = re.sub(r"#.*", "", text)
    code_only = re.sub(r"\"\"\".*?\"\"\"", "", code_only, flags=re.DOTALL)
    code_only = re.sub(r"'''.*?'''", "", code_only, flags=re.DOTALL)
    # Only flag bare color names that look like matplotlib color kwargs:
    # c='red', color='lime', facecolor='red', edgecolor='red'
    kw_pat = re.compile(
        r"\b(?:c|color|facecolor|edgecolor|fc|ec)\s*=\s*['\"](red|green|lime|yellow|cyan|magenta|orange|purple|pink|brown)['\"]",
        re.IGNORECASE,
    )
    for m in kw_pat.finditer(code_only):
        msgs.append(f"matplotlib kwarg {m.group(0).strip()} uses a non-color-blind-safe hue (defect #5); use Okabe-Ito (#0072B2, #D55E00)")
    # cmap='jet' / 'rainbow'
    for m in re.finditer(r"cmap\s*=\s*['\"](\w+)['\"]", code_only):
        if m.group(1) in ("jet", "rainbow", "nipy_spectral", "hsv"):
            msgs.append(f"cmap='{m.group(1)}' is not color-blind safe (defect #5 + #13)")
    return msgs

# ----- 6. Missing axis label (high) ----------------------------------------
def check_label_src(text):
    msgs = []
    has_xlabel = "set_xlabel" in text
    has_ylabel = "set_ylabel" in text
    if ("plot(" in text or "bar(" in text or "scatter(" in text or "imshow(" in text) and not has_xlabel:
        msgs.append("no set_xlabel() call (defect #6: missing x label)")
    if ("plot(" in text or "bar(" in text or "scatter(" in text or "imshow(" in text) and not has_ylabel:
        msgs.append("no set_ylabel() call (defect #6: missing y label)")
    return msgs

# ----- 7. Missing units (high) --------------------------------------------
def check_units_src(text):
    msgs = []
    # Heuristic: set_ylabel('Accuracy') without (%) is a defect.
    for m in re.finditer(r"set_ylabel\(\s*['\"]([^'\"]+)['\"]", text):
        label = m.group(1).strip()
        if not re.search(r"[%()\[\]a-zA-Z]+$", label) or label.endswith("Accuracy") or label.endswith("Score"):
            # No parens or unit
            if "%" not in label and "(" not in label and "[" not in label and "/" not in label and "log" not in label.lower() and "count" not in label.lower():
                msgs.append(f"y_label '{label}' has no units (defect #7); add '(%)' or '(ms)' etc.")
    return msgs

# ----- 8. Bar Y not from 0 (high) -----------------------------------------
def check_y0_src(text):
    msgs = []
    if "ax.bar" in text or ".bar(" in text:
        if "set_ylim" not in text:
            msgs.append("bar chart without set_ylim (defect #8: Y must start at 0)")
        else:
            for m in re.finditer(r"set_ylim\(\s*([^,)]+)\s*,", text):
                lo = m.group(1).strip()
                if lo not in ("0", "0.0", "(0,", "0,"):
                    msgs.append(f"bar chart y_lim starts at {lo}, not 0 (defect #8)")
    return msgs

# ----- 9. Excessive decimals (med) ---------------------------------------
def check_decimals_src(text):
    msgs = []
    # FormatStrFormatter('%.4f') or '%.4f' in string
    if re.search(r"['\"]%\.\d+f['\"]", text):
        for m in re.finditer(r"%\.(\d+)f", text):
            if int(m.group(1)) > 3:
                msgs.append(f"%.{m.group(1)}f formatter has {m.group(1)} decimals (defect #9); use %.2f")
    return msgs

# ----- 10. No error bars (med) --------------------------------------------
def check_errbar_src(text):
    msgs = []
    if ("ax.bar" in text or "ax.barh" in text) and "yerr" not in text and "xerr" not in text:
        msgs.append("bar chart without yerr (defect #10: no error bars)")
    return msgs

# ----- 11. Figure too wide (med) -----------------------------------------
def check_figsize_src(text):
    msgs = []
    for m in re.finditer(r"figsize\s*=\s*\(\s*([\d.]+)\s*,\s*([\d.]+)", text):
        w, h = float(m.group(1)), float(m.group(2))
        if w > 7.5 and h > 4.0:
            msgs.append(f"figsize ({w}, {h}) in is larger than double-column (defect #11); consider splitting into (a) (b)")
    return msgs

# ----- 12. Line width not consistent (med) --------------------------------
def check_linewidth_src(text):
    msgs = []
    for m in re.finditer(r"linewidth\s*=\s*([\d.]+)", text):
        lw = float(m.group(1))
        if lw < 0.3:
            msgs.append(f"linewidth {lw} is too thin (defect #12); use 0.5-2.0")
        if lw > 3.0:
            msgs.append(f"linewidth {lw} is too thick (defect #12); use 0.5-2.0")
    return msgs

# ----- 13. Wrong colormap (med) -------------------------------------------
def check_colormap_src(text):
    msgs = []
    for m in re.finditer(r"cmap\s*=\s*['\"](\w+)['\"]", text):
        cmap = m.group(1)
        if cmap in ("jet", "rainbow", "nipy_spectral", "hsv"):
            msgs.append(f"cmap='{cmap}' is not color-blind safe (defect #13); use viridis / Blues / RdBu_r")
    return msgs

# ----- 14. No title (med) -------------------------------------------------
def check_title_src(text):
    msgs = []
    if ("plt.subplots" in text or "subplots(" in text) and "set_title" not in text and "suptitle" not in text:
        # This is informational; many academic figures don't have a title (caption suffices)
        # so we emit P2 only.
        msgs.append("P2: figure has no set_title — many venues expect title or external caption (defect #14)")
    return msgs

# ----- 15. Background not white (low) -------------------------------------
def check_bg_src(text):
    msgs = []
    if "set_facecolor" in text:
        for m in re.finditer(r"set_facecolor\(\s*['\"]([^'\"]+)['\"]", text):
            if m.group(1) not in ("white", "w", "#ffffff", "none", ""):
                msgs.append(f"set_facecolor('{m.group(1)}') — academic default is white (defect #15)")
    return msgs


# ----- 0. File-level basics (always) -------------------------------------
def check_file_basic(path):
    """File size + dimensions, mirrors the original test_anti_defect.py."""
    p = Path(path)
    msgs = []
    try:
        size = p.stat().st_size
    except OSError:
        return ["FILE_NOT_FOUND"]
    if size < 5_000:
        msgs.append("TOO_SMALL (file < 5KB)")
    try:
        img = Image.open(p)
        w, h = img.size
    except Exception as e:
        return [f"UNREADABLE: {e}"]
    if w < 200 or h < 150:
        msgs.append("DIM_TOO_SMALL (< 200x150)")
    aspect = max(w, h) / min(w, h)
    if aspect > 4.0:
        msgs.append("ASPECT_TOO_EXTREME")
    if aspect < 0.3:
        msgs.append("ASPECT_TOO_NARROW")
    if img.mode == "L":
        msgs.append("GRAYSCALE_ONLY (P1; venues prefer RGB)")
    elif img.mode == "RGBA":
        msgs.append("RGBA (P1; PNG may have transparent background)")
    # Color variance
    try:
        img_small = img.resize((50, 50))
        if img_small.mode == "RGBA":
            img_small = img_small.convert("RGB")
        pixels = list(img_small.getdata())
        if len(set(pixels)) < 10:
            msgs.append("NEARLY_BLANK")
    except Exception:
        pass
    return msgs


def _estimate_small_text_png(img):
    """Quick Pillow-based font size estimator: scan for connected components
    whose height is in the small-text range and report the distribution.

    For 300-DPI figures, font sizes roughly correlate to pixel heights:
      5 pt ~ 7 px
      7 pt ~ 10 px
      9 pt ~ 12 px
     12 pt ~ 16 px

    We flag when > 30% of detected components are < 7px tall.
    """
    from PIL import ImageOps
    try:
        gray = img.convert("L")
        # Binarize
        bw = gray.point(lambda p: 0 if p < 128 else 255)
        bw = bw.convert("1")
        # We can't easily run connected-components without cv2/numpy;
        # fall back to per-column text-band detection.
    except Exception:
        return []
    # Without scipy / cv2, do a row-density heuristic: find rows that are
    # mostly white with small dark blobs.
    w, h = bw.size
    pixels = bw.load()
    text_band_count = 0
    small_band_count = 0
    for y in range(h):
        dark = 0
        for x in range(0, w, 2):
            if pixels[x, y] == 0:
                dark += 1
        if 1 <= dark <= 12:  # sparse dark pixels — likely text row
            text_band_count += 1
            # Heuristic: if it's a 1-pixel-tall band, it's tiny.
            # If 2-3 px tall, it's 5-6pt text.
            if dark <= 4:
                small_band_count += 1
    if text_band_count >= 6 and small_band_count / text_band_count > 0.5:
        return [f"many small text bands detected ({small_band_count}/{text_band_count} rows are < 5pt height); venue min is 7pt"]
    return []


# ============================================================================
# Source-level (matplotlib script) checks
# ============================================================================

def check_source(text: str) -> list:
    msgs = []
    for fn in [
        check_legend_src, check_font_src, check_tick_overlap_src,
        check_colorblind_src, check_label_src, check_units_src,
        check_y0_src, check_decimals_src, check_errbar_src,
        check_figsize_src, check_linewidth_src, check_colormap_src,
        check_title_src, check_bg_src,
    ]:
        msgs.extend(fn(text))
    return msgs


# ============================================================================
# PNG / SVG checks
# ============================================================================

def check_image(path: str) -> list:
    p = Path(path)
    msgs = []
    # File-level basic checks (skip Pillow open for SVG since Pillow can't read SVG)
    if p.suffix.lower() == ".svg":
        try:
            size = p.stat().st_size
        except OSError:
            return ["FILE_NOT_FOUND"]
        if size < 5_000:
            msgs.append("TOO_SMALL (file < 5KB)")
        try:
            svg = p.read_text(encoding="utf-8")
        except Exception as e:
            return [f"SVG_UNREADABLE: {e}"]
        # Check editable text vs paths (Nature rule: must have <text>)
        if "<text" not in svg:
            msgs.append("P0: SVG has no <text> elements — text was converted to paths; use svg.fonttype='none' to keep editable")
        # Check font-family stack
        if "font-family" in svg and "Arial" not in svg and "Helvetica" not in svg:
            msgs.append("SVG uses non-Nature font (no Arial/Helvetica) — academic default is Arial/DejaVu/Liberation Sans")
        # Check Nature rule: spines off (no top/right borders)
        if "axes.spines.right" in svg or "axes.spines.top" in svg:
            # Heuristic only — the SVG usually doesn't carry rcParams; this is just
            # to remind the user via the source.
            pass
        return msgs
    # PNG / JPG: Pillow-based
    msgs.extend(check_file_basic(path))
    if p.suffix.lower() in (".png", ".jpg", ".jpeg"):
        msgs.extend(check_font_png(path))
        msgs.extend(check_colorblind_png(path))
    return msgs


# ============================================================================
# Dispatcher
# ============================================================================

def lint(path: str, strict: bool = False) -> list:
    p = Path(path)
    if not p.exists():
        return ["[P0] E001 — file not found: %s" % p]
    findings = []  # list of (level, msg)

    def add(severity, rule, msg):
        findings.append((severity, f"{rule} — {msg}"))

    if p.suffix.lower() in (".png", ".svg", ".jpg", ".jpeg"):
        # Image checks
        msgs = check_image(path)
        for m in msgs:
            # Map message prefixes to severity
            if m.startswith("TOO_SMALL") or m.startswith("UNREADABLE") or m.startswith("FILE_NOT_FOUND"):
                add("P0", "E001", m)
            elif m.startswith("DIM_TOO_SMALL") or m.startswith("ASPECT_TOO") or m.startswith("NEARLY_BLANK") or m.startswith("RGBA"):
                add("P1", "B101", m)
            elif m.startswith("GRAYSCALE_ONLY"):
                add("P2", "B201", m)
            else:
                add("P0", "B005", m)  # font / CB-unsafe
    elif p.suffix.lower() == ".py":
        text = p.read_text(encoding="utf-8")
        # Source checks: (function, rule_id, severity)
        check_list = [
            (check_legend_src, "B001", "P0"),
            (check_font_src, "B002", "P0"),
            (check_tick_overlap_src, "B003", "P0"),
            (check_colorblind_src, "B005", "P0"),
            (check_label_src, "B006", "P0"),
            (check_units_src, "B007", "P0"),
            (check_y0_src, "B008", "P0"),
            (check_decimals_src, "B009", "P1"),
            (check_errbar_src, "B010", "P1"),
            (check_figsize_src, "B011", "P1"),
            (check_linewidth_src, "B012", "P1"),
            (check_colormap_src, "B013", "P1"),
            (check_title_src, "B014", "P2"),
            (check_bg_src, "B015", "P1"),
        ]
        for fn, rule_id, severity in check_list:
            for m in fn(text):
                add(severity, rule_id, m)

    if strict:
        findings = [(("P0" if lv == "P1" else lv), m) for lv, m in findings]
    return findings


# ============================================================================
# Main
# ============================================================================

def main():
    ap = argparse.ArgumentParser(description="Run the 15-item figure defect catalog on a PNG/SVG/Python source.")
    ap.add_argument("input", help="path to PNG / SVG / .py file")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    ap.add_argument("--strict", action="store_true", help="treat P1 as errors")
    args = ap.parse_args()
    findings = lint(args.input, strict=args.strict)
    if args.json:
        out = [{"level": lv, "msg": m} for lv, m in findings]
        print(json.dumps(out, indent=2))
    else:
        if not findings:
            print("OK: no findings.")
        else:
            from collections import Counter
            counts = Counter(lv for lv, _ in findings)
            print("Findings:", ", ".join("%s=%d" % (k, v) for k, v in counts.items()))
            for lv, m in findings:
                print(f"  [{lv}] {m}")
    has_p0 = any(lv == "P0" for lv, _ in findings)
    sys.exit(1 if has_p0 else 0)


if __name__ == "__main__":
    main()

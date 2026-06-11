#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
gen_deck_pptx.py — Render an entire academic deck to a single .pptx
from a deck outline (JSON list) or a folder of filled HTML slides.

This is the missing link that the old `gen_pptx.py` (one slide at a time)
didn't cover. It orchestrates per-slide layouts defined in html_to_pptx.py
so the user can do:

    python gen_deck_pptx.py outline.json deck.pptx
    python gen_deck_pptx.py slides/ deck.pptx        # auto-detect *.html in folder

Outline schema (outline.json):

[
  {
    "layout": "cover",
    "venue": "NeurIPS 2026 · Oral",
    "title": "Deep Residual Learning for Image Recognition",
    "authors": "Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
    "affiliation": "Microsoft Research",
    "date": "December 10, 2015"
  },
  {
    "layout": "one_idea",
    "title": "Deeper networks are harder to train",
    "bullets": [
      "56-layer plain net has higher training error than 20-layer",
      "Not overfitting — this is optimization, not generalization",
      "[highlight] Residual connection solves this"
    ],
    "figure": "figures/resnet-training-curve.png",   // optional path or http(s) URL
    "figure_desc": "Training error vs. depth"          // optional caption
  },
  {
    "layout": "section_header",
    "section": "Method",
    "subtitle": "How we design the residual block"
  },
  {
    "layout": "two_column",
    "title": "Our method vs prior SOTA on 3 benchmarks",
    "figure_a": "figures/our-method.png",
    "figure_a_desc": "Our method",
    "figure_b": "figures/prior-sota.png",
    "figure_b_desc": "Prior best (4 SOTA)"
  },
  {
    "layout": "closing",
    "main": "Thanks! Questions?",
    "sub": "Code: github.com/yourname/repo",
    "contact": "you@yourlab.edu"
  }
]

Acceptable layout aliases (all normalized to the canonical name):
  cover / section_header / section-header / one_idea / one-idea /
  two_column / two-column / closing

Hard rules (enforced in html_to_pptx.add_picture_fit, do not relax):
  - Figures are scaled UNIFORMLY. The source aspect ratio is always
    preserved. If the target box's aspect ratio differs from the
    source, the picture is letterboxed (centered, with empty margin
    on the long axis) — never squashed or stretched.
  - 16:9 slide canvas only (13.33 x 7.50 in).
  - Every text frame is a real pptx text box — fully editable in
    PowerPoint / Keynote / WPS / Google Slides.

Notes:
- `figure` can be a relative path (resolved relative to outline.json's dir)
  or an http(s) URL (downloaded once into a sibling `figures/` cache).
- `bullets` whose first word is `[highlight]` (or `[高亮]`) is rendered
  in the orange highlight color and bold, matching the convention in
  html_to_pptx.py.
- Every text run auto-falls back to Microsoft YaHei when CJK is detected
  (same logic as html_to_pptx.py).
"""

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

# Reuse the per-slide builders from html_to_pptx.py so styling stays in sync.
sys.path.insert(0, str(Path(__file__).parent))
import html_to_pptx  # noqa: E402

LAYOUT_ALIASES = {
    "cover": "cover",
    "section_header": "section_header",
    "section-header": "section_header",
    "sectionheader": "section_header",
    "one_idea": "one_idea",
    "one-idea": "one_idea",
    "oneidea": "one_idea",
    "two_column": "two_column",
    "two-column": "two_column",
    "twocolumn": "two_column",
    "closing": "closing",
    # v0.2 additions
    "data_hero": "data_hero",
    "data-hero": "data_hero",
    "datahero": "data_hero",
    "kpi": "data_hero",
    "pipeline": "pipeline",
    "flow": "pipeline",
    "timeline": "timeline",
    "before_after": "before_after",
    "before-after": "before_after",
    "beforeafter": "before_after",
    "compare": "before_after",
    "quote": "quote",
    "figure_only": "figure_only",
    "figure-only": "figure_only",
    "figureonly": "figure_only",
}


def normalize_layout(name: str) -> str:
    key = name.strip().lower().replace(" ", "_")
    if key not in LAYOUT_ALIASES:
        raise ValueError(
            f"Unknown layout: {name!r}. Allowed: {sorted(set(LAYOUT_ALIASES.values()))}"
        )
    return LAYOUT_ALIASES[key]


# Inline HTML rendering for one outline entry --------------------------------
def outline_entry_to_html(entry: dict) -> tuple[str, list[tuple[str, str]]]:
    """
    Convert one outline entry to:
      (html_text, figures)
    where figures is a list of (css_class, src_path) compatible with
    html_to_pptx.parse_html.
    """
    layout = normalize_layout(entry["layout"])
    figures: list[tuple[str, str]] = []

    if layout == "cover":
        html = _cover_html(entry)
    elif layout == "section_header":
        html = _section_header_html(entry)
    elif layout == "one_idea":
        html, figures = _one_idea_html(entry)
    elif layout == "two_column":
        html, figures = _two_column_html(entry)
    elif layout == "closing":
        html = _closing_html(entry)
    elif layout == "data_hero":
        html, figures = _data_hero_html(entry)
    elif layout == "pipeline":
        html, figures = _pipeline_html(entry)
    elif layout == "timeline":
        html, figures = _timeline_html(entry)
    elif layout == "before_after":
        html, figures = _before_after_html(entry)
    elif layout == "quote":
        html, figures = _quote_html(entry)
    elif layout == "figure_only":
        html, figures = _figure_only_html(entry)
    else:
        raise ValueError(f"Unhandled layout: {layout}")

    return html, figures


def _esc(s) -> str:
    """Minimal HTML escape for text content."""
    if s is None:
        return ""
    return (
        str(s)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def _cover_html(entry):
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        f'<div class="slide">'
        f'<div class="venue">{_esc(entry.get("venue", ""))}</div>'
        f'<div class="title">{_esc(entry.get("title", ""))}</div>'
        f'<div class="accent-bar"></div>'
        f'<div class="authors">{_esc(entry.get("authors", ""))}</div>'
        f'<div class="affil">{_esc(entry.get("affiliation", ""))}</div>'
        f'<div class="date">{_esc(entry.get("date", ""))}</div>'
        f'</div>'
        '</body></html>'
    )


def _section_header_html(entry):
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        f'<div class="slide">'
        f'<div class="accent-line"></div>'
        f'<div class="title">{_esc(entry.get("section", entry.get("title", "")))}</div>'
        f'<div class="subtitle">{_esc(entry.get("subtitle", ""))}</div>'
        f'</div>'
        '</body></html>'
    )


def _one_idea_html(entry):
    bullets = entry.get("bullets") or []
    fig = entry.get("figure") or entry.get("figure_path") or ""
    fig_desc = entry.get("figure_desc") or ""
    fig_html = ('<img src="' + _esc(fig) + '" />') if fig else ""
    bullets_html = []
    for b in bullets:
        highlight = bool(re.match(r"^\s*\[?(highlight|高亮)\b", str(b), re.IGNORECASE))
        body = re.sub(r"^\s*\[?(highlight|高亮)\]?\s*", "", str(b), flags=re.IGNORECASE).strip()
        span_open = '<span class="highlight">' if highlight else ""
        span_close = "</span>" if highlight else ""
        bullets_html.append(
            '<div class="bullet">' + span_open + _esc(body) + span_close + '</div>'
        )
    figures = []
    if fig:
        figures.append(("left", fig))
    html = (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        '<div class="content">'
        '<div class="left">' + fig_html + '<div class="left-placeholder">' + _esc(fig_desc) + '</div></div>'
        '<div class="right">' + "".join(bullets_html) + '</div>'
        '</div>'
        '</div>'
        '</body></html>'
    )
    return html, figures


def _two_column_html(entry):
    fa = entry.get("figure_a") or entry.get("figure_a_path") or ""
    fb = entry.get("figure_b") or entry.get("figure_b_path") or ""
    fa_desc = entry.get("figure_a_desc", "")
    fb_desc = entry.get("figure_b_desc", "")
    figures = []
    if fa:
        figures.append(("figure-box", fa))
    if fb:
        figures.append(("figure-box", fb))
    fa_img = ('<img src="' + _esc(fa) + '" />') if fa else ""
    fb_img = ('<img src="' + _esc(fb) + '" />') if fb else ""
    html = (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        '<div class="content">'
        '<div class="column">'
        '<div class="figure-box">'
        + fa_img +
        '<div class="figure-placeholder">' + _esc(fa_desc) + '</div>'
        '</div>'
        '<div class="caption">' + _esc(entry.get("caption_a", "")) + '</div>'
        '</div>'
        '<div class="column">'
        '<div class="figure-box">'
        + fb_img +
        '<div class="figure-placeholder">' + _esc(fb_desc) + '</div>'
        '</div>'
        '<div class="caption">' + _esc(entry.get("caption_b", "")) + '</div>'
        '</div>'
        '</div>'
        '</div>'
        '</body></html>'
    )
    return html, figures


def _closing_html(entry):
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        f'<div class="slide">'
        f'<div class="accent-line"></div>'
        f'<div class="main">{_esc(entry.get("main", ""))}</div>'
        f'<div class="sub">{_esc(entry.get("sub", ""))}</div>'
        f'<div class="contact">{_esc(entry.get("contact", ""))}</div>'
        f'</div>'
        '</body></html>'
    )


def _data_hero_html(entry):
    kpis = entry.get("kpis") or []
    kpi_html = ""
    for k in kpis:
        v = _esc(k.get("value", ""))
        l = _esc(k.get("label", ""))
        d = _esc(k.get("delta", ""))
        kpi_html += (
            '<div class="kpi">'
            '<div class="kpi-value">' + v + '</div>'
            + ('<div class="kpi-delta">' + d + '</div>' if d else '') +
            '<div class="kpi-label">' + l + '</div>'
            '</div>'
        )
    fig = entry.get("figure", "")
    fig_html = ('<img src="' + _esc(fig) + '" class="hero-figure" />') if fig else ""
    figures = [("hero-figure", fig)] if fig else []
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        '<div class="kpi-row">' + kpi_html + '</div>'
        '<div class="takeaway">' + _esc(entry.get("takeaway", "")) + '</div>'
        + fig_html +
        '</div>'
        '</body></html>'
    ), figures


def _pipeline_html(entry):
    steps = entry.get("steps") or []
    step_html = ""
    for s in steps:
        step_html += (
            '<div class="step">'
            '<div class="step-title">' + _esc(s.get("title", "")) + '</div>'
            '<div class="step-desc">' + _esc(s.get("desc", "")) + '</div>'
            '</div>'
        )
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        '<div class="step-row">' + step_html + '</div>'
        '</div>'
        '</body></html>'
    ), []


def _timeline_html(entry):
    events = entry.get("events") or []
    ev_html = ""
    for e in events:
        ev_html += (
            '<div class="event">'
            '<div class="event-date">' + _esc(e.get("date", "")) + '</div>'
            '<div class="event-title">' + _esc(e.get("title", "")) + '</div>'
            '<div class="event-desc">' + _esc(e.get("desc", "")) + '</div>'
            '</div>'
        )
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        '<div class="event-list">' + ev_html + '</div>'
        '</div>'
        '</body></html>'
    ), []


def _before_after_html(entry):
    def side(key):
        s = entry.get(key) or {}
        lbl = _esc(s.get("label", ""))
        b = s.get("bullets") or []
        b_html = "".join('<div class="' + key + '-bullet">' + _esc(x) + '</div>' for x in b)
        fig = s.get("figure") or s.get("figure_path") or ""
        fig_html = ('<img src="' + _esc(fig) + '" class="' + key + '-figure" />') if fig else ""
        return (
            '<div class="col">'
            '<div class="' + key + '-label">' + lbl + '</div>'
            + fig_html +
            b_html +
            '</div>'
        ), ([(key + "-figure", entry.get(key, {}).get("figure") or entry.get(key, {}).get("figure_path", ""))] if (entry.get(key) or {}).get("figure") or (entry.get(key) or {}).get("figure_path") else [])
    html_before, figs_before = side("before")
    html_after, figs_after = side("after")
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        '<div class="two-col">'
        + html_before + html_after +
        '</div>'
        '</div>'
        '</body></html>'
    ), figs_before + figs_after


def _quote_html(entry):
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="accent-line"></div>'
        '<div class="quote">' + _esc(entry.get("quote", entry.get("title", ""))) + '</div>'
        '<div class="attribution">' + _esc(entry.get("attribution", "")) + '</div>'
        '<div class="source">' + _esc(entry.get("source", "")) + '</div>'
        '</div>'
        '</body></html>'
    ), []


def _figure_only_html(entry):
    fig = entry.get("figure") or entry.get("figure_path") or ""
    fig_html = ('<img src="' + _esc(fig) + '" class="main-figure" />') if fig else ""
    figures = [("main-figure", fig)] if fig else []
    return (
        '<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>'
        '<div class="slide">'
        '<div class="title">' + _esc(entry.get("title", "")) + '</div>'
        '<div class="accent-bar"></div>'
        + fig_html +
        '<div class="caption">' + _esc(entry.get("caption", "")) + '</div>'
        '</div>'
        '</body></html>'
    ), figures


# Figure URL downloader ------------------------------------------------------
def materialize_figure(src: str, base_dir: Path, cache_dir: Path) -> str | None:
    """
    If src is http(s), download into cache_dir and return the local path.
    If src is a local path, return it resolved against base_dir (or as-is if absolute).
    If it doesn't exist and isn't a URL, return None.
    """
    if not src:
        return None
    if src.startswith(("http://", "https://")):
        cache_dir.mkdir(parents=True, exist_ok=True)
        name = re.sub(r"[^A-Za-z0-9._-]", "_", src.split("?")[0].rsplit("/", 1)[-1]) or "fig"
        out = cache_dir / name
        if not out.exists():
            try:
                urllib.request.urlretrieve(src, out)
            except Exception as e:
                print(f"  ! could not fetch {src}: {e}", file=sys.stderr)
                return None
        return str(out)
    p = Path(src)
    if not p.is_absolute():
        p = base_dir / p
    return str(p) if p.exists() else src  # leave src even if missing so layout falls back to placeholder


# Outline loader -------------------------------------------------------------
def load_outline(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    # Strip /* ... */ comments and // line comments so users can annotate.
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    text = re.sub(r"(?m)^\s*//.*$", "", text)
    data = json.loads(text)
    if isinstance(data, dict) and "slides" in data:
        data = data["slides"]
    if not isinstance(data, list):
        raise ValueError("Outline JSON must be a list of slide entries, or {\"slides\": [...]}")
    return data


def load_outline_from_dir(dirpath: Path) -> list[dict]:
    """If the user points at a folder, read every *.html (sorted) and infer layout from filename."""
    files = sorted(dirpath.glob("*.html"))
    entries = []
    for f in files:
        layout = html_to_pptx.detect_template_type(f)
        entries.append({"layout": layout, "html_path": str(f)})
    return entries


# Main ------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(
        description="Render an academic deck outline (JSON or folder) to a single .pptx"
    )
    ap.add_argument("input", help="outline.json OR a folder of filled *.html slides")
    ap.add_argument("output", help="output .pptx path")
    ap.add_argument(
        "--base-dir",
        default=None,
        help="base dir for resolving relative figure paths (default: input's dir)",
    )
    ap.add_argument(
        "--fetch-urls",
        action="store_true",
        help="download http(s) figure URLs into <base-dir>/.figures_cache/",
    )
    args = ap.parse_args()

    inp = Path(args.input)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    base_dir = Path(args.base_dir).resolve() if args.base_dir else inp.resolve().parent
    cache_dir = base_dir / ".figures_cache"
    use_fetch = args.fetch_urls

    prs = html_to_pptx.make_presentation()
    slide_count = 0

    if inp.is_dir():
        # Folder mode: each HTML is a slide. We pass the raw HTML straight
        # through parse_html + layout_*, no outline conversion needed.
        for html_file in sorted(inp.glob("*.html")):
            layout = html_to_pptx.detect_template_type(html_file)
            html_text = html_file.read_text(encoding="utf-8")
            content, figures = html_to_pptx.parse_html(html_text)
            # Materialize figures (URL → local cache if requested)
            figures = [
                (cls, materialize_figure(src, html_file.parent, cache_dir) or src)
                for cls, src in figures
            ] if use_fetch else figures
            layout_fn = getattr(html_to_pptx, f"layout_{layout.replace('-', '_')}")
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            layout_fn(slide, content, figures)
            slide_count += 1
            print(f"  + {html_file.name} -> {layout}")
    else:
        outline = load_outline(inp)
        for i, entry in enumerate(outline, 1):
            if "html_path" in entry and "layout" not in entry:
                # Mixed mode: pre-rendered HTML referenced from outline
                html_file = Path(entry["html_path"])
                if not html_file.is_absolute():
                    html_file = inp.parent / html_file
                layout = html_to_pptx.detect_template_type(html_file)
                html_text = html_file.read_text(encoding="utf-8")
                content, figures = html_to_pptx.parse_html(html_text)
            else:
                layout = normalize_layout(entry["layout"])
                html_text, figures = outline_entry_to_html(entry)
                content, _ = html_to_pptx.parse_html(html_text)
            figures = [
                (cls, materialize_figure(src, base_dir, cache_dir) or src)
                for cls, src in figures
            ] if (use_fetch or True) else figures  # always resolve relative paths
            layout_fn = getattr(html_to_pptx, f"layout_{layout.replace('-', '_')}")
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            layout_fn(slide, content, figures)
            slide_count += 1
            print(f"  + slide {i:02d} ({layout}): {entry.get('title', '')[:50]}")

    prs.save(out)
    print()
    print(f"Saved: {out}  ({out.stat().st_size/1024:.1f} KB)")
    print(f"Slides: {slide_count}")
    print("Open in PowerPoint / Keynote / WPS / Google Slides to edit.")


if __name__ == "__main__":
    main()

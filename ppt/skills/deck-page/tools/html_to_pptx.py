#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
html_to_pptx.py — Convert a filled-in HTML template (cover/section-header/one-idea/two-column/closing)
to a real .pptx that opens in PowerPoint, Keynote, WPS, Google Slides.

Usage:
    python html_to_pptx.py <input.html> <output.pptx>
    # e.g.
    python html_to_pptx.py my-cover.html out/my-cover.pptx

The HTML template uses [USER CONTENT] placeholders which the user replaces with real text.
This script parses the placeholders, extracts content, and builds the .pptx.

Design:
- Detect template type from filename OR from a hint inside the HTML
- Parse [BRACKETED PLACEHOLDERS] as key-value pairs
- Each template type has its own layout function
- All design tokens (colors, fonts, sizes) come from style-k.md

Output:
- Real .pptx file
- 16:9 slide (13.33 x 7.5 in)
- Editable in PowerPoint (text, layout, all properties)
- Uses Okabe-Ito palette (colorblind-safe)
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

# Reuse the 6 layouts implemented in templates/gen_pptx.py (single source of
# truth). Adapter functions below translate the (content, figures) walk output
# into the kwargs each layout expects.
sys.path.insert(0, str(Path(__file__).parent.parent / "templates"))
import gen_pptx as _gp  # noqa: E402

# ===== design tokens (from style-k.md + venue rules) =====
OKABE_BLUE   = RGBColor(0, 114, 178)
OKABE_ORANGE = RGBColor(213, 94, 0)
OKABE_GRAY   = RGBColor(153, 153, 153)
OKABE_BLACK  = RGBColor(0, 0, 0)
TEXT_DARK    = RGBColor(26, 26, 26)
TEXT_MUTED   = RGBColor(102, 102, 102)
TEXT_FAINT   = RGBColor(153, 153, 153)
BAR_GRAY     = RGBColor(248, 249, 250)
FONT = "Helvetica"
# CJK fallback font. PowerPoint reads eastAsia attribute on the run's rPr;
# if the OS has Microsoft YaHei it just works, otherwise Source Han Sans CN.
FONT_CJK = "Microsoft YaHei"

# ===== helpers =====
_CJK_RE = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")

def has_cjk(text: str) -> bool:
    return bool(_CJK_RE.search(text or ""))

# ===== parse user-filled HTML =====
# Strategy: walk the HTML and collect (class, text, attrs) per <div>.
# - "text" is whatever the user wrote inside the div (real content or still [PLACEHOLDER]).
# - We strip surrounding whitespace and a leading/trailing [ ... ] pair ONLY if the
#   entire div text is one bracketed placeholder (so an unfilled template still maps
#   to its default key).
# - <img src="..."> inside a div is captured separately as a "figure" hint.

_PLACEHOLDER_RE = re.compile(r"\[([^\[\]]+)\]")
_IMG_SRC_RE = re.compile(r"""<img[^>]+src=["']([^"']+)["']""", re.IGNORECASE)

class _DivCollector(HTMLParser):
    """Collect every <div class="..."> with its inner text and any <img src>.

    <img src> is attached to the *nearest* ancestor div that has a non-empty
    class attribute. If the immediate parent has no class (e.g. it's the
    root <div class="slide"> wrapper), the src is attached to the deepest
    *closed* div with a class — this lets layouts like data_hero / figure_only
    declare <img class="hero-figure"> as a sibling of the title and still
    find their figure.
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.divs = []          # list of (class_attr, text, img_src)
        self._div_stack = []    # stack of dicts: {class, text, src}
        self._last_class_div = None  # most recent div that had a class

    def handle_starttag(self, tag, attrs):
        attrs_d = dict(attrs)
        if tag == "div":
            self._div_stack.append({
                "class": attrs_d.get("class", "") or "",
                "text": [],
                "src": None,
                "src_class": None,
            })
        elif tag == "img" and self._div_stack:
            src = attrs_d.get("src")
            if src:
                # Prefer the immediate parent if it has a class;
                # otherwise fall back to the most recently closed class div.
                target = None
                for d in reversed(self._div_stack):
                    if d["class"]:
                        target = d
                        break
                if target is None:
                    target = self._last_class_div
                if target is not None:
                    target["src"] = src
                    # If the <img> itself has a class (e.g. class="hero-figure"),
                    # use that as the class hint; otherwise inherit the
                    # containing div's class.
                    img_class = attrs_d.get("class", "") or ""
                    if img_class:
                        target["src_class"] = img_class
                    else:
                        target["src_class"] = target["class"]

    def handle_endtag(self, tag):
        if tag == "div" and self._div_stack:
            d = self._div_stack.pop()
            text = "".join(d["text"]).strip()
            # If an <img> landed here, prefer its own class as the hint
            # (more specific than the wrapping div).
            hint = d.get("src_class") or d["class"] or "root"
            self.divs.append((d["class"], text, d["src"], hint))
            if d["class"]:
                self._last_class_div = d

    def handle_data(self, data):
        if self._div_stack:
            self._div_stack[-1]["text"].append(data)

    def handle_entityref(self, name):
        # Treat &amp; &lt; etc. as their literal chars via convert_charrefs=True,
        # but as a safety net for raw entity refs:
        if self._div_stack:
            from html import entities
            self._div_stack[-1]["text"].append(entities.html5.get(name, ""))

def _is_pure_placeholder(text: str):
    """True if the entire (stripped) text is one [KEY] placeholder."""
    if not text:
        return False
    m = _PLACEHOLDER_RE.fullmatch(text.strip())
    return m is not None

def _strip_placeholder_brackets(text: str) -> str:
    """If text is exactly [KEY], return 'KEY'; else return text unchanged."""
    m = _PLACEHOLDER_RE.fullmatch(text.strip())
    if m:
        return m.group(1)
    return text

def parse_html(html_text: str):
    """
    Walk the HTML and return:
      - content_map: ordered list of (css_class, real_text)
                     where real_text is the user-filled string (or the placeholder
                     key name if still unfilled, so downstream knows the slot).
      - figures: ordered list of (css_class_hint, src_path)
                 where css_class_hint is the parent div's class (e.g. 'left',
                 'left-placeholder', 'figure-box', 'figure-placeholder').

    This replaces the old buggy parse that only returned placeholder KEYS.
    """
    parser = _DivCollector()
    parser.feed(html_text)
    content_map = []
    figures = []
    # Each tuple is (css_class, text, src, src_class_hint). The hint is
    # the <img>'s own class if present, else the wrapping div's class.
    for cls, text, src, hint in parser.divs:
        if not cls and not src:
            continue
        if src:
            figures.append((hint, src))
            continue
        if cls in ("left", "left-placeholder", "figure-box", "figure-placeholder") and not src:
            content_map.append((cls, text))
            continue
        content_map.append((cls, text))
    return content_map, figures

def extract_placeholders(html_text: str):
    """
    Backwards-compatible: still return a list of placeholder KEYS in document
    order, but with a much more permissive regex (CJK + punctuation allowed,
    any letter case). Used only as a fallback for templates that don't use the
    standard class-based structure.
    """
    return _PLACEHOLDER_RE.findall(html_text)

def detect_template_type(html_path):
    """Detect template from filename. Order matters (more specific first)."""
    name = html_path.stem.lower()
    if "cover" in name: return "cover"
    if "closing" in name: return "closing"
    if "section" in name: return "section-header"
    if "data-hero" in name or "datahero" in name or "kpi" in name: return "data-hero"
    if "pipeline" in name or "flow" in name: return "pipeline"
    if "timeline" in name: return "timeline"
    if "before-after" in name or "beforeafter" in name or "compare" in name: return "before-after"
    if "quote" in name: return "quote"
    if "figure-only" in name or "figureonly" in name or "hero-figure" in name: return "figure-only"
    if "two-column" in name or "twocolumn" in name: return "two-column"
    if "one-idea" in name or "oneidea" in name: return "one-idea"
    # default
    return "one-idea"

def make_presentation():
    """16:9 standard"""
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    return prs

def add_textbox(slide, x, y, w, h, text, size=18, bold=False, italic=False, color=TEXT_DARK, align=None):
    """Add a text box, return it. Auto-falls back to CJK font if text contains CJK."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    if align == "center":
        p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = FONT_CJK if has_cjk(text) else FONT
    return tb

def _set_run_cjk_safe(run, text, *, size, bold=False, italic=False, color=TEXT_DARK):
    """Helper used by layout_* for multi-run paragraphs (e.g. bullet + label)."""
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = FONT_CJK if has_cjk(text) else FONT

def add_accent_bar(slide, x=0.83, y=1.5, w=1.0, h=0.05, color=OKABE_BLUE):
    """Add a small colored rectangle (accent bar)"""
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    return bar

def add_picture_fit(slide, image_path, x, y, w, h):
    """
    Insert a picture into the (x, y, w, h) box on `slide`.

    Invariant (HARD RULE — do not relax):
      The picture is scaled UNIFORMLY (same factor on width and height).
      Resizing must preserve the source aspect ratio. Non-uniform
      stretching is FORBIDDEN — it distorts figures and breaks
      quantitative content (bar heights, confusion-matrix shapes,
      loss curves). If the figure's aspect ratio doesn't match the
      target box, the picture is letterboxed (centered, with empty
      margin on the long axis) — never squashed or stretched.

    Returns the picture shape, or None if the path doesn't resolve.
    """
    p = Path(image_path)
    if not p.is_absolute():
        # Resolve relative to CWD first.
        candidates = [p, Path.cwd() / p]
        p = next((c for c in candidates if c.exists()), None)
        if p is None:
            return None
    if not p.exists():
        return None

    # Read source dimensions; bail to box dimensions on read failure
    # so we never produce a non-uniform fit accidentally.
    from PIL import Image
    try:
        with Image.open(p) as im:
            iw, ih = im.size
    except Exception:
        iw, ih = int(w), int(h)

    box_w, box_h = float(w), float(h)
    if iw and ih:
        # UNIFORM scale: one factor applied to both axes.
        scale = min(box_w / iw, box_h / ih)
        pic_w = iw * scale
        pic_h = ih * scale
        # Guard rail: enforce the invariant at runtime.
        src_ar = iw / ih
        dst_ar = pic_w / pic_h
        assert abs(src_ar - dst_ar) < 1e-6, (
            "add_picture_fit would produce a non-uniformly scaled picture; "
            "this is a bug in add_picture_fit, not a user error."
        )
    else:
        pic_w, pic_h = box_w, box_h

    pic_x = float(x) + (box_w - pic_w) / 2
    pic_y = float(y) + (box_h - pic_h) / 2
    return slide.shapes.add_picture(str(p), Inches(pic_x), Inches(pic_y), Inches(pic_w), Inches(pic_h))

# ===== layout functions =====
# Each layout_* takes a structured dict built from parse_html() output.
# Fields:
#   venue, title, authors, affiliation, date        (cover)
#   section, subtitle                               (section-header)
#   title, bullets[], figure_desc, figure_src       (one-idea)
#   title, col_a_figure_desc, col_a_caption,
#           col_a_src, col_b_figure_desc, col_b_caption, col_b_src (two-column)
#   main, sub, contact                              (closing)

def _field(content, css_class):
    """Return the (stripped) text of the first div with this CSS class,
    or '' if absent. Strips an outer [KEY] wrapper to expose the human key."""
    for cls, text in content:
        if cls == css_class:
            t = (text or "").strip()
            return _strip_placeholder_brackets(t)
    return ""

def _figure_for(figures, css_hint):
    """Find the first <img> whose parent div class matches one of the hints."""
    hints = {css_hint, "left", "left-placeholder", "figure-box", "figure-placeholder"}
    for cls, src in figures:
        if cls in hints:
            return src
    return None

def layout_cover(slide, content, figures):
    """Cover slide: title, authors, affiliation, date, venue"""
    add_accent_bar(slide)

    venue = _field(content, "venue") or "Conference Talk"
    add_textbox(slide, 0.83, 1.7, 11, 0.6, venue, size=20, bold=True, color=OKABE_BLUE)

    title = _field(content, "title") or "[Paper title]"
    add_textbox(slide, 0.83, 2.3, 11, 2.0, title, size=36, bold=True, color=TEXT_DARK)

    add_accent_bar(slide, x=0.83, y=4.0, w=0.8, h=0.04, color=OKABE_BLUE)

    authors = _field(content, "authors") or "[Authors]"
    add_textbox(slide, 0.83, 4.3, 11, 0.6, authors, size=20, color=TEXT_DARK)

    affil = _field(content, "affil") or "[Affiliation]"
    add_textbox(slide, 0.83, 4.95, 11, 0.5, affil, size=16, italic=True, color=TEXT_MUTED)

    date = _field(content, "date") or "[Date]"
    add_textbox(slide, 0.83, 5.55, 11, 0.4, date, size=14, color=TEXT_FAINT)

def layout_section_header(slide, content, figures):
    """Section header: large title, optional subtitle, accent line"""
    add_accent_bar(slide, x=5.65, y=3.0, w=1.2, h=0.06, color=OKABE_BLUE)

    title = _field(content, "title") or "[Section title]"
    tb = slide.shapes.add_textbox(Inches(0.83), Inches(3.4), Inches(11.67), Inches(1.5))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    _set_run_cjk_safe(p.add_run(), title, size=48, bold=True, color=TEXT_DARK)

    sub = _field(content, "subtitle")
    if sub:
        tb = slide.shapes.add_textbox(Inches(0.83), Inches(4.8), Inches(11.67), Inches(0.8))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        _set_run_cjk_safe(p.add_run(), sub, size=18, italic=True, color=TEXT_MUTED)

def layout_one_idea(slide, content, figures):
    """One-idea: title + bullet list, optional figure (image or gray box)"""

    title = _field(content, "title") or "[Slide title]"
    add_textbox(slide, 0.83, 0.5, 11.67, 1.0, title, size=28, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=0.83, y=1.4, w=0.6, h=0.03, color=OKABE_BLUE)

    # Figure region (left half)
    fig_x, fig_y, fig_w, fig_h = 0.83, 1.7, 5.7, 5.3
    fig_src = _figure_for(figures, "left")
    if fig_src:
        pic = add_picture_fit(slide, fig_src, fig_x, fig_y, fig_w, fig_h)
        if pic is None:
            # Fall back to placeholder if path doesn't resolve
            fig_src = None
    if not fig_src:
        fig = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(fig_x), Inches(fig_y), Inches(fig_w), Inches(fig_h))
        fig.fill.solid()
        fig.fill.fore_color.rgb = BAR_GRAY
        fig.line.color.rgb = OKABE_GRAY
        fig.line.width = Pt(0.5)
        fig_desc = _field(content, "left-placeholder") or _field(content, "left") or "[Figure placeholder]"
        tb = slide.shapes.add_textbox(Inches(fig_x), Inches(fig_y), Inches(fig_w), Inches(fig_h))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        _set_run_cjk_safe(p.add_run(), fig_desc, size=16, italic=True, color=OKABE_GRAY)

    # Bullets (right half): every div with class="bullet"
    bullets = [(cls, text) for cls, text in content if cls == "bullet" and text.strip()]
    bx, by, bw = 7.0, 1.7, 5.5
    for i, (cls, raw) in enumerate(bullets[:5]):  # cap at 5 bullets
        text = _strip_placeholder_brackets(raw.strip())
        if not text:
            continue
        # Highlight = wrapped in <span class="highlight"> in HTML.
        # _DivCollector loses span info, so we detect by class-prefix match.
        # Practical shortcut: if the text contains the words "Highlighted" / "[高亮]"
        # OR the user wrote [highlight] at the start, treat as highlight.
        is_highlight = bool(re.match(r"^\s*\[?(highlight|高亮)\b", text, re.IGNORECASE))

        tb = slide.shapes.add_textbox(Inches(bx), Inches(by + i * 1.3), Inches(bw), Inches(1.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        _set_run_cjk_safe(p.add_run(), "▸  ", size=20, bold=True, color=OKABE_BLUE)
        _set_run_cjk_safe(
            p.add_run(), text, size=20,
            color=OKABE_ORANGE if is_highlight else TEXT_DARK,
            bold=is_highlight,
        )

def layout_two_column(slide, content, figures):
    """Two-column: comparison title + 2 columns side-by-side"""

    title = _field(content, "title") or "[Slide title]"
    add_textbox(slide, 0.83, 0.5, 11.67, 1.0, title, size=28, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=0.83, y=1.4, w=0.6, h=0.03, color=OKABE_BLUE)

    # Pull both columns' content
    # Column A: figure-box (or figure-placeholder) for fig, then caption for cap.
    # Column B: same.
    # We rely on document order: the first figure-box/caption pair is A, second is B.
    fig_boxes = [t for cls, t in content if cls in ("figure-box", "figure-placeholder") and t.strip()]
    captions = [t for cls, t in content if cls == "caption" and t.strip()]
    col_a_src = _figure_for(figures, "figure-box")
    col_b_src = None
    # If there are 2 <img> tags, the second belongs to column B.
    img_srcs = [src for _, src in figures]
    if len(img_srcs) >= 1 and col_a_src == img_srcs[0] and len(img_srcs) >= 2:
        col_b_src = img_srcs[1]
    elif len(img_srcs) >= 2 and col_a_src is None:
        col_a_src, col_b_src = img_srcs[0], img_srcs[1]

    columns = [
        (fig_boxes[0] if len(fig_boxes) >= 1 else "[Figure A]", captions[0] if len(captions) >= 1 else "", col_a_src),
        (fig_boxes[1] if len(fig_boxes) >= 2 else "[Figure B]", captions[1] if len(captions) >= 2 else "", col_b_src),
    ]

    for col_idx, (fig_text, caption, src) in enumerate(columns):
        x = 0.83 + col_idx * 6.0
        box_w, box_h = 5.5, 3.5
        if src:
            pic = add_picture_fit(slide, src, x, 1.7, box_w, box_h)
            if pic is not None:
                # Caption below
                if caption:
                    cap = _strip_placeholder_brackets(caption.strip())
                    if cap:
                        tb = slide.shapes.add_textbox(Inches(x), Inches(5.4), Inches(box_w), Inches(1.5))
                        tf = tb.text_frame
                        tf.word_wrap = True
                        p = tf.paragraphs[0]
                        p.alignment = PP_ALIGN.CENTER
                        _set_run_cjk_safe(p.add_run(), cap, size=16, italic=True, color=TEXT_DARK)
                continue
        # Fallback: gray placeholder box with descriptive text
        fig = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(1.7), Inches(box_w), Inches(box_h))
        fig.fill.solid()
        fig.fill.fore_color.rgb = BAR_GRAY
        fig.line.color.rgb = OKABE_GRAY
        fig.line.width = Pt(0.5)
        cap_text = _strip_placeholder_brackets(fig_text.strip())
        tb = slide.shapes.add_textbox(Inches(x + 0.2), Inches(1.85), Inches(box_w - 0.4), Inches(box_h - 0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        _set_run_cjk_safe(p.add_run(), cap_text or "[Figure placeholder]", size=14, italic=True, color=OKABE_GRAY)
        # Caption
        if caption:
            cap = _strip_placeholder_brackets(caption.strip())
            if cap:
                tb = slide.shapes.add_textbox(Inches(x), Inches(5.4), Inches(box_w), Inches(1.5))
                tf = tb.text_frame
                tf.word_wrap = True
                p = tf.paragraphs[0]
                p.alignment = PP_ALIGN.CENTER
                _set_run_cjk_safe(p.add_run(), cap, size=16, italic=True, color=TEXT_DARK)

def layout_closing(slide, content, figures):
    """Closing: large main text, sub, contact"""

    add_accent_bar(slide, x=5.65, y=2.5, w=1.2, h=0.06, color=OKABE_BLUE)

    main = _field(content, "main") or "[Main text]"
    tb = slide.shapes.add_textbox(Inches(0.83), Inches(2.9), Inches(11.67), Inches(1.8))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    _set_run_cjk_safe(p.add_run(), main, size=60, bold=True, color=TEXT_DARK)

    sub = _field(content, "sub").strip()
    if sub:
        tb = slide.shapes.add_textbox(Inches(0.83), Inches(4.9), Inches(11.67), Inches(0.8))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        _set_run_cjk_safe(p.add_run(), sub, size=24, color=TEXT_MUTED)

    contact = _field(content, "contact").strip()
    if contact:
        tb = slide.shapes.add_textbox(Inches(0.83), Inches(5.7), Inches(11.67), Inches(0.6))
        tf = tb.text_frame
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        _set_run_cjk_safe(p.add_run(), contact, size=18, italic=True, color=OKABE_GRAY)

# ===== Adapters: HTML content -> gen_pptx layout kwargs =====
# Each new academic layout reads structured kwargs (kpis=[], steps=[], etc.).
# The HTML walker only yields (css_class, text) tuples + (css_class, src).
# These adapters map that flat structure into the structured kwargs that
# gen_pptx.layout_* expects.

def _field_kw(content, css_class):
    """Same as _field() but raw (no placeholder-stripping)."""
    for cls, text in content:
        if cls == css_class:
            return (text or "").strip()
    return ""

def _build_data_hero_kwargs(content, figures):
    title = _field_kw(content, "title")
    takeaway = _field_kw(content, "takeaway")
    # KPIs: each <div class="kpi"> with JSON-ish inner text, OR multiple
    # <div class="kpi-value"> / "kpi-label" / "kpi-delta" children.
    kpi_blocks = [t for cls, t in content if cls == "kpi" and t.strip()]
    kpis = []
    for raw in kpi_blocks:
        # Expect format: "value | label [| delta]" or just a number
        parts = [p.strip() for p in raw.split("|")]
        if len(parts) == 1:
            kpis.append({"value": parts[0], "label": "", "delta": ""})
        elif len(parts) == 2:
            kpis.append({"value": parts[0], "label": parts[1], "delta": ""})
        else:
            kpis.append({"value": parts[0], "label": parts[1], "delta": parts[2]})
    if not kpis:
        # Fallback: synthesize from kpi-value / kpi-label / kpi-delta triplets
        # by document order.
        cur = None
        for cls, text in content:
            if cls == "kpi-value" and text.strip():
                if cur is not None:
                    kpis.append(cur)
                cur = {"value": text.strip(), "label": "", "delta": ""}
            elif cls == "kpi-label" and cur is not None and text.strip():
                cur["label"] = text.strip()
            elif cls == "kpi-delta" and cur is not None and text.strip():
                cur["delta"] = text.strip()
        if cur is not None:
            kpis.append(cur)
    kwargs = {"title": title, "kpis": kpis, "takeaway": takeaway}
    fig_src = next((s for cls, s in figures if cls in ("hero-figure", "figure")), None)
    if fig_src:
        kwargs["figure"] = fig_src
    return kwargs

def _build_pipeline_kwargs(content, figures):
    # The HTML emitter wraps each step in <div class="step"> containing
    # <div class="step-title"> and <div class="step-desc">. Pair them by
    # document order: each "step-title" introduces a new step, and the
    # closest "step-desc" after it (or in the same step block) is the
    # description. Fallback: pipe-delimited <div class="step">.
    steps = []
    cur = None
    for cls, text in content:
        if cls == "step-title" and text.strip():
            if cur is not None:
                steps.append(cur)
            cur = {"title": text.strip(), "desc": ""}
        elif cls == "step-desc" and cur is not None and text.strip():
            cur["desc"] = text.strip()
        elif cls == "step" and text.strip():
            parts = [p.strip() for p in text.split("|")]
            steps.append({
                "title": parts[0] if parts else "",
                "desc": parts[1] if len(parts) > 1 else "",
            })
    if cur is not None:
        steps.append(cur)
    return {"title": _field_kw(content, "title"), "steps": steps}

def _build_timeline_kwargs(content, figures):
    events = []
    cur = None
    for cls, text in content:
        if cls == "event-date" and text.strip():
            if cur is not None:
                events.append(cur)
            cur = {"date": text.strip(), "title": "", "desc": ""}
        elif cls == "event-title" and cur is not None and text.strip():
            cur["title"] = text.strip()
        elif cls == "event-desc" and cur is not None and text.strip():
            cur["desc"] = text.strip()
        elif cls == "event" and text.strip():
            parts = [p.strip() for p in text.split("|")]
            events.append({
                "date": parts[0] if parts else "",
                "title": parts[1] if len(parts) > 1 else "",
                "desc": parts[2] if len(parts) > 2 else "",
            })
    if cur is not None:
        events.append(cur)
    return {"title": _field_kw(content, "title"), "events": events}

def _build_before_after_kwargs(content, figures):
    # Match left/right halves by class prefix
    def side(prefix):
        label = _field_kw(content, f"{prefix}-label") or _field_kw(content, f"{prefix}-header")
        bullets = [t for cls, t in content if cls == f"{prefix}-bullet" and t.strip()]
        fig = next((s for cls, s in figures if cls == f"{prefix}-figure"), None)
        out = {"label": label, "bullets": bullets}
        if fig:
            out["figure"] = fig
        return out
    return {
        "title": _field_kw(content, "title"),
        "before": side("before"),
        "after": side("after"),
    }

def _build_quote_kwargs(content, figures):
    return {
        "quote": _field_kw(content, "quote") or _field_kw(content, "title"),
        "attribution": _field_kw(content, "attribution"),
        "source": _field_kw(content, "source"),
    }

def _build_figure_only_kwargs(content, figures):
    fig_src = next((s for cls, s in figures if cls in ("main-figure", "figure")), None)
    return {
        "title": _field_kw(content, "title"),
        "figure": fig_src or "",
        "caption": _field_kw(content, "caption"),
    }


def layout_data_hero(slide, content, figures):
    _gp.layout_data_hero(slide, **_build_data_hero_kwargs(content, figures))

def layout_pipeline(slide, content, figures):
    _gp.layout_pipeline(slide, **_build_pipeline_kwargs(content, figures))

def layout_timeline(slide, content, figures):
    _gp.layout_timeline(slide, **_build_timeline_kwargs(content, figures))

def layout_before_after(slide, content, figures):
    _gp.layout_before_after(slide, **_build_before_after_kwargs(content, figures))

def layout_quote(slide, content, figures):
    _gp.layout_quote(slide, **_build_quote_kwargs(content, figures))

def layout_figure_only(slide, content, figures):
    _gp.layout_figure_only(slide, **_build_figure_only_kwargs(content, figures))


# ===== build content + figures from HTML =====
# This is the real fix: we walk <div class="..."> nodes and pull real text.
# The old implementation only returned placeholder keys with f"[{key}]"
# placeholder values, which meant user-typed content was discarded.
def parse_html_to_content_map(html_text):
    """Backwards-compat shim. Returns (content, figures) where:
      - content: list of (css_class, real_text)
      - figures: list of (css_class, src_path)
    New callers should use parse_html() directly.
    """
    return parse_html(html_text)

# ===== main =====
def main():
    if len(sys.argv) < 3:
        print("Usage: python html_to_pptx.py <input.html> <output.pptx>")
        sys.exit(1)

    html_path = Path(sys.argv[1])
    pptx_path = Path(sys.argv[2])
    pptx_path.parent.mkdir(parents=True, exist_ok=True)

    if not html_path.exists():
        print(f"HTML not found: {html_path}")
        sys.exit(1)

    html_text = html_path.read_text(encoding="utf-8")
    template_type = detect_template_type(html_path)
    content, figures = parse_html(html_text)

    prs = make_presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Layout dispatch expects a Slide object (not Presentation).
    layout_dispatch = {
        "cover":          layout_cover,
        "section-header": layout_section_header,
        "one-idea":       layout_one_idea,
        "two-column":     layout_two_column,
        "closing":        layout_closing,
        # New in v0.2
        "data-hero":      layout_data_hero,
        "pipeline":       layout_pipeline,
        "timeline":       layout_timeline,
        "before-after":   layout_before_after,
        "quote":          layout_quote,
        "figure-only":    layout_figure_only,
    }
    fn = layout_dispatch.get(template_type)
    if fn is None:
        print(f"Unknown template: {template_type}")
        sys.exit(1)
    fn(slide, content, figures)

    prs.save(pptx_path)
    print(f"Saved: {pptx_path}  ({pptx_path.stat().st_size/1024:.1f} KB)")
    print(f"Template: {template_type}")
    print(f"Figures found: {len(figures)}")
    print()
    print("Open in PowerPoint / Keynote / WPS / Google Slides to edit.")

if __name__ == "__main__":
    main()

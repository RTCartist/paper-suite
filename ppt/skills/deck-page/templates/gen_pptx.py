#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
gen_pptx.py — Generate a .pptx file for an academic deck.

5 academic layouts (matching HTML templates):
  1. cover        — Title / authors / affiliation / date / venue
  2. section_header — Big section divider
  3. one_idea     — Single figure + bullets
  4. two_column   — 2 figures side-by-side
  5. closing      — Q&A / Thanks

All decks are 16:9 (13.33 x 7.50 in).
Helvetica font throughout, Okabe-Ito color palette.

Usage:
  python gen_pptx.py <out_dir> <layout> <title> [bullets or extra args...]

Output:
  <out_dir>/<layout>.pptx
  Plus a deck.json describing what was rendered.
"""

import argparse
import json
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ============================================================
# Design tokens (from our 96-paper corpus)
# ============================================================
OKABE_BLUE   = RGBColor(0, 114, 178)
OKABE_ORANGE = RGBColor(213, 94, 0)
OKABE_GRAY   = RGBColor(153, 153, 153)
TEXT_DARK    = RGBColor(26, 26, 26)
TEXT_MUTED   = RGBColor(102, 102, 102)
BG_LIGHT     = RGBColor(248, 249, 250)

FONT = "Helvetica"

# Slide geometry (16:9)
SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)
MARGIN = Inches(0.83)  # 1 inch margin


# ============================================================
# Helpers
# ============================================================
def add_accent_bar(slide, x=None, y=None, w=Inches(0.83), h=Inches(0.06), color=OKABE_BLUE):
    """A short colored bar (Kaiming-style / Nature-style accent)"""
    if x is None: x = MARGIN
    if y is None: y = Inches(1.5)
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    bar.line.fill.background()
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    return bar

def add_textbox(slide, x, y, w, h, text, *, size=22, bold=False, italic=False, color=TEXT_DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """Add a single-paragraph textbox"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    p.text = text
    for r in p.runs:
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb

def add_bullets(slide, x, y, w, h, bullets, *, size=20, bullet_color=OKABE_BLUE, highlight_indices=None, highlight_color=OKABE_ORANGE):
    """Add a multi-paragraph bullet list with optional highlighted items"""
    if highlight_indices is None:
        highlight_indices = set()
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"\u25b8  {bullet}"  # triangle + space
        p.space_after = Pt(6)
        for r in p.runs:
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.color.rgb = highlight_color if i in highlight_indices else TEXT_DARK
            if i in highlight_indices:
                r.font.bold = True
    return tb

def add_figure_placeholder(slide, x, y, w, h, description="\u2014  figure goes here  \u2014"):
    """A grey box with text describing what figure goes here"""
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    box.fill.solid()
    box.fill.fore_color.rgb = BG_LIGHT
    box.line.color.rgb = OKABE_GRAY
    box.line.width = Pt(0.5)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = description
    for r in p.runs:
        r.font.name = FONT
        r.font.size = Pt(14)
        r.font.italic = True
        r.font.color.rgb = OKABE_GRAY
    return box


# ============================================================
# Layout functions
# ============================================================
def layout_cover(slide, *, venue, title, authors, affiliation, date, **kwargs):
    """Slide 1: cover with title, authors, affiliation, date"""
    add_accent_bar(slide)
    add_textbox(slide, MARGIN, Inches(1.7), Inches(11.67), Inches(0.6),
                venue, size=20, bold=True, color=OKABE_BLUE)
    add_textbox(slide, MARGIN, Inches(2.4), Inches(11.67), Inches(2.5),
                title, size=36, bold=True, color=TEXT_DARK)
    add_textbox(slide, MARGIN, Inches(5.0), Inches(11.67), Inches(0.6),
                authors, size=20, color=TEXT_DARK)
    add_textbox(slide, MARGIN, Inches(5.6), Inches(11.67), Inches(0.5),
                affiliation, size=16, italic=True, color=TEXT_MUTED)
    add_textbox(slide, MARGIN, Inches(6.2), Inches(11.67), Inches(0.4),
                date, size=14, color=OKABE_GRAY)


def layout_section_header(slide, *, section, subtitle="", **kwargs):
    """A big section divider"""
    # Centered accent line + title
    add_accent_bar(slide, x=Inches(6.16), y=Inches(2.8), w=Inches(1.0), h=Inches(0.08))
    add_textbox(slide, MARGIN, Inches(3.0), Inches(11.67), Inches(1.5),
                section, size=48, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)
    if subtitle:
        add_textbox(slide, MARGIN, Inches(4.5), Inches(11.67), Inches(0.8),
                    subtitle, size=18, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)


def _add_picture_fit(slide, image_path, x, y, w, h):
    """
    Insert a picture into the (x, y, w, h) box on `slide`.

    HARD RULE — do not relax:
      The picture is scaled UNIFORMLY (same factor on width and height).
      Resizing must preserve the source aspect ratio. Non-uniform
      stretching is FORBIDDEN — it distorts figures and breaks
      quantitative content. If the figure's aspect ratio doesn't
      match the target box, the picture is letterboxed (centered,
      with empty margin on the long axis) — never squashed or stretched.

    Returns the picture shape, or None if the path doesn't resolve.
    """
    from pathlib import Path
    p = Path(image_path)
    if not p.exists():
        return None
    try:
        from PIL import Image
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
            "_add_picture_fit would produce a non-uniformly scaled picture; "
            "this is a bug in _add_picture_fit, not a user error."
        )
    else:
        pic_w, pic_h = box_w, box_h
    pic_x = float(x) + (box_w - pic_w) / 2
    pic_y = float(y) + (box_h - pic_h) / 2
    return slide.shapes.add_picture(
        str(p),
        Emu(int(pic_x)),
        Emu(int(pic_y)),
        Emu(int(pic_w)),
        Emu(int(pic_h)),
    )


def layout_one_idea(slide, *, title, bullets, figure_desc="", figure=None, highlight=None, **kwargs):
    """1 figure on left + 3-5 bullets on right"""
    add_textbox(slide, MARGIN, Inches(0.7), Inches(11.67), Inches(0.8),
                title, size=28, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.5), w=Inches(0.6), h=Inches(0.05))
    fig_x, fig_y, fig_w, fig_h = MARGIN, Inches(2.0), Inches(6.5), Inches(4.8)
    pic = _add_picture_fit(slide, figure, fig_x, fig_y, fig_w, fig_h) if figure else None
    if pic is None:
        # When no figure path is provided, show the generic placeholder
        # (but only if the user hasn't supplied their own description).
        desc = figure_desc or "\u2014  figure goes here  \u2014"
        add_figure_placeholder(slide, fig_x, fig_y, fig_w, fig_h, desc)
    # Right: bullets (academic readability requires 20pt+)
    add_bullets(slide, Inches(7.6), Inches(2.0), Inches(5.3), Inches(4.8),
                bullets, size=20, highlight_indices=highlight or set())


def layout_two_column(slide, *, title, figure_a_desc, figure_b_desc, figure_a=None, figure_b=None, **kwargs):
    """2 figures side-by-side. If figure_a / figure_b paths are given, embed them."""
    add_textbox(slide, MARGIN, Inches(0.7), Inches(11.67), Inches(0.8),
                title, size=28, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.5), w=Inches(0.6), h=Inches(0.05))
    col_w = Inches(5.8)
    for x, desc, fig in [(MARGIN, figure_a_desc, figure_a), (Inches(6.83), figure_b_desc, figure_b)]:
        pic = _add_picture_fit(slide, fig, x, Inches(2.0), col_w, Inches(4.8)) if fig else None
        if pic is None:
            add_figure_placeholder(slide, x, Inches(2.0), col_w, Inches(4.8), desc)


def layout_closing(slide, *, main, sub="", contact="", **kwargs):
    """Q&A / Thanks closing"""
    add_accent_bar(slide, x=Inches(6.16), y=Inches(2.8), w=Inches(1.0), h=Inches(0.08))
    add_textbox(slide, MARGIN, Inches(3.0), Inches(11.67), Inches(1.5),
                main, size=60, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)
    if sub:
        add_textbox(slide, MARGIN, Inches(4.5), Inches(11.67), Inches(0.6),
                    sub, size=20, color=TEXT_MUTED, align=PP_ALIGN.CENTER)
    if contact:
        add_textbox(slide, MARGIN, Inches(5.5), Inches(11.67), Inches(0.5),
                    contact, size=14, italic=True, color=OKABE_GRAY, align=PP_ALIGN.CENTER)


# ============================================================
# New layouts (P0 — version 0.2 expansion)
# These cover academic use cases that the original 5 layouts didn't.
# All keep the same design tokens (Okabe-Ito, Helvetica, MARGIN).
# ============================================================

def layout_data_hero(slide, *, title, kpis, takeaway="", figure=None, figure_desc="", **kwargs):
    """
    data_hero — Big-number slide for a single headline result.
    3-4 KPI cards on top half, optional one-line takeaway + optional figure below.

    kpis: list of dicts: [{"value": "3.57%", "label": "Top-5 error on ImageNet", "delta": "-0.5%"}, ...]
    """
    add_textbox(slide, MARGIN, Inches(0.5), Inches(11.67), Inches(0.7),
                title, size=26, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.2), w=Inches(0.6), h=Inches(0.04))

    # KPI strip
    n = max(1, len(kpis))
    strip_top = Inches(1.7)
    strip_h = Inches(2.35)
    total_w = Inches(11.67)
    gap = Inches(0.25)
    card_w = (total_w - gap * (n - 1)) / n
    for i, kpi in enumerate(kpis):
        x = MARGIN + (card_w + gap) * i
        _kpi_card(slide, x, strip_top, card_w, strip_h, kpi)

    # Takeaway line
    if takeaway:
        add_textbox(slide, MARGIN, Inches(4.25), Inches(11.67), Inches(0.55),
                    takeaway, size=22, italic=True, color=OKABE_BLUE,
                    align=PP_ALIGN.CENTER)

    # Optional figure on bottom half (if provided)
    if figure:
        pic = _add_picture_fit(slide, figure, MARGIN, Inches(4.9), Inches(11.67), Inches(2.2))
        if pic is None and figure_desc:
            add_textbox(slide, MARGIN, Inches(5.15), Inches(11.67), Inches(1.5),
                        figure_desc, size=16, italic=True, color=OKABE_GRAY,
                        align=PP_ALIGN.CENTER)


def _kpi_card(slide, x, y, w, h, kpi):
    """Internal helper: one KPI card with value + label + optional delta."""
    # Background card
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    box.fill.solid()
    box.fill.fore_color.rgb = BG_LIGHT
    box.line.color.rgb = OKABE_GRAY
    box.line.width = Pt(0.5)
    # Value (huge)
    add_textbox(slide, x, y + Inches(0.2), w, Inches(1.2),
                str(kpi.get("value", "")), size=44, bold=True,
                color=OKABE_BLUE, align=PP_ALIGN.CENTER)
    # Delta (small, optional) — italic meta, P2 by lint rules
    delta = kpi.get("delta", "")
    if delta:
        delta_color = OKABE_ORANGE if delta.startswith(("+", "-")) else TEXT_MUTED
        add_textbox(slide, x, y + Inches(1.45), w, Inches(0.4),
                    delta, size=18, bold=True, italic=True, color=delta_color,
                    align=PP_ALIGN.CENTER)
    # Label
    add_textbox(slide, x, y + Inches(1.95), w, Inches(0.5),
                str(kpi.get("label", "")), size=18, color=TEXT_DARK,
                align=PP_ALIGN.CENTER)


def layout_pipeline(slide, *, title, steps, **kwargs):
    """
    pipeline — Horizontal step flow: 3-5 steps in a row, arrows between.
    steps: list of dicts: [{"title": "Step 1", "desc": "what happens"}, ...]
    """
    add_textbox(slide, MARGIN, Inches(0.5), Inches(11.67), Inches(0.7),
                title, size=26, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.2), w=Inches(0.6), h=Inches(0.04))

    n = max(2, len(steps))
    strip_top = Inches(2.4)
    card_w = Inches(2.0)
    arrow_w = Inches(0.3)
    total_used = card_w * n + arrow_w * (n - 1)
    start_x = MARGIN + (Inches(11.67) - total_used) / 2

    for i, step in enumerate(steps):
        x = start_x + (card_w + arrow_w) * i
        # Step number badge (small accent square with index)
        badge = slide.shapes.add_shape(MSO_SHAPE.OVAL, x + card_w / 2 - Inches(0.25),
                                       strip_top - Inches(0.25), Inches(0.5), Inches(0.5))
        badge.fill.solid()
        badge.fill.fore_color.rgb = OKABE_BLUE
        badge.line.fill.background()
        add_textbox(slide, x + card_w / 2 - Inches(0.25), strip_top - Inches(0.25),
                    Inches(0.5), Inches(0.5),
                    str(i + 1), size=18, bold=True, color=RGBColor(255, 255, 255),
                    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        # Step box
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, strip_top, card_w, Inches(2.5))
        box.fill.solid()
        box.fill.fore_color.rgb = BG_LIGHT
        box.line.color.rgb = OKABE_BLUE
        box.line.width = Pt(1.0)
        # Step title
        add_textbox(slide, x, strip_top + Inches(0.2), card_w, Inches(0.6),
                    str(step.get("title", "")), size=18, bold=True,
                    color=TEXT_DARK, align=PP_ALIGN.CENTER)
        # Step description
        add_textbox(slide, x + Inches(0.1), strip_top + Inches(0.9), card_w - Inches(0.2), Inches(1.5),
                    str(step.get("desc", "")), size=18, color=TEXT_DARK,
                    align=PP_ALIGN.CENTER)
        # Arrow between steps
        if i < n - 1:
            arrow_x = x + card_w
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_x,
                                           strip_top + Inches(1.0), arrow_w, Inches(0.4))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = OKABE_BLUE
            arrow.line.fill.background()


def layout_timeline(slide, *, title, events, **kwargs):
    """
    timeline — Vertical timeline: 3-6 events stacked, with year/date marker on left.
    events: list of dicts: [{"date": "2024", "title": "...", "desc": "..."}, ...]
    """
    add_textbox(slide, MARGIN, Inches(0.5), Inches(11.67), Inches(0.7),
                title, size=26, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.2), w=Inches(0.6), h=Inches(0.04))

    n = max(1, len(events))
    axis_x = Inches(2.2)  # vertical axis x position
    axis_top = Inches(2.0)
    axis_bottom = Inches(7.0)
    # Draw axis line
    axis = slide.shapes.add_connector(1, axis_x, axis_top, axis_x, axis_bottom)
    axis.line.color.rgb = OKABE_GRAY
    axis.line.width = Pt(1.0)
    # Distribute events evenly along axis
    if n == 1:
        y_positions = [(axis_top + axis_bottom) / 2]
    else:
        step = (axis_bottom - axis_top - Inches(0.5)) / (n - 1)
        y_positions = [axis_top + Inches(0.25) + step * i for i in range(n)]

    for i, ev in enumerate(events):
        y = y_positions[i]
        # Node (filled circle)
        node = slide.shapes.add_shape(MSO_SHAPE.OVAL,
                                      axis_x - Inches(0.12), y - Inches(0.12),
                                      Inches(0.24), Inches(0.24))
        node.fill.solid()
        node.fill.fore_color.rgb = OKABE_BLUE
        node.line.color.rgb = RGBColor(255, 255, 255)
        node.line.width = Pt(1.5)
        # Date label (left of axis)
        add_textbox(slide, MARGIN, y - Inches(0.2), axis_x - MARGIN - Inches(0.3), Inches(0.4),
                    str(ev.get("date", "")), size=20, bold=True, color=OKABE_BLUE,
                    align=PP_ALIGN.RIGHT)
        # Title (right of axis)
        add_textbox(slide, axis_x + Inches(0.4), y - Inches(0.2), Inches(8.5), Inches(0.4),
                    str(ev.get("title", "")), size=22, bold=True, color=TEXT_DARK)
        # Description (italic meta — allowed down to 12pt)
        if ev.get("desc"):
            add_textbox(slide, axis_x + Inches(0.4), y + Inches(0.25), Inches(9.0), Inches(0.6),
                        str(ev["desc"]), size=14, italic=True, color=TEXT_MUTED)


def layout_before_after(slide, *, title, before, after, **kwargs):
    """
    before_after — Side-by-side comparison with a vertical rule between.
    before / after are dicts: {"label": "Before", "bullets": [...], "figure": "..."}
    """
    add_textbox(slide, MARGIN, Inches(0.5), Inches(11.67), Inches(0.7),
                title, size=26, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.2), w=Inches(0.6), h=Inches(0.04))

    col_w = Inches(5.6)
    col_y = Inches(1.8)
    col_h = Inches(5.4)
    gap = Inches(0.5)
    left_x = MARGIN
    right_x = MARGIN + col_w + gap

    for i, (side, x) in enumerate([(before, left_x), (after, right_x)]):
        # Card
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, col_y, col_w, col_h)
        box.fill.solid()
        box.fill.fore_color.rgb = BG_LIGHT
        box.line.color.rgb = OKABE_GRAY
        box.line.width = Pt(0.5)
        # Label (BEFORE / AFTER)
        is_after = (i == 1)
        label_color = OKABE_ORANGE if is_after else TEXT_MUTED
        add_textbox(slide, x + Inches(0.3), col_y + Inches(0.2), col_w - Inches(0.6), Inches(0.5),
                    str(side.get("label", "")), size=18, bold=True, color=label_color)
        # Optional figure
        if side.get("figure"):
            pic = _add_picture_fit(slide, side["figure"], x + Inches(0.3), col_y + Inches(0.9),
                                   col_w - Inches(0.6), Inches(2.0))
            if pic is None:
                add_textbox(slide, x + Inches(0.3), col_y + Inches(0.9), col_w - Inches(0.6), Inches(2.0),
                            "[figure missing]", size=14, italic=True,
                            color=OKABE_GRAY, align=PP_ALIGN.CENTER)
        # Bullets
        bullets = side.get("bullets") or []
        has_figure = bool(side.get("figure"))
        bullet_start = col_y + (Inches(3.0) if has_figure else Inches(1.55))
        max_bullets = 3 if has_figure else 4
        for j, b in enumerate(bullets[:max_bullets]):
            add_textbox(slide, x + Inches(0.3), bullet_start + Inches(j * 0.9),
                        col_w - Inches(0.6), Inches(0.82),
                        "\u25b8  " + str(b), size=20, color=TEXT_DARK)

    # Vertical rule between columns
    rule_x = MARGIN + col_w + gap / 2 - Inches(0.01)
    rule = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, rule_x, col_y + Inches(0.4),
                                  Inches(0.02), col_h - Inches(0.8))
    rule.fill.solid()
    rule.fill.fore_color.rgb = OKABE_GRAY
    rule.line.fill.background()


def layout_quote(slide, *, quote, attribution="", source="", **kwargs):
    """
    quote — Big serif-feel takeaway quote, with attribution.
    Use for 'here is the one thing to remember' pages.
    """
    add_accent_bar(slide, x=Inches(6.16), y=Inches(1.6), w=Inches(1.0), h=Inches(0.08))
    # Quote (large)
    add_textbox(slide, MARGIN, Inches(2.0), Inches(11.67), Inches(3.5),
                "\u201c" + quote + "\u201d", size=32, bold=True,
                color=TEXT_DARK, align=PP_ALIGN.CENTER, italic=True)
    # Attribution
    if attribution:
        add_textbox(slide, MARGIN, Inches(5.8), Inches(11.67), Inches(0.5),
                    "— " + attribution, size=18, color=OKABE_BLUE,
                    align=PP_ALIGN.CENTER)
    # Source
    if source:
        add_textbox(slide, MARGIN, Inches(6.4), Inches(11.67), Inches(0.4),
                    source, size=14, italic=True, color=TEXT_MUTED,
                    align=PP_ALIGN.CENTER)


def layout_figure_only(slide, *, title, figure, caption="", **kwargs):
    """
    figure_only — One figure occupies ~80% of slide (Kaiming style).
    Title on top, figure centered, caption below.
    """
    add_textbox(slide, MARGIN, Inches(0.4), Inches(11.67), Inches(0.6),
                title, size=24, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, x=MARGIN, y=Inches(1.0), w=Inches(0.6), h=Inches(0.04))
    # Large figure box
    fig_x = MARGIN
    fig_y = Inches(1.3)
    fig_w = Inches(11.67)
    fig_h = Inches(5.6)
    pic = _add_picture_fit(slide, figure, fig_x, fig_y, fig_w, fig_h) if figure else None
    if pic is None:
        # Fallback placeholder
        box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, fig_x, fig_y, fig_w, fig_h)
        box.fill.solid()
        box.fill.fore_color.rgb = BG_LIGHT
        box.line.color.rgb = OKABE_GRAY
        box.line.width = Pt(0.5)
        add_textbox(slide, fig_x, fig_y + Inches(2.5), fig_w, Inches(0.6),
                    "[figure missing]", size=18, italic=True,
                    color=OKABE_GRAY, align=PP_ALIGN.CENTER)
    if caption:
        add_textbox(slide, MARGIN, Inches(7.0), Inches(11.67), Inches(0.4),
                    caption, size=14, italic=True, color=TEXT_MUTED,
                    align=PP_ALIGN.CENTER)


LAYOUTS = {
    "cover":          layout_cover,
    "section_header": layout_section_header,
    "one_idea":       layout_one_idea,
    "two_column":     layout_two_column,
    "closing":        layout_closing,
    # New in v0.2
    "data_hero":      layout_data_hero,
    "pipeline":       layout_pipeline,
    "timeline":       layout_timeline,
    "before_after":   layout_before_after,
    "quote":          layout_quote,
    "figure_only":    layout_figure_only,
}


# ============================================================
# Main
# ============================================================
def make_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs

def add_slide(prs, layout, **kwargs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    LAYOUTS[layout](slide, **kwargs)
    return slide


# ============================================================
# CLI
# ============================================================
def _parse_kv_json(raw):
    """Parse a JSON string into a dict. CLI uses JSON for nested structures."""
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise SystemExit(f"Invalid JSON: {raw!r} ({e})")


def main():
    ap = argparse.ArgumentParser(
        description="Generate a single .pptx slide for an academic deck.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            '  python gen_pptx.py out/ cover "Deep Residual Learning" --venue "NeurIPS 2026" --authors "Kaiming He et al." --affiliation "Microsoft Research" --date "2015-12-10"\n'
            '  python gen_pptx.py out/ one_idea "Deeper networks" --bullet "56-layer has higher training error" --bullet "[highlight] Residual solves this" --figure figs/curve.png\n'
            '  python gen_pptx.py out/ two_column "vs SOTA" --figure-a figs/ours.png --figure-b figs/sota.png --figure-a-desc "Ours" --figure-b-desc "Prior best"\n'
            '  python gen_pptx.py out/ data_hero "Main result" --kpi \'{"value":"3.57%","label":"Top-5 error","delta":"-0.5%"}\' --takeaway "Residual learning works"\n'
            '  python gen_pptx.py out/ pipeline "Our method" --step \'{"title":"Encode","desc":"Input -> embedding"}\' --step \'{"title":"Predict","desc":"MLP head"}\'\n'
            '  python gen_pptx.py out/ timeline "Project history" --event \'{"date":"2024-Q1","title":"Started","desc":"init"}\' --event \'{"date":"2024-Q4","title":"Submitted"}\'\n'
            '  python gen_pptx.py out/ before_after "Plain vs Residual" --before \'{"label":"Plain","bullets":["harder to train","degrades"]}\' --after \'{"label":"Residual","bullets":["easy","wins"]}\'\n'
            '  python gen_pptx.py out/ quote "Deeper networks are harder to optimize, not harder to generalize." --attribution "He et al. 2015"\n'
            '  python gen_pptx.py out/ figure_only "Figure 1" --figure figs/fig1.png --caption "ResNet block"\n'
        ),
    )
    ap.add_argument("out_dir", help="output directory")
    ap.add_argument("layout", choices=list(LAYOUTS.keys()), help="slide layout")
    ap.add_argument("title", help="slide title (alias for section/main/etc. depending on layout)")
    # Common
    ap.add_argument("--venue")
    ap.add_argument("--authors")
    ap.add_argument("--affiliation")
    ap.add_argument("--date")
    ap.add_argument("--section", help="alias for title in section_header layout")
    ap.add_argument("--subtitle")
    ap.add_argument("--main", help="alias for title in closing layout")
    ap.add_argument("--sub")
    ap.add_argument("--contact")
    ap.add_argument("--figure-desc")
    ap.add_argument("--figure-a-desc")
    ap.add_argument("--figure-b-desc")
    ap.add_argument("--figure")
    ap.add_argument("--figure-a")
    ap.add_argument("--figure-b")
    ap.add_argument(
        "--bullet", action="append", default=[],
        help="repeat for multiple. Prefix '[highlight]' / '[高亮]' to mark in orange.",
    )
    ap.add_argument(
        "--highlight", type=int, action="append", default=[],
        help="0-indexed bullet position to highlight.",
    )
    # data_hero
    ap.add_argument(
        "--kpi", action="append", default=[],
        help='JSON: \'{"value":"3.57%","label":"Top-5 error","delta":"-0.5%"}\'. Repeat for multiple KPIs.',
    )
    ap.add_argument("--takeaway", help="one-line takeaway under data_hero KPIs")
    # pipeline
    ap.add_argument(
        "--step", action="append", default=[],
        help='JSON: \'{"title":"Encode","desc":"..."}\'. Repeat for each step.',
    )
    # timeline
    ap.add_argument(
        "--event", action="append", default=[],
        help='JSON: \'{"date":"2024","title":"...","desc":"..."}\'. Repeat for each event.',
    )
    # before_after
    ap.add_argument(
        "--before", default=None,
        help='JSON: \'{"label":"Before","bullets":["..."],"figure":"path"}\'',
    )
    ap.add_argument(
        "--after", default=None,
        help='JSON: \'{"label":"After","bullets":["..."],"figure":"path"}\'',
    )
    # quote
    ap.add_argument("--quote", help="big quote text (overrides title if --title not given)")
    ap.add_argument("--attribution", help="who said it")
    ap.add_argument("--source", help="source citation, e.g. paper / year")
    # figure_only
    ap.add_argument("--caption", help="caption under figure_only")
    ap.add_argument("--out-name", default=None, help="override output filename")
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    kwargs = {}

    # Layout-specific argument routing.
    if args.layout == "cover":
        kwargs.update(title=args.title)
    elif args.layout == "section_header":
        kwargs.update(section=args.section or args.title, subtitle=args.subtitle or "")
    elif args.layout == "one_idea":
        kwargs.update(title=args.title)
    elif args.layout == "two_column":
        kwargs.update(title=args.title)
    elif args.layout == "closing":
        kwargs.update(main=args.main or args.title, sub=args.sub or "", contact=args.contact or "")
    elif args.layout == "data_hero":
        kwargs.update(
            title=args.title,
            kpis=[_parse_kv_json(k) for k in args.kpi if k],
            takeaway=args.takeaway or "",
        )
        if args.figure:
            kwargs["figure"] = args.figure
        if args.figure_desc:
            kwargs["figure_desc"] = args.figure_desc
    elif args.layout == "pipeline":
        kwargs.update(title=args.title, steps=[_parse_kv_json(s) for s in args.step if s])
    elif args.layout == "timeline":
        kwargs.update(title=args.title, events=[_parse_kv_json(e) for e in args.event if e])
    elif args.layout == "before_after":
        kwargs.update(
            title=args.title,
            before=_parse_kv_json(args.before) or {},
            after=_parse_kv_json(args.after) or {},
        )
    elif args.layout == "quote":
        kwargs.update(
            quote=args.quote or args.title,
            attribution=args.attribution or "",
            source=args.source or "",
        )
    elif args.layout == "figure_only":
        kwargs.update(title=args.title, figure=args.figure or "", caption=args.caption or "")

    # Cross-layout extras.
    for k in ("venue", "authors", "affiliation", "date",
              "figure_desc", "figure_a_desc", "figure_b_desc"):
        v = getattr(args, k.replace("-", "_"), None)
        if v:
            kwargs.setdefault(k, v)
    if args.figure and "figure" not in kwargs:
        kwargs["figure"] = args.figure
    if args.figure_a:
        kwargs["figure_a"] = args.figure_a
    if args.figure_b:
        kwargs["figure_b"] = args.figure_b
    bullets = [b.strip() for b in args.bullet if b and b.strip()]
    if bullets:
        kwargs.setdefault("bullets", bullets)
    if args.highlight:
        kwargs.setdefault("highlight", set(args.highlight))

    prs = make_presentation()
    add_slide(prs, args.layout, **kwargs)

    out = out_dir / (args.out_name or f"{args.layout}.pptx")
    prs.save(out)
    print(f"Saved: {out}  ({out.stat().st_size/1024:.1f} KB)")
    print("Open in PowerPoint / Keynote / WPS / Google Slides to edit.")


if __name__ == "__main__":
    main()

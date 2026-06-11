#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
pptx_generator.py — Generate editable .pptx slides using python-pptx

5 layout functions (matching the 5 HTML templates):
  - cover(title, authors, affiliation, date, venue) -> Slide 1
  - section_header(title, subtitle) -> divider
  - one_idea(title, bullets, figure_placeholder=None) -> most common
  - two_column(title, left_label, right_label, left_caption, right_caption) -> comparison
  - closing(main, sub, contact) -> final

All slides are 16:9 (13.33 x 7.5 in), use Okabe-Ito palette,
Helvetica, and are FULLY EDITABLE in PowerPoint / Keynote / WPS / Google Slides.

This is the "powerpoint output" companion to the HTML templates.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from copy import deepcopy
from lxml import etree

# ===== Design tokens (shared with HTML templates) =====
SLIDE_W_IN = 13.33
SLIDE_H_IN = 7.5

# Okabe-Ito colorblind-safe palette (8 colors)
OKABE_BLUE    = RGBColor(0, 114, 178)    # #0072B2
OKABE_ORANGE  = RGBColor(213, 94, 0)    # #D55E00
OKABE_GREEN   = RGBColor(0, 158, 115)    # #009E73
OKABE_RED     = RGBColor(204, 121, 167)  # #CC79A7 (red-ish)
OKABE_YELLOW  = RGBColor(240, 228, 66)   # #F0E442
OKABE_PURPLE  = RGBColor(170, 162, 199)  # placeholder
OKABE_GRAY    = RGBColor(153, 153, 153)  # #999999
OKABE_BLACK   = RGBColor(0, 0, 0)       # #000000

# Text colors
TEXT_DARK     = RGBColor(26, 26, 26)     # #1a1a1a
TEXT_MUTED    = RGBColor(102, 102, 102)  # #666666
TEXT_LIGHT    = RGBColor(153, 153, 153)  # #999999
BG_LIGHT      = RGBColor(248, 249, 250)  # #f8f9fa

FONT_NAME = "Helvetica"

# ===== Helper functions =====

def new_presentation():
    """16:9 widescreen, blank layouts only (no master clutter)"""
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)
    return prs

def add_accent_bar(slide, x_in, y_in, w_in, h_in, color):
    """Thin horizontal accent bar (signature element)"""
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
    bar.line.fill.background()
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    # no shadow
    sp = bar.shadow
    sp.inherit = False
    return bar

def add_textbox(slide, x_in, y_in, w_in, h_in, text, *,
                 font_size=14, bold=False, italic=False,
                 color=TEXT_DARK, font_name=FONT_NAME,
                 align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
                 line_spacing=1.15):
    """Add a textbox with one paragraph"""
    tb = slide.shapes.add_textbox(Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    if "\n" in text:
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if i == 0:
                run = p.add_run()
            else:
                p2 = tf.add_paragraph()
                p2.alignment = align
                p2.line_spacing = line_spacing
                run = p2.add_run()
            run.text = line
            run.font.size = Pt(font_size)
            run.font.bold = bold
            run.font.italic = italic
            run.font.name = font_name
            if color is not None:
                run.font.color.rgb = color
    else:
        run = p.add_run()
        run.text = text
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.italic = italic
        run.font.name = font_name
        if color is not None:
            run.font.color.rgb = color
    return tb

def add_placeholder_box(slide, x_in, y_in, w_in, h_in, label, *,
                         font_size=14, color=TEXT_LIGHT):
    """Light gray rounded rectangle with figure-placeholder text.
    User can replace with image in PowerPoint: right-click > Edit > fill with image."""
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                  Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
    box.fill.solid()
    box.fill.fore_color.rgb = BG_LIGHT
    box.line.fill.background()  # no border
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = label
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.name = FONT_NAME
    return box

# ===== 5 layout functions =====

def cover(prs, title, authors, affiliation, date, venue, *, out=None):
    """Slide 1: Cover

    Args:
        title: e.g. "Deep Residual Learning for Image Recognition"
        authors: e.g. "Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun"
        affiliation: e.g. "Microsoft Research"
        date: e.g. "December 10, 2015"
        venue: e.g. "NeurIPS 2026  Oral"
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank

    # Accent bar (4px tall, top)
    add_accent_bar(slide, 0.83, 1.5, 1.0, 0.05, OKABE_BLUE)

    # Venue (small, blue, bold)
    add_textbox(slide, 0.83, 1.7, 11, 0.6, venue,
                font_size=20, bold=True, color=OKABE_BLUE)

    # Title (large, bold)
    add_textbox(slide, 0.83, 2.3, 11, 2, title,
                font_size=36, bold=True, color=TEXT_DARK, line_spacing=1.2)

    # Authors
    add_textbox(slide, 0.83, 4.5, 11, 0.6, authors,
                font_size=20, color=TEXT_DARK)

    # Affiliation (italic, muted)
    add_textbox(slide, 0.83, 5.0, 11, 0.5, affiliation,
                font_size=16, italic=True, color=TEXT_MUTED)

    # Date (light)
    add_textbox(slide, 0.83, 5.6, 11, 0.4, date,
                font_size=14, color=TEXT_LIGHT)

    if out:
        prs.save(out)
    return slide


def section_header(prs, title, subtitle, *, out=None):
    """Section divider. Centered, minimal.

    Args:
        title: e.g. "Method"
        subtitle: e.g. "How we design the residual block" (optional)
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Top accent bar
    add_accent_bar(slide, 5.67, 2.7, 2.0, 0.08, OKABE_BLUE)

    # Title (very large, centered)
    add_textbox(slide, 1.0, 3.0, 11.33, 1.5, title,
                font_size=44, bold=True, color=TEXT_DARK,
                align=PP_ALIGN.CENTER)

    if subtitle:
        add_textbox(slide, 1.0, 4.5, 11.33, 0.8, subtitle,
                    font_size=18, italic=True, color=TEXT_MUTED,
                    align=PP_ALIGN.CENTER)

    if out:
        prs.save(out)
    return slide


def one_idea(prs, title, bullets, *, figure_label=None, out=None):
    """1 figure + 1 idea. The most common academic slide.

    Args:
        title: 1 takeaway, e.g. "Deeper networks are harder to train"
        bullets: list of 3-5 short phrases
        figure_label: text for figure placeholder (e.g. "[Figure 1: training curves]")
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    add_textbox(slide, 0.83, 0.6, 11.67, 0.9, title,
                font_size=28, bold=True, color=TEXT_DARK, line_spacing=1.15)

    # Accent bar
    add_accent_bar(slide, 0.83, 1.55, 0.83, 0.05, OKABE_BLUE)

    # Left: figure placeholder (or empty)
    if figure_label:
        add_placeholder_box(slide, 0.83, 2.0, 6.5, 4.5, figure_label,
                             font_size=14)

    # Right: bullets
    x_bullets = 7.7 if figure_label else 0.83
    w_bullets = 4.83 if figure_label else 11.67
    y_bullets = 2.0

    for i, b in enumerate(bullets[:5]):
        # Bullet marker
        marker = slide.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE,
                                         Inches(x_bullets), Inches(y_bullets + 0.1 + i*0.95),
                                         Inches(0.25), Inches(0.25))
        marker.fill.solid()
        marker.fill.fore_color.rgb = OKABE_BLUE
        marker.line.fill.background()
        # Bullet text
        add_textbox(slide, x_bullets + 0.4, y_bullets + i*0.95, w_bullets - 0.4, 0.9, b,
                    font_size=20, color=TEXT_DARK, line_spacing=1.25)

    if out:
        prs.save(out)
    return slide


def two_column(prs, title, left_label, right_label, left_caption, right_caption, *, out=None):
    """2 columns side-by-side. For comparison / before-after.

    Args:
        title: e.g. "Our method vs prior SOTA on 3 benchmarks"
        left_label: figure placeholder text for left
        right_label: figure placeholder text for right
        left_caption: caption text below left figure
        right_caption: caption text below right figure
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Title
    add_textbox(slide, 0.83, 0.6, 11.67, 0.9, title,
                font_size=28, bold=True, color=TEXT_DARK, line_spacing=1.15)

    # Accent bar
    add_accent_bar(slide, 0.83, 1.55, 0.83, 0.05, OKABE_BLUE)

    # Left column
    add_placeholder_box(slide, 0.83, 2.0, 5.6, 3.8, left_label, font_size=14)
    add_textbox(slide, 0.83, 6.0, 5.6, 0.7, left_caption,
                font_size=14, italic=True, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.3)

    # Right column
    add_placeholder_box(slide, 6.9, 2.0, 5.6, 3.8, right_label, font_size=14)
    add_textbox(slide, 6.9, 6.0, 5.6, 0.7, right_caption,
                font_size=14, italic=True, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.3)

    if out:
        prs.save(out)
    return slide


def closing(prs, main, sub=None, contact=None, *, out=None):
    """Last slide: Q&A / Thanks / Code available.

    Args:
        main: e.g. "Thanks! Questions?"
        sub: e.g. "Code: github.com/facebookresearch/mae" (optional)
        contact: e.g. "yourname@yourlab.edu" (optional)
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # Top accent bar
    add_accent_bar(slide, 5.67, 2.5, 2.0, 0.08, OKABE_BLUE)

    # Main (very large, centered)
    add_textbox(slide, 1.0, 2.9, 11.33, 1.5, main,
                font_size=60, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)

    if sub:
        add_textbox(slide, 1.0, 4.6, 11.33, 0.7, sub,
                    font_size=20, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    if contact:
        add_textbox(slide, 1.0, 5.5, 11.33, 0.5, contact,
                    font_size=16, italic=True, color=TEXT_LIGHT, align=PP_ALIGN.CENTER)

    if out:
        prs.save(out)
    return slide


# ===== Convenience: build a complete deck from outline =====

def build_deck(outline, *, out_path, scenario="conference-talk"):
    """Build a .pptx from a deck_outline-style JSON.

    Args:
        outline: list of dicts, each:
            {"title": str, "layout": str, "bullets": list (for one_idea),
             "figure_label": str (optional), "left_label": str, "right_label": str,
             "left_caption": str, "right_caption": str, "subtitle": str, "venue": str,
             "authors": str, "affiliation": str, "date": str, "contact": str,
             "sub": str, "main": str}
        out_path: where to save the .pptx
        scenario: lab-meeting / conference-talk / thesis_defense / funding-pitch
    """
    import os
    prs = new_presentation()
    for slide_spec in outline:
        layout = slide_spec.get("layout", "one-idea")
        if layout == "cover":
            cover(prs,
                  title=slide_spec.get("title", ""),
                  authors=slide_spec.get("authors", ""),
                  affiliation=slide_spec.get("affiliation", ""),
                  date=slide_spec.get("date", ""),
                  venue=slide_spec.get("venue", ""))
        elif layout == "section-header":
            section_header(prs,
                           title=slide_spec.get("title", ""),
                           subtitle=slide_spec.get("subtitle", ""))
        elif layout == "one-idea":
            one_idea(prs,
                     title=slide_spec.get("title", ""),
                     bullets=slide_spec.get("bullets", []),
                     figure_label=slide_spec.get("figure_label"))
        elif layout == "two-column":
            two_column(prs,
                       title=slide_spec.get("title", ""),
                       left_label=slide_spec.get("left_label", "[Figure A]"),
                       right_label=slide_spec.get("right_label", "[Figure B]"),
                       left_caption=slide_spec.get("left_caption", ""),
                       right_caption=slide_spec.get("right_caption", ""))
        elif layout == "closing":
            closing(prs,
                    main=slide_spec.get("main", "Thanks! Questions?"),
                    sub=slide_spec.get("sub"),
                    contact=slide_spec.get("contact"))
        else:
            raise ValueError(f"Unknown layout: {layout}")

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    prs.save(out_path)
    return out_path


if __name__ == "__main__":
    # Quick self-test: 1 cover
    import sys
    script_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else "."
    out = os.path.join(script_dir, "out", "selftest.pptx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    prs = new_presentation()
    cover(prs, "Test Cover", "Author 1, Author 2", "Test Lab", "January 1, 2026", "CVPR 2026  Oral", out=out)
    print(f"Self-test: saved {out}  ({os.path.getsize(out)/1024:.1f} KB)")

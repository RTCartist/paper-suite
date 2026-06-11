#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
generate_pptx.py — Convert slide outline to .pptx via python-pptx

Generates real .pptx files (open in PowerPoint / Keynote / WPS / Google Slides).
Uses the same Okabe-Ito palette + venue-aware font sizes as the HTML templates.

3 layout types currently supported:
- cover: title + authors + affiliation + date
- section-header: large section name
- one-idea: title + figure placeholder + 3-5 bullets
(two-column and closing are TODO; user can edit slide-by-slide in the meantime)

Usage:
  python generate_pptx.py outline.json output.pptx
  python generate_pptx.py --demo    # produces demo_resnet_lab_meeting.pptx
"""

import json
import sys
import argparse
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# ====================== Okabe-Ito 色盲安全调色板 ======================
OKABE_BLUE   = RGBColor(0, 114, 178)
OKABE_ORANGE = RGBColor(213, 94, 0)
OKABE_GREEN  = RGBColor(0, 158, 115)
OKABE_RED    = RGBColor(213, 94, 0)
OKABE_GRAY   = RGBColor(153, 153, 153)
TEXT_DARK    = RGBColor(26, 26, 26)
TEXT_MUTED   = RGBColor(102, 102, 102)
WHITE        = RGBColor(255, 255, 255)

FONT = "Helvetica"  # user can change in PowerPoint if needed


def add_venue_styles(pres, venue="neurips"):
    """Set default font + slide size based on venue."""
    if venue == "neurips":
        pres.slide_width = Inches(13.33)   # 16:9
        pres.slide_height = Inches(7.5)
    elif venue == "nature":
        pres.slide_width = Inches(13.33)
        pres.slide_height = Inches(7.5)
    elif venue == "ieee_tpami":
        pres.slide_width = Inches(13.33)
        pres.slide_height = Inches(7.5)
    else:
        pres.slide_width = Inches(13.33)
        pres.slide_height = Inches(7.5)


def get_font_size(venue, role):
    """Return font size (Pt) by venue + role."""
    # Single source of truth — matches the HTML templates
    table = {
        "neurips": {
            "title":       28,
            "venue_label": 14,
            "body":        20,
            "caption":     12,
        },
        "nature": {
            "title":       24,
            "venue_label": 12,
            "body":        16,
            "caption":     10,
        },
        "ieee_tpami": {
            "title":       24,
            "venue_label": 12,
            "body":        16,
            "caption":     10,
        },
    }
    return table[venue][role]


def _add_textbox(slide, left, top, width, height, text, font_size,
                 color=TEXT_DARK, bold=False, italic=False, align=PP_ALIGN.LEFT,
                 font_name=FONT, anchor=MSO_ANCHOR.TOP):
    """Add a textbox with one paragraph of styled text."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Emu(0)
    tf.margin_right = Emu(0)
    tf.margin_top = Emu(0)
    tf.margin_bottom = Emu(0)
    p = tf.paragraphs[0]
    p.alignment = align
    p.text = text
    run = p.runs[0]
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = font_name
    return tb


def _add_bullets(slide, left, top, width, height, bullets, font_size,
                  color=TEXT_DARK, font_name=FONT, highlight_color=OKABE_ORANGE):
    """Add a textbox with multiple bullet paragraphs. Highlighted words are wrapped in **like this**."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Emu(0)
    tf.margin_right = Emu(0)
    tf.margin_top = Emu(0)
    tf.margin_bottom = Emu(0)
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        # Bullet char (small triangle)
        bullet_char = "▸  "
        # Process **highlighted** words
        if "**" in bullet:
            parts = bullet.split("**")
            p.text = bullet_char + parts[0]
            for k in range(1, len(parts)):
                if k % 2 == 1:  # highlighted
                    run = p.add_run()
                    run.text = parts[k]
                    run.font.size = Pt(font_size)
                    run.font.color.rgb = highlight_color
                    run.font.bold = True
                    run.font.name = font_name
                else:  # normal
                    run = p.add_run()
                    run.text = parts[k]
                    run.font.size = Pt(font_size)
                    run.font.color.rgb = color
                    run.font.name = font_name
        else:
            run = p.runs[0] if i == 0 else p.add_run()
            run.text = bullet_char + bullet
            run.font.size = Pt(font_size)
            run.font.color.rgb = color
            run.font.name = font_name
    return tb


def _add_accent_bar(slide, left, top, width=Inches(0.7), height=Inches(0.04), color=OKABE_BLUE):
    """Add a horizontal accent bar (rectangle shape)."""
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.line.fill.background()
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    return shape


def _add_figure_placeholder(slide, left, top, width, height, text):
    """Add a rectangle with placeholder text for figure embedding."""
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.line.color.rgb = OKABE_GRAY
    shape.line.width = Pt(0.5)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(248, 249, 250)  # #f8f9fa
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.15)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.1)
    tf.margin_bottom = Inches(0.1)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = text
    run = p.runs[0]
    run.font.size = Pt(12)
    run.font.italic = True
    run.font.color.rgb = OKABE_GRAY
    run.font.name = FONT
    return shape


# ====================== 5 LAYOUTS ======================

def layout_cover(slide, slide_data, venue):
    """Cover slide: title + authors + affiliation + date + venue label."""
    fs = {k: get_font_size(venue, k) for k in ["title", "venue_label", "body", "caption"]}

    # Accent bar (top-left)
    _add_accent_bar(slide, Inches(0.83), Inches(1.5), Inches(1.0))

    # Venue label (small, top, blue)
    _add_textbox(slide, Inches(0.83), Inches(1.7), Inches(11.5), Inches(0.5),
                 slide_data.get("venue", ""), fs["venue_label"], OKABE_BLUE, bold=True)

    # Title (big, dark)
    _add_textbox(slide, Inches(0.83), Inches(2.3), Inches(11.5), Inches(2.0),
                 slide_data.get("title", ""), fs["title"], TEXT_DARK, bold=True)

    # Authors
    _add_textbox(slide, Inches(0.83), Inches(4.5), Inches(11.5), Inches(0.5),
                 slide_data.get("authors", ""), fs["body"], TEXT_DARK)

    # Affiliation (italic, muted)
    _add_textbox(slide, Inches(0.83), Inches(5.0), Inches(11.5), Inches(0.4),
                 slide_data.get("affiliation", ""), fs["body"] - 2, TEXT_MUTED, italic=True)

    # Date (small, gray)
    _add_textbox(slide, Inches(0.83), Inches(5.5), Inches(11.5), Inches(0.4),
                 slide_data.get("date", ""), fs["caption"], OKABE_GRAY)


def layout_section_header(slide, slide_data, venue):
    """Section header: large section name (centered)."""
    fs = {k: get_font_size(venue, k) for k in ["title", "venue_label", "body", "caption"]}
    title = slide_data.get("title", "")
    subtitle = slide_data.get("subtitle", "")

    # Accent line
    _add_accent_bar(slide, Inches(6.3), Inches(3.5), Inches(1.2), Inches(0.06))

    # Title (centered, large)
    _add_textbox(slide, Inches(0.83), Inches(3.6), Inches(11.67), Inches(1.5),
                 title, fs["title"] + 6, TEXT_DARK, bold=True, align=PP_ALIGN.CENTER)

    # Subtitle (italic, muted, centered)
    if subtitle:
        _add_textbox(slide, Inches(0.83), Inches(5.2), Inches(11.67), Inches(0.6),
                     subtitle, fs["body"], TEXT_MUTED, italic=True, align=PP_ALIGN.CENTER)


def layout_one_idea(slide, slide_data, venue):
    """One-idea slide: title (top) + figure placeholder (left) + bullets (right)."""
    fs = {k: get_font_size(venue, k) for k in ["title", "venue_label", "body", "caption"]}

    # Title
    _add_textbox(slide, Inches(0.83), Inches(0.6), Inches(11.67), Inches(0.7),
                 slide_data.get("title", ""), fs["title"], TEXT_DARK, bold=True)

    # Accent bar (under title)
    _add_accent_bar(slide, Inches(0.83), Inches(1.4), Inches(0.6))

    # Figure placeholder (left half)
    figure_text = slide_data.get("figure", "[Figure placeholder — embed your figure here]")
    _add_figure_placeholder(slide, Inches(0.83), Inches(1.8), Inches(6.0), Inches(4.8), figure_text)

    # Bullets (right half)
    bullets = slide_data.get("bullets", [])
    if bullets:
        _add_bullets(slide, Inches(7.2), Inches(1.8), Inches(5.4), Inches(4.8),
                      bullets, fs["body"])


# ====================== MAIN DRIVER ======================

def generate(outline, output_path, venue="neurips"):
    """Read outline.json, produce output.pptx."""
    prs = Presentation()
    add_venue_styles(prs, venue)
    blank = prs.slide_layouts[6]  # blank layout

    for slide_data in outline["slides"]:
        slide = prs.slides.add_slide(blank)
        layout = slide_data.get("layout", "one-idea")
        if layout == "cover":
            layout_cover(slide, slide_data, venue)
        elif layout == "section-header":
            layout_section_header(slide, slide_data, venue)
        elif layout == "one-idea":
            layout_one_idea(slide, slide_data, venue)
        else:
            # Fallback: one-idea
            print(f"  [WARN] layout '{layout}' not yet implemented, using one-idea")
            layout_one_idea(slide, slide_data, venue)

    prs.save(output_path)
    return output_path


# ====================== DEMO ======================

DEMO_OUTLINE = {
    "scenario": "lab-meeting",
    "venue": "Lab meeting",
    "slides": [
        {
            "layout": "cover",
            "venue": "CS Lab Meeting",
            "title": "Deep Residual Learning for Image Recognition",
            "authors": "Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
            "affiliation": "Microsoft Research",
            "date": "December 10, 2015",
        },
        {
            "layout": "one-idea",
            "title": "Deeper networks are harder to train: the degradation problem",
            "figure": "[Figure 1: training error (left) and test error (right) on CIFAR-10 with 20-layer vs 56-layer networks, both plain and residual]",
            "bullets": [
                "Naive stacking: 56-layer plain net has **higher training error** than 20-layer",
                "Not overfitting — this is an optimization problem, not a generalization problem",
                "Vanishing gradient? No — deeper plain net still converges",
                "**Our hypothesis**: explicit reformulation makes deep networks easier to optimize",
            ],
        },
        {
            "layout": "section-header",
            "title": "Method",
            "subtitle": "How we design the residual block",
        },
        {
            "layout": "one-idea",
            "title": "Residual learning: y = F(x, W) + x",
            "figure": "[ResNet block: 2 conv layers + skip connection; F(x) is the residual]",
            "bullets": [
                "Learn the **residual F(x)**, not the underlying H(x)",
                "If optimal is close to identity, F(x) ≈ 0 is easy",
                "Shortcut adds no extra parameters",
                "Can be trained end-to-end with SGD + backprop",
            ],
        },
        {
            "layout": "one-idea",
            "title": "Main result: 3.57% top-5 error on ImageNet",
            "figure": "[ImageNet validation accuracy curves, ResNet vs VGG vs GoogLeNet]",
            "bullets": [
                "ResNet-152: 8x deeper than VGG, **lower complexity**",
                "Ensemble achieves **3.57% top-5** error on ImageNet test set",
                "Won **1st place at ILSVRC 2015** classification",
                "Outperforms prior SOTA by 1.5+ percentage points",
            ],
        },
    ],
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", help="input outline.json")
    parser.add_argument("output", nargs="?", help="output .pptx path")
    parser.add_argument("--venue", default="neurips",
                        choices=["neurips", "nature", "ieee_tpami"],
                        help="venue for font/size config")
    parser.add_argument("--demo", action="store_true",
                        help="run with built-in ResNet lab meeting demo")
    args = parser.parse_args()

    if args.demo:
        script_dir = Path(__file__).resolve().parent
        out_path = script_dir / "out" / "demo_resnet_lab_meeting.pptx"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out = generate(DEMO_OUTLINE, str(out_path), args.venue)
        print(f"Demo saved: {out}")
        print(f"  size: {out_path.stat().st_size/1024:.1f} KB")
        print(f"  slides: {len(DEMO_OUTLINE['slides'])}")
        print()
        print("Open in PowerPoint / Keynote / WPS / Google Slides and edit.")
    elif args.input and args.output:
        with open(args.input, encoding="utf-8") as f:
            outline = json.load(f)
        out = generate(outline, args.output, args.venue)
        print(f"Saved: {out}")
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()

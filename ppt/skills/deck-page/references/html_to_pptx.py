#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
html_to_pptx.py — Convert the 5 HTML templates into editable .pptx files.

Why we don't parse HTML: HTML parsing is fragile (CSS, class names, structure).
Instead, each of the 5 HTML templates has a corresponding PPTX function
that takes the SAME structured input (title, bullets, figure description)
and emits a .pptx slide that opens in PowerPoint / Keynote / WPS.

Usage:
    python html_to_pptx.py --scenario conference-talk --out out/deck.pptx
    # or, with explicit slide list:
    python html_to_pptx.py --out out/deck.pptx \\
        --slide '{"layout": "cover", "title": "...", "subtitle": "..."}' \\
        --slide '{"layout": "one-idea", "title": "...", "bullets": ["a", "b", "c"], "figure": "..."}'

The 5 supported layouts: cover, section-header, one-idea, two-column, closing.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Dict

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# Color palette (Okabe-Ito)
COL_BLUE = RGBColor(0x00, 0x72, 0xB2)
COL_ORANGE = RGBColor(0xD5, 0x5E, 0x00)
COL_GRAY = RGBColor(0x99, 0x99, 0x99)
COL_DARK = RGBColor(0x1a, 0x1a, 0x1a)
COL_WHITE = RGBColor(0xff, 0xff, 0xff)
COL_ACCENT = RGBColor(0x00, 0x72, 0xB2)

# Slide dimensions: 16:9, 13.333 x 7.5 inches (PowerPoint default widescreen)
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


def add_text_box(slide, left, top, width, height, text, *, font_size=18, bold=False,
                color=COL_DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font_name="Calibri"):
    """Add a single-paragraph text box. text can be str (one line) or list[str] (multi-line)."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)

    if isinstance(text, str):
        text = [text]

    for i, line in enumerate(text):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.alignment = align
        run = p.add_run()
        run.text = line
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = font_name
    return tb


def add_bullets(slide, left, top, width, height, bullets, *, font_size=22, color=COL_DARK,
                bullet_char="▸", bullet_color=COL_ACCENT, line_spacing=1.4):
    """Add a multi-bullet text box with a colored bullet character prefix."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02)

    for i, bullet_text in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = line_spacing
        # Bullet character (colored)
        bullet_run = p.add_run()
        bullet_run.text = f"{bullet_char}  "
        bullet_run.font.size = Pt(font_size)
        bullet_run.font.bold = True
        bullet_run.font.color.rgb = bullet_color
        bullet_run.font.name = "Calibri"
        # Bullet text
        text_run = p.add_run()
        text_run.text = bullet_text
        text_run.font.size = Pt(font_size)
        text_run.font.color.rgb = color
        text_run.font.name = "Calibri"
    return tb


def add_accent_bar(slide, left, top, width=Inches(0.83), height=Inches(0.05),
                   color=COL_ACCENT):
    """Add a small colored bar (CSS-style)."""
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()
    return bar


def add_figure_placeholder(slide, left, top, width, height, description):
    """Add a dashed-border rectangle as a figure placeholder with text."""
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xf8, 0xf9, 0xfa)
    box.line.color.rgb = COL_GRAY
    box.line.width = Pt(1)
    box.line.dash_style = 7  # dash
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.3)
    tf.margin_right = Inches(0.3)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = description
    run.font.size = Pt(16)
    run.font.color.rgb = COL_GRAY
    run.font.italic = True
    run.font.name = "Calibri"
    return box


# ============================================================
# 5 layout functions — one per HTML template
# ============================================================

def add_cover_slide(slide, slide_data):
    """Cover.html equivalent — title + authors + affiliation + date + venue."""
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = COL_WHITE

    # Venue (small, top)
    if slide_data.get("venue"):
        add_text_box(slide, Inches(0.83), Inches(2.0), Inches(11.67), Inches(0.6),
                     slide_data["venue"], font_size=18, bold=True, color=COL_ACCENT)

    # Title (large)
    if slide_data.get("title"):
        add_text_box(slide, Inches(0.83), Inches(2.7), Inches(11.67), Inches(1.5),
                     slide_data["title"], font_size=36, bold=True, color=COL_DARK)

    # Accent bar
    add_accent_bar(slide, Inches(0.83), Inches(4.4), Inches(0.83), Inches(0.05))

    # Authors
    if slide_data.get("authors"):
        add_text_box(slide, Inches(0.83), Inches(4.6), Inches(11.67), Inches(0.6),
                     slide_data["authors"], font_size=20, color=COL_DARK)

    # Affiliation
    if slide_data.get("affiliation"):
        add_text_box(slide, Inches(0.83), Inches(5.2), Inches(11.67), Inches(0.5),
                     slide_data["affiliation"], font_size=16, color=COL_GRAY)

    # Date
    if slide_data.get("date"):
        add_text_box(slide, Inches(0.83), Inches(5.8), Inches(11.67), Inches(0.5),
                     slide_data["date"], font_size=14, color=COL_GRAY)


def add_section_header_slide(slide, slide_data):
    """section-header.html equivalent — large title centered + subtitle."""
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = COL_WHITE

    # Accent line on top
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                   Inches(5.78), Inches(3.0), Inches(1.5), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = COL_ACCENT
    line.line.fill.background()

    # Title (very large, centered)
    add_text_box(slide, Inches(0.83), Inches(3.5), Inches(11.67), Inches(2.0),
                 slide_data.get("title", ""), font_size=44, bold=True,
                 color=COL_DARK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Subtitle
    if slide_data.get("subtitle"):
        add_text_box(slide, Inches(0.83), Inches(5.5), Inches(11.67), Inches(0.8),
                     slide_data["subtitle"], font_size=18,
                     color=COL_GRAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


def add_one_idea_slide(slide, slide_data):
    """one-idea.html equivalent — title + figure (left) + bullets (right)."""
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = COL_WHITE

    # Title
    add_text_box(slide, Inches(0.83), Inches(0.7), Inches(11.67), Inches(0.8),
                 slide_data.get("title", ""), font_size=28, bold=True, color=COL_DARK)

    # Accent bar
    add_accent_bar(slide, Inches(0.83), Inches(1.5), Inches(0.83), Inches(0.04))

    # Figure (left half)
    if slide_data.get("figure"):
        add_figure_placeholder(slide, Inches(0.83), Inches(1.8),
                               Inches(6.0), Inches(5.0),
                               slide_data["figure"])

    # Bullets (right half)
    if slide_data.get("bullets"):
        add_bullets(slide, Inches(7.2), Inches(1.8),
                    Inches(5.3), Inches(5.0),
                    slide_data["bullets"], font_size=22)


def add_two_column_slide(slide, slide_data):
    """two-column.html equivalent — title + 2 columns (figure or bullets each)."""
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = COL_WHITE

    # Title
    add_text_box(slide, Inches(0.83), Inches(0.7), Inches(11.67), Inches(0.8),
                 slide_data.get("title", ""), font_size=28, bold=True, color=COL_DARK)

    add_accent_bar(slide, Inches(0.83), Inches(1.5), Inches(0.83), Inches(0.04))

    # Column 1
    if slide_data.get("col1_figure"):
        add_figure_placeholder(slide, Inches(0.83), Inches(1.8),
                               Inches(5.5), Inches(4.5),
                               slide_data["col1_figure"])
    if slide_data.get("col1_bullets"):
        add_bullets(slide, Inches(0.83), Inches(1.8),
                    Inches(5.5), Inches(4.5),
                    slide_data["col1_bullets"], font_size=18)

    if slide_data.get("col1_caption"):
        add_text_box(slide, Inches(0.83), Inches(6.4), Inches(5.5), Inches(0.5),
                     slide_data["col1_caption"], font_size=14, color=COL_GRAY,
                     align=PP_ALIGN.CENTER)

    # Column 2
    if slide_data.get("col2_figure"):
        add_figure_placeholder(slide, Inches(7.0), Inches(1.8),
                               Inches(5.5), Inches(4.5),
                               slide_data["col2_figure"])
    if slide_data.get("col2_bullets"):
        add_bullets(slide, Inches(7.0), Inches(1.8),
                    Inches(5.5), Inches(4.5),
                    slide_data["col2_bullets"], font_size=18)

    if slide_data.get("col2_caption"):
        add_text_box(slide, Inches(7.0), Inches(6.4), Inches(5.5), Inches(0.5),
                     slide_data["col2_caption"], font_size=14, color=COL_GRAY,
                     align=PP_ALIGN.CENTER)


def add_closing_slide(slide, slide_data):
    """closing.html equivalent — large "Thanks!" + sub + contact."""
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = COL_WHITE

    # Accent line on top
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                   Inches(5.78), Inches(2.7), Inches(1.5), Inches(0.08))
    line.fill.solid()
    line.fill.fore_color.rgb = COL_ACCENT
    line.line.fill.background()

    # Main (very large, centered)
    add_text_box(slide, Inches(0.83), Inches(3.2), Inches(11.67), Inches(1.5),
                 slide_data.get("main", "Thanks! Questions?"),
                 font_size=60, bold=True, color=COL_DARK,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Sub
    if slide_data.get("sub"):
        add_text_box(slide, Inches(0.83), Inches(4.8), Inches(11.67), Inches(0.8),
                     slide_data["sub"], font_size=24,
                     color=COL_GRAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Contact
    if slide_data.get("contact"):
        add_text_box(slide, Inches(0.83), Inches(5.8), Inches(11.67), Inches(0.6),
                     slide_data["contact"], font_size=18,
                     color=COL_GRAY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, )


# ============================================================
# Layout dispatcher
# ============================================================

LAYOUTS = {
    "cover": add_cover_slide,
    "section-header": add_section_header_slide,
    "one-idea": add_one_idea_slide,
    "two-column": add_two_column_slide,
    "closing": add_closing_slide,
}


def build_pptx(slides_data: List[Dict], out_path: Path, scenario: str = None):
    """Build a .pptx from a list of slide dicts."""
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    blank_layout = prs.slide_layouts[6]  # blank layout (no placeholders)

    for i, slide_data in enumerate(slides_data, 1):
        layout_name = slide_data.get("layout", "one-idea")
        if layout_name not in LAYOUTS:
            print(f"  [WARN] slide {i}: unknown layout '{layout_name}', skip")
            continue
        slide = prs.slides.add_slide(blank_layout)
        LAYOUTS[layout_name](slide, slide_data)
        # Add speaker notes if present
        if slide_data.get("notes"):
            notes_tf = slide.notes_slide.notes_text_frame
            notes_tf.text = slide_data["notes"]

    prs.save(str(out_path))
    return out_path


def build_from_scenario(scenario: str, out_path: Path, deck_data: Dict = None):
    """Build a .pptx for one of 4 standard scenarios using its template.
    If deck_data is provided, use it; otherwise use a placeholder."""
    # Minimal scenario-specific deck
    if scenario == "lab-meeting":
        slides = deck_data["slides"] if deck_data else make_lab_meeting_placeholder()
    elif scenario == "conference-talk":
        slides = deck_data["slides"] if deck_data else make_conference_talk_placeholder()
    elif scenario == "thesis-defense":
        slides = deck_data["slides"] if deck_data else make_thesis_defense_placeholder()
    elif scenario == "funding-pitch":
        slides = deck_data["slides"] if deck_data else make_funding_pitch_placeholder()
    else:
        raise ValueError(f"Unknown scenario: {scenario}")
    return build_pptx(slides, out_path, scenario=scenario)


def make_lab_meeting_placeholder():
    return [
        {"layout": "cover", "venue": "Lab Meeting",
         "title": "[Paper title]", "authors": "[Authors]",
         "affiliation": "[Lab name]", "date": "[Date]"},
        {"layout": "one-idea", "title": "[Why this matters]"},
        {"layout": "one-idea", "title": "[What's the problem]"},
        {"layout": "one-idea", "title": "[Our approach]"},
        {"layout": "one-idea", "title": "[Main result]"},
        {"layout": "one-idea", "title": "[Next step]"},
        {"layout": "section-header", "title": "Open questions"},
        {"layout": "one-idea", "title": "[Discussion]"},
    ]


def make_conference_talk_placeholder():
    return [
        {"layout": "cover", "venue": "NeurIPS 2026 · Oral",
         "title": "[Paper title]", "authors": "[Authors]",
         "affiliation": "[Affiliation]", "date": "[Date]"},
        {"layout": "one-idea", "title": "[Why this matters]"},
        {"layout": "one-idea", "title": "[Prior work]"},
        {"layout": "one-idea", "title": "[Our approach]"},
        {"layout": "one-idea", "title": "[Architecture]"},
        {"layout": "one-idea", "title": "[Main result]"},
        {"layout": "one-idea", "title": "[Ablation]"},
        {"layout": "one-idea", "title": "[Efficiency]"},
        {"layout": "one-idea", "title": "[Qualitative result]"},
        {"layout": "one-idea", "title": "[Limitations]"},
        {"layout": "one-idea", "title": "[Take-home]"},
        {"layout": "closing", "main": "Thanks! Questions?",
         "sub": "Code: [github.com/yourname/yourrepo]"},
    ]


def make_thesis_defense_placeholder():
    return [{"layout": "cover", "venue": "PhD Defense",
             "title": "[Thesis title]", "authors": "[Your name]",
             "affiliation": "[Supervisor / committee]", "date": "[Date]"},
            {"layout": "one-idea", "title": "[Outline]"},
            {"layout": "section-header", "title": "Part 1: Background"},
            {"layout": "one-idea", "title": "[Background 1]"},
            {"layout": "one-idea", "title": "[Background 2]"},
            {"layout": "section-header", "title": "Part 2: Method"},
            {"layout": "one-idea", "title": "[Method 1]"},
            {"layout": "one-idea", "title": "[Method 2]"},
            {"layout": "section-header", "title": "Part 3: Results"},
            {"layout": "one-idea", "title": "[Result 1]"},
            {"layout": "one-idea", "title": "[Result 2]"},
            {"layout": "one-idea", "title": "[Result 3]"},
            {"layout": "section-header", "title": "Part 4: Discussion"},
            {"layout": "one-idea", "title": "[Limitation 1]"},
            {"layout": "one-idea", "title": "[Limitation 2]"},
            {"layout": "section-header", "title": "Part 5: Contributions"},
            {"layout": "one-idea", "title": "[My publications]"},
            {"layout": "closing", "main": "Thanks! Questions?",
             "sub": "[Contact info]"},
            ]


def make_funding_pitch_placeholder():
    return [{"layout": "cover", "venue": "NSFC Youth Fund Proposal",
             "title": "[Project title]", "authors": "[Applicant]",
             "affiliation": "[Institution]", "date": "[Date]"},
            {"layout": "one-idea", "title": "[The problem]"},
            {"layout": "one-idea", "title": "[Why it matters]"},
            {"layout": "one-idea", "title": "[Our vision]"},
            {"layout": "one-idea", "title": "[Our team]"},
            {"layout": "one-idea", "title": "[Method 1]"},
            {"layout": "one-idea", "title": "[Method 2]"},
            {"layout": "one-idea", "title": "[Expected impact]"},
            {"layout": "one-idea", "title": "[Budget & timeline]"},
            {"layout": "closing", "main": "Thanks! Looking forward to your feedback",
             "sub": "[Contact info]"},
            ]


def main():
    parser = argparse.ArgumentParser(description="Convert deck content into .pptx")
    parser.add_argument("--scenario", choices=["lab-meeting", "conference-talk", "thesis-defense", "funding-pitch"],
                       help="academic scenario (uses placeholder content if no --slide given)")
    parser.add_argument("--out", required=True, help="output .pptx path")
    parser.add_argument("--slide", action="append", default=[],
                       help="JSON slide spec; can be repeated for multiple slides")
    parser.add_argument("--json", help="path to a JSON file containing a list of slide specs")
    args = parser.parse_args()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Collect slide dicts
    if args.json:
        with open(args.json, encoding="utf-8") as f:
            slides = json.load(f)
    elif args.slide:
        slides = [json.loads(s) for s in args.slide]
    elif args.scenario:
        # Use scenario placeholder
        slides = build_from_scenario(args.scenario, out_path)  # just to validate
        # Actually, get slides list from placeholder
        placeholder_fns = {
            "lab-meeting": make_lab_meeting_placeholder,
            "conference-talk": make_conference_talk_placeholder,
            "thesis-defense": make_thesis_defense_placeholder,
            "funding-pitch": make_funding_pitch_placeholder,
        }
        slides = placeholder_fns[args.scenario]()
    else:
        print("[ERR] Must provide --slide, --json, or --scenario")
        sys.exit(1)

    build_pptx(slides, out_path, scenario=args.scenario)
    size_kb = out_path.stat().st_size / 1024
    print(f"  Saved: {out_path}  ({size_kb:.1f} KB, {len(slides)} slides)")


if __name__ == "__main__":
    main()

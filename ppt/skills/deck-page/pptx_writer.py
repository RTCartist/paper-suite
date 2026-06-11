#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
pptx_writer.py — Convert 5 academic slide layouts to .pptx using python-pptx

Why this exists:
  - The HTML templates (cover.html, one-idea.html, etc.) work in browsers and
    print-to-PDF, but the user can't EDIT the slides in PowerPoint.
  - This module produces **true .pptx files** that the user opens in
    PowerPoint / Keynote / WPS / Google Slides and edits as native slides.

5 layouts, all 16:9 (13.33 x 7.5 in = academic standard):
  - cover         (title + venue + authors + affiliation + date)
  - section-header (chapter divider, large title + thin accent bar)
  - one-idea      (1 figure placeholder + 3-5 bullets, with optional highlight)
  - two-column    (2 figure placeholders side by side, with captions)
  - closing       (Thanks + code link + contact)

Design tokens (from Okabe-Ito + Style K):
  - Colors:  blue #0072B2, orange #D55E00, gray #999999, text #1a1a1a, muted #666666
  - Fonts:   Helvetica Neue / Arial fallback
  - Sizes:   title 36pt cover / 28pt one-idea / 48pt section-header / 60pt closing
            bullets 22pt, caption 14pt, accent bar 4-6px

Usage:
    from pptx_writer import Deck
    d = Deck("My Talk")
    d.add_cover(venue="NeurIPS 2026", title="...", authors="...", affiliation="...", date="...")
    d.add_one_idea(title="...", bullets=[...], figure_text="[Figure X]")
    d.add_closing(main="Thanks!", sub="Code at github.com/...", contact="email")
    d.save("out.pptx")
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pathlib import Path
import os
import re

# ====== Design tokens ======
OKABE_BLUE    = RGBColor(0x00, 0x72, 0xB2)
OKABE_ORANGE  = RGBColor(0xD5, 0x5E, 0x00)
OKABE_GRAY    = RGBColor(0x99, 0x99, 0x99)
TEXT_DARK     = RGBColor(0x1A, 0x1A, 0x1A)
TEXT_MUTED    = RGBColor(0x66, 0x66, 0x66)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
BG_PLACEHOLDER = RGBColor(0xF8, 0xF9, 0xFA)

FONT = "Helvetica Neue"

# Slide size: 16:9, 13.33 x 7.5 inches
SLIDE_W_IN = 13.33
SLIDE_H_IN = 7.5

# ====== Helpers ======
def set_text(tf, lines, size_pt, color, bold=False, italic=False, align=None, margin_top=0):
    """Fill a text frame with one or more lines.
    lines: list of (text, dict) tuples OR list of strings (size_pt/color default).
    """
    tf.word_wrap = True
    tf.margin_top = Emu(margin_top * 9525)  # 9525 EMU per pt
    tf.margin_bottom = Emu(0)
    tf.margin_left = Emu(0)
    tf.margin_right = Emu(0)
    first = True
    for entry in lines:
        if isinstance(entry, str):
            text, override = entry, {}
        else:
            text, override = entry
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.text = text
        run = p.runs[0]
        run.font.name = FONT
        run.font.size = Pt(override.get("size_pt", size_pt))
        run.font.color.rgb = override.get("color", color)
        run.font.bold = override.get("bold", bold)
        run.font.italic = override.get("italic", italic)
        if align:
            p.alignment = align

def add_accent_bar(slide, x_in, y_in, width_in=1.0, height_in=0.05, color=OKABE_BLUE):
    """Add a thin horizontal accent bar (rectangle filled with color)."""
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(x_in), Inches(y_in), Inches(width_in), Inches(height_in),
    )
    bar.line.fill.background()  # no border
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    return bar

def add_placeholder(slide, x_in, y_in, w_in, h_in, text="[Figure or content here]"):
    """Add a light-gray placeholder box (figure / image insertion marker)."""
    box = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in),
    )
    box.line.color.rgb = OKABE_GRAY
    box.line.width = Pt(0.5)
    box.fill.solid()
    box.fill.fore_color.rgb = BG_PLACEHOLDER
    # placeholder text
    tf = box.text_frame
    tf.margin_top = Inches(0.3)
    tf.margin_bottom = Inches(0.3)
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = PP_ALIGN.CENTER
    run = p.runs[0]
    run.font.name = FONT
    run.font.size = Pt(14)
    run.font.italic = True
    run.font.color.rgb = OKABE_GRAY
    return box


# ====== The Deck class ======
class Deck:
    def __init__(self, title="Untitled Deck", slide_w_in=SLIDE_W_IN, slide_h_in=SLIDE_H_IN):
        self.prs = Presentation()
        self.prs.slide_width = Inches(slide_w_in)
        self.prs.slide_height = Inches(slide_h_in)
        self.title = title
        self.blank = self.prs.slide_layouts[6]  # blank layout

    # ----- 1. cover -----
    def add_cover(self, venue, title, authors, affiliation, date, accent_color=OKABE_BLUE):
        slide = self.prs.slides.add_slide(self.blank)
        # accent bar
        add_accent_bar(slide, 1.0, 1.6, width_in=1.1, color=accent_color)
        # venue
        set_text(
            slide.shapes.add_textbox(Inches(1.0), Inches(1.85), Inches(11), Inches(0.6)).text_frame,
            [(venue, {"size_pt": 20, "color": accent_color, "bold": True})],
            size_pt=20, color=accent_color, bold=True,
        )
        # title
        set_text(
            slide.shapes.add_textbox(Inches(1.0), Inches(2.6), Inches(11), Inches(1.6)).text_frame,
            [(title, {"size_pt": 36, "color": TEXT_DARK, "bold": True})],
            size_pt=36, color=TEXT_DARK, bold=True,
        )
        # authors
        set_text(
            slide.shapes.add_textbox(Inches(1.0), Inches(4.5), Inches(11), Inches(0.6)).text_frame,
            [(authors, {"size_pt": 20, "color": TEXT_DARK})],
            size_pt=20, color=TEXT_DARK,
        )
        # affiliation
        set_text(
            slide.shapes.add_textbox(Inches(1.0), Inches(5.1), Inches(11), Inches(0.5)).text_frame,
            [(affiliation, {"size_pt": 16, "color": TEXT_MUTED, "italic": True})],
            size_pt=16, color=TEXT_MUTED, italic=True,
        )
        # date
        set_text(
            slide.shapes.add_textbox(Inches(1.0), Inches(5.7), Inches(11), Inches(0.4)).text_frame,
            [(date, {"size_pt": 14, "color": OKABE_GRAY})],
            size_pt=14, color=OKABE_GRAY,
        )

    # ----- 2. section-header -----
    def add_section_header(self, title, subtitle=None, accent_color=OKABE_BLUE):
        slide = self.prs.slides.add_slide(self.blank)
        # centered accent bar
        add_accent_bar(slide, 6.17, 3.3, width_in=1.0, color=accent_color)
        # title
        set_text(
            slide.shapes.add_textbox(Inches(1.0), Inches(3.6), Inches(11.3), Inches(1.0)).text_frame,
            [(title, {"size_pt": 48, "color": TEXT_DARK, "bold": True})],
            size_pt=48, color=TEXT_DARK, bold=True, align=PP_ALIGN.CENTER,
        )
        if subtitle:
            set_text(
                slide.shapes.add_textbox(Inches(1.0), Inches(4.7), Inches(11.3), Inches(0.6)).text_frame,
                [(subtitle, {"size_pt": 18, "color": TEXT_MUTED, "italic": True})],
                size_pt=18, color=TEXT_MUTED, italic=True, align=PP_ALIGN.CENTER,
            )

    # ----- 3. one-idea (1 figure + 3-5 bullets) -----
    def add_one_idea(self, title, bullets, figure_text="[Figure here]"):
        """bullets: list of strings. Use  **...** markdown for highlight (bold + orange)."""
        slide = self.prs.slides.add_slide(self.blank)
        # title
        set_text(
            slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(12.1), Inches(0.8)).text_frame,
            [(title, {"size_pt": 28, "color": TEXT_DARK, "bold": True})],
            size_pt=28, color=TEXT_DARK, bold=True,
        )
        # accent bar
        add_accent_bar(slide, 0.6, 1.2, width_in=0.6)
        # figure placeholder (left)
        add_placeholder(slide, 0.6, 1.6, 6.5, 5.0, text=figure_text)
        # bullets (right)
        bullet_box = slide.shapes.add_textbox(Inches(7.4), Inches(1.7), Inches(5.4), Inches(5.0))
        tf = bullet_box.text_frame
        tf.word_wrap = True
        tf.margin_top = Emu(0)
        for i, raw in enumerate(bullets):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            # Parse **...** as highlighted (orange bold)
            segments = re.split(r"(\*\*[^*]+\*\*)", raw)
            p.text = ""  # start empty, populate via runs
            first_run = True
            for seg in segments:
                if not seg:
                    continue
                if first_run:
                    run = p.add_run()
                    p.text = seg  # assign text once on first run
                    first_run = False
                else:
                    run = p.add_run()
                    run.text = seg
                run.font.name = FONT
                run.font.size = Pt(20)
                if seg.startswith("**") and seg.endswith("**"):
                    run.font.bold = True
                    run.font.color.rgb = OKABE_ORANGE
                else:
                    run.font.color.rgb = TEXT_DARK
            p.space_after = Pt(8)

    # ----- 4. two-column (2 figure placeholders + captions) -----
    def add_two_column(self, title, left_caption, right_caption,
                       left_figure_text="[Figure A]", right_figure_text="[Figure B]"):
        slide = self.prs.slides.add_slide(self.blank)
        # title
        set_text(
            slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(12.1), Inches(0.8)).text_frame,
            [(title, {"size_pt": 28, "color": TEXT_DARK, "bold": True})],
            size_pt=28, color=TEXT_DARK, bold=True,
        )
        add_accent_bar(slide, 0.6, 1.2, width_in=0.6)
        # left column
        add_placeholder(slide, 0.6, 1.7, 5.9, 4.2, text=left_figure_text)
        set_text(
            slide.shapes.add_textbox(Inches(0.6), Inches(6.05), Inches(5.9), Inches(0.6)).text_frame,
            [(left_caption, {"size_pt": 14, "color": TEXT_DARK, "italic": True})],
            size_pt=14, color=TEXT_DARK, italic=True, align=PP_ALIGN.CENTER,
        )
        # right column
        add_placeholder(slide, 6.8, 1.7, 5.9, 4.2, text=right_figure_text)
        set_text(
            slide.shapes.add_textbox(Inches(6.8), Inches(6.05), Inches(5.9), Inches(0.6)).text_frame,
            [(right_caption, {"size_pt": 14, "color": TEXT_DARK, "italic": True})],
            size_pt=14, color=TEXT_DARK, italic=True, align=PP_ALIGN.CENTER,
        )

    # ----- 5. closing -----
    def add_closing(self, main, sub=None, contact=None):
        slide = self.prs.slides.add_slide(self.blank)
        add_accent_bar(slide, 6.17, 2.9, width_in=1.0)
        set_text(
            slide.shapes.add_textbox(Inches(0.5), Inches(3.2), Inches(12.3), Inches(1.4)).text_frame,
            [(main, {"size_pt": 60, "color": TEXT_DARK, "bold": True})],
            size_pt=60, color=TEXT_DARK, bold=True, align=PP_ALIGN.CENTER,
        )
        if sub:
            set_text(
                slide.shapes.add_textbox(Inches(0.5), Inches(4.7), Inches(12.3), Inches(0.6)).text_frame,
                [(sub, {"size_pt": 24, "color": TEXT_MUTED})],
                size_pt=24, color=TEXT_MUTED, align=PP_ALIGN.CENTER,
            )
        if contact:
            set_text(
                slide.shapes.add_textbox(Inches(0.5), Inches(5.7), Inches(12.3), Inches(0.5)).text_frame,
                [(contact, {"size_pt": 18, "color": OKABE_GRAY, "italic": True})],
                size_pt=18, color=OKABE_GRAY, italic=True, align=PP_ALIGN.CENTER,
            )

    # ----- save -----
    def save(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(path)
        size_kb = os.path.getsize(path) / 1024
        print(f"Saved: {path}  ({size_kb:.1f} KB)")
        return path


# ====== Demo: 12-slide ResNet conference talk in .pptx ======
if __name__ == "__main__":
    out_dir = Path(__file__).parent / "out"
    out_dir.mkdir(exist_ok=True)

    d = Deck(title="ResNet — Deep Residual Learning")

    # 1. Cover
    d.add_cover(
        venue="NeurIPS 2026  Oral",
        title="Deep Residual Learning for Image Recognition",
        authors="Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
        affiliation="Microsoft Research",
        date="December 10, 2015",
    )
    # 2. one-idea
    d.add_one_idea(
        title="Deeper networks are harder to train",
        bullets=[
            "Naive stacking of layers: 56-layer plain net has **higher training error** than 20-layer",
            "Not overfitting — this is an optimization problem",
            "Vanishing gradient? No — deeper plain net still converges",
            "**Our hypothesis**: explicit reformulation makes deep networks easier to optimize",
        ],
        figure_text="[Figure 1: training error (left) and test error (right) on CIFAR-10 — 20 vs 56 layers, plain vs residual]",
    )
    # 3. one-idea
    d.add_one_idea(
        title="The degradation problem is not overfitting",
        bullets=[
            "On CIFAR-10, 56-layer plain net has **higher training error** than 20-layer plain net",
            "Same training set, same optimization, same architecture family",
            "The deeper plain net cannot even reach the same training loss",
            "This is an **optimization problem**, not a generalization problem",
        ],
        figure_text="[Figure 2: deeper plain net has higher training error, not test error]",
    )
    # 4. one-idea
    d.add_one_idea(
        title="Our solution: residual learning",
        bullets=[
            "Instead of learning H(x), let layers learn the residual **F(x) = H(x) - x**",
            "If optimal is close to identity, residual is easier to learn",
            "Reformulate layer as **y = F(x, {W_i}) + x**",
            "Implemented via **shortcut connection** (identity mapping)",
        ],
        figure_text="[Figure 3: residual block diagram — conv + conv + shortcut add]",
    )
    # 5. one-idea
    d.add_one_idea(
        title="ResNet block design",
        bullets=[
            "**2-layer block** for shallower ResNets (34, 50)",
            "**3-layer bottleneck block** for very deep (101, 152)",
            "Downsampling via stride-2 conv at the start of stages",
            "**Batch normalization** after every conv + before ReLU",
        ],
        figure_text="[Diagram: identity block vs bottleneck block architecture]",
    )
    # 6. one-idea
    d.add_one_idea(
        title="ImageNet: 3.57% top-5 error",
        bullets=[
            "ResNet-152: 8x deeper than VGG-19, **lower complexity**",
            "3.57% top-5 error on ImageNet test set",
            "**Won 1st place** at ILSVRC 2015 classification",
            "Single-model result, no ensembling tricks",
        ],
        figure_text="[Table 1: ResNet-152 vs VGG-19, GoogLeNet, PReLU-net — top-1 and top-5 accuracy]",
    )
    # 7. one-idea
    d.add_one_idea(
        title="Ablation: depth matters (with residuals)",
        bullets=[
            "Plain networks: depth 18 → 34 → 50, training error **increases** (degradation)",
            "ResNets: same depth, training error **decreases monotonically**",
            "Residual connection makes deep networks optimizable again",
            "Even 1202-layer ResNet trains (overfits on CIFAR but no degradation)",
        ],
        figure_text="[Figure 6: training error vs #layers for plain vs ResNet, on CIFAR-10]",
    )
    # 8. two-column
    d.add_two_column(
        title="Comparison to prior SOTA",
        left_caption="ResNet-152: 4x lower complexity than VGG-19, higher top-5 accuracy.",
        right_caption="Single-model result beats all prior ILSVRC 2014 winners.",
        left_figure_text="[Bar chart: top-1/top-5 error for ResNet-152 vs VGG-19 vs GoogLeNet]",
        right_figure_text="[Table: ILSVRC 2015 leaderboard]",
    )
    # 9. one-idea
    d.add_one_idea(
        title="Generalization to other tasks",
        bullets=[
            "**Faster R-CNN + ResNet-101**: 1st in ImageNet detection, ImageNet localization, COCO detection, COCO segmentation (ILSVRC 2015 / COCO 2015)",
            "**Deep Residual Tracker** for video object tracking",
            "Same idea applies wherever deep networks are useful",
            "ResNet became the **default backbone** for downstream tasks 2016+",
        ],
        figure_text="[Table: COCO 2015 leaderboard with ResNet-101 winning 6 categories]",
    )
    # 10. one-idea
    d.add_one_idea(
        title="Limitations",
        bullets=[
            "Very deep ResNets (>200 layers) show **diminishing returns**",
            "Training requires **careful initialization** + batch normalization",
            "Residual connection is **not the only way** (DenseNet, ResNeXt, etc. emerged later)",
            "Computational cost still high for edge deployment",
        ],
        figure_text="[Chart: accuracy vs depth plateauing past 152 layers]",
    )
    # 11. one-idea
    d.add_one_idea(
        title="Take-home: depth matters, residuals help",
        bullets=[
            "**Deeper networks** should be more powerful — but naive stacking fails (degradation)",
            "**Residual connections** fix the degradation problem",
            "Implementation is **simple** (1-line addition); the insight is the work",
            "ResNet remains the **default backbone** a decade later",
        ],
        figure_text="[Side-by-side: error curve plain vs ResNet, marked takeaways]",
    )
    # 12. closing
    d.add_closing(
        main="Thanks!",
        sub="Code at github.com/kaiminghe/resnet",
        contact="kaiminghe@microsoft.com",
    )

    out = d.save(str(out_dir / "resnet_talk.pptx"))

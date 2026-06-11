#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Shared python-pptx builder for deck-page templates.

Same design tokens as the HTML templates (Okabe-Ito colors, Helvetica, 16:9).
Output: a real .pptx file editable in PowerPoint, Keynote, WPS, Google Slides.

Usage:
    from templates_pptx import build_cover, build_one_idea, ...
    prs = Presentation()
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    build_cover(slide,
        venue="NeurIPS 2026 · Oral",
        title="Deep Residual Learning for Image Recognition",
        authors="Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
        affiliation="Microsoft Research",
        date="December 10, 2015")
    prs.save("out.pptx")
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# === Okabe-Ito 色盲安全色 ===
OKABE_BLUE   = RGBColor(0, 114, 178)
OKABE_ORANGE = RGBColor(213, 94, 0)
OKABE_GREEN  = RGBColor(0, 158, 115)
OKABE_GRAY   = RGBColor(153, 153, 153)
OKABE_RED    = RGBColor(204, 121, 167)  # purple/magenta, used for highlight

TEXT_DARK   = RGBColor(26, 26, 26)
TEXT_MUTED   = RGBColor(102, 102, 102)
ACCENT_BG    = RGBColor(248, 249, 250)  # light gray for figure boxes

FONT = "Helvetica"

# === 16:9 slide dimensions ===
SLIDE_W = Inches(13.33)
SLIDE_H = Inches(7.5)

# 4 内边距 (跟 HTML 模板一致)
MARGIN = Inches(0.83)
INNER_W = Inches(13.33 - 0.83 * 2)  # ~11.67 in


def new_presentation():
    """Create a new 16:9 presentation"""
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H
    return prs


def new_slide(prs):
    """Add a blank slide"""
    return prs.slides.add_slide(prs.slide_layouts[6])


def add_textbox(slide, x, y, w, h, text, *, font_size=18, bold=False, italic=False,
                color=TEXT_DARK, font=FONT, align=PP_ALIGN.LEFT, margin=0):
    """Add a textbox with single paragraph"""
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.margin_top = margin
    tf.margin_bottom = margin
    tf.margin_left = margin
    tf.margin_right = margin
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.text = text
    if p.runs:
        r = p.runs[0]
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
        r.font.name = font
    return tb


def add_paragraph(tf, text, *, font_size=18, bold=False, italic=False,
                  color=TEXT_DARK, font=FONT, bullet=True, level=0):
    """Add a paragraph to existing textbox"""
    p = tf.add_paragraph()
    p.text = text
    p.level = level
    if p.runs:
        r = p.runs[0]
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
        r.font.name = font
    return p


def add_accent_bar(slide, x, y, w, h, color=OKABE_BLUE):
    """Add a horizontal accent line"""
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    bar.line.fill.background()  # no border
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    return bar


def add_figure_box(slide, x, y, w, h, placeholder_text="[Figure here]"):
    """Add a gray-bordered box with placeholder text (user replaces with their figure)"""
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    box.line.color.rgb = OKABE_GRAY
    box.line.width = Pt(1)
    box.fill.solid()
    box.fill.fore_color.rgb = ACCENT_BG
    # placeholder text centered
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    p.text = placeholder_text
    if p.runs:
        r = p.runs[0]
        r.font.size = Pt(16)
        r.font.italic = True
        r.font.color.rgb = OKABE_GRAY
        r.font.name = FONT
    return box


# === 5 个 deck-page 模板的 pptx 实现 ===

def build_cover(slide, *, venue, title, authors, affiliation, date, lang="en"):
    """Cover slide: venue, title, authors, affiliation, date"""
    # accent bar (top)
    add_accent_bar(slide, MARGIN, Inches(1.5), Inches(1.0), Inches(0.05))

    # venue
    add_textbox(slide, MARGIN, Inches(1.7), INNER_W, Inches(0.6),
                venue, font_size=18, bold=True, color=OKABE_BLUE)

    # title (largest, multi-line ok)
    add_textbox(slide, MARGIN, Inches(2.4), INNER_W, Inches(2.0),
                title, font_size=36, bold=True, color=TEXT_DARK)

    # authors
    add_textbox(slide, MARGIN, Inches(4.6), INNER_W, Inches(0.7),
                authors, font_size=20, color=TEXT_DARK)

    # affiliation
    add_textbox(slide, MARGIN, Inches(5.2), INNER_W, Inches(0.5),
                affiliation, font_size=16, italic=True, color=TEXT_MUTED)

    # date
    add_textbox(slide, MARGIN, Inches(5.9), INNER_W, Inches(0.5),
                date, font_size=14, color=OKABE_GRAY)


def build_section_header(slide, *, title, subtitle=""):
    """Section divider: big title + optional subtitle"""
    # accent line
    add_accent_bar(slide, Inches(6.16), Inches(3.0), Inches(1.0), Inches(0.05))

    # title
    add_textbox(slide, Inches(2.0), Inches(3.2), Inches(9.33), Inches(1.0),
                title, font_size=48, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)

    # subtitle
    if subtitle:
        add_textbox(slide, Inches(2.0), Inches(4.4), Inches(9.33), Inches(0.6),
                    subtitle, font_size=18, italic=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)


def build_one_idea(slide, *, title, bullets, figure_placeholder="[Figure here]"):
    """One-idea slide: title + left figure box + right bullets"""
    # title
    add_textbox(slide, MARGIN, Inches(0.6), INNER_W, Inches(0.6),
                title, font_size=28, bold=True, color=TEXT_DARK)
    # accent bar
    add_accent_bar(slide, MARGIN, Inches(1.2), Inches(0.5), Inches(0.03))

    # left figure box
    fig_w = Inches(6.5)
    fig_h = Inches(5.0)
    fig_x = MARGIN
    fig_y = Inches(1.7)
    add_figure_box(slide, fig_x, fig_y, fig_w, fig_h, figure_placeholder)

    # right bullets
    right_x = Inches(8.0)
    right_w = Inches(4.5)
    right_y = Inches(1.9)
    right_h = Inches(5.0)
    tb = slide.shapes.add_textbox(right_x, right_y, right_w, right_h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = 0
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = "▸ " + bullet
        p.space_after = Pt(12)
        if p.runs:
            r = p.runs[0]
            r.font.size = Pt(18)
            r.font.color.rgb = TEXT_DARK
            r.font.name = FONT


def build_two_column(slide, *, title, column_a_text, column_b_text,
                    column_a_placeholder="[Figure A]", column_b_placeholder="[Figure B]"):
    """Two-column slide: title + 2 figure-box / text columns side by side"""
    # title
    add_textbox(slide, MARGIN, Inches(0.6), INNER_W, Inches(0.6),
                title, font_size=28, bold=True, color=TEXT_DARK)
    add_accent_bar(slide, MARGIN, Inches(1.2), Inches(0.5), Inches(0.03))

    # split width
    col_w = (Inches(13.33) - MARGIN * 2 - Inches(0.3)) / 2  # 5.85 in each
    col_y = Inches(1.7)
    col_h = Inches(5.0)

    # left column
    add_figure_box(slide, MARGIN, col_y, col_w, Inches(3.5), column_a_placeholder)
    add_textbox(slide, MARGIN, Inches(5.4), col_w, Inches(0.7),
                column_a_text, font_size=14, italic=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)

    # right column
    right_x = MARGIN + col_w + Inches(0.3)
    add_figure_box(slide, right_x, col_y, col_w, Inches(3.5), column_b_placeholder)
    add_textbox(slide, right_x, Inches(5.4), col_w, Inches(0.7),
                column_b_text, font_size=14, italic=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)


def build_closing(slide, *, main="Thanks! Questions?", sub="", contact=""):
    """Closing slide: big main + sub + contact"""
    add_accent_bar(slide, Inches(6.16), Inches(2.5), Inches(1.0), Inches(0.05))

    add_textbox(slide, Inches(1.0), Inches(2.8), Inches(11.33), Inches(1.5),
                main, font_size=60, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)

    if sub:
        add_textbox(slide, Inches(1.0), Inches(4.5), Inches(11.33), Inches(0.6),
                    sub, font_size=22, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

    if contact:
        add_textbox(slide, Inches(1.0), Inches(6.0), Inches(11.33), Inches(0.5),
                    contact, font_size=18, italic=True, color=OKABE_GRAY, align=PP_ALIGN.CENTER)


# === Convenience: build complete decks ===

def build_lab_meeting_deck(out_path):
    """8-slide lab meeting deck (ResNet-themed example)"""
    prs = new_presentation()
    # Slide 1: Cover
    s = new_slide(prs)
    build_cover(s,
        venue="Lab Meeting · December 2026",
        title="ResNet-50 Reproduction: 2-Week Progress",
        authors="[Your Name]",
        affiliation="[Your Lab]",
        date="December 9, 2026")
    # Slide 2-7: one-idea
    titles_bullets = [
        ("Why depth matters: ImageNet degradation problem",
         ["56-layer plain net has higher training error than 20-layer",
          "Not overfitting — this is optimization, not generalization",
          "Vanishing gradient? No — deeper plain net still converges"]),
        ("ResNet: residual learning framework",
         ["Reformulate layer as y = F(x, W) + x",
          "Shortcut connection: identity mapping is preserved",
          "152-layer ResNet trains successfully"]),
        ("My 2-week progress: ResNet-50 reproduction",
         ["Trained 90 epochs on ImageNet-1K",
          "Top-1 accuracy: 75.4% (paper reports 76.2%)",
          "Hyperparameters followed the original paper"]),
        ("Main result: 75.4% top-1 on ImageNet",
         ["76.2% paper → 75.4% mine (0.8 pt gap)",
          "Reproduced most ablations",
          "100-layer init issue remains"]),
        ("My small twist: better init for 100-layer",
         ["Modified init helps but not enough",
          "Question: is the issue elsewhere?",
          "Need 1 more week"]),
    ]
    for title, bullets in titles_bullets:
        s = new_slide(prs)
        build_one_idea(s, title=title, bullets=bullets,
                       figure_placeholder="[Figure / Table here]")
    # Slide 7: section-header for Q&A
    s = new_slide(prs)
    build_section_header(s, title="Open questions for the lab",
                        subtitle="3 specific questions on the next slide")
    # Slide 8: 3 questions
    s = new_slide(prs)
    build_one_idea(s,
        title="Discussion: 3 specific questions",
        bullets=["Reproducing the 0.8 pt gap: hyperparams or data?",
                 "100-layer init: should I be more careful, or move on?",
                 "Time budget: close this gap first, or move to ResNeXt?"],
        figure_placeholder="[optional: any supporting chart]")
    prs.save(out_path)
    return prs


def build_conference_talk_deck(out_path, theme="resnet"):
    """12-slide conference talk deck (ResNet-themed example)"""
    prs = new_presentation()
    s = new_slide(prs)
    build_cover(s,
        venue="NeurIPS 2016 · Best Paper Award",
        title="Deep Residual Learning for Image Recognition",
        authors="Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
        affiliation="Microsoft Research",
        date="December 10, 2015")
    slides = [
        ("Deeper networks are harder to train",
         ["Naively stacking layers: 56-layer > 20-layer training error",
          "Not overfitting — this is optimization, not generalization",
          "Our hypothesis: identity shortcut solves this"]),
        ("The degradation problem",
         ["On CIFAR-10, 56-layer plain net has higher training error than 20-layer",
          "Same training set, same optimization, deeper net",
          "We call this the degradation problem"]),
        ("Our solution: residual learning",
         ["Learn residual F(x) = H(x) - x, not H(x) directly",
          "Identity shortcut: F(x) + x",
          "If optimal mapping is close to identity, F is small"]),
        ("ResNet block design",
         ["2-layer block for ResNet-18/34",
          "Bottleneck block (1x1, 3x3, 1x1) for ResNet-50/101/152",
          "Both have identity shortcut"]),
        ("ImageNet results: 3.57% top-5 error",
         ["152-layer ResNet outperforms VGG/GoogLeNet/PReLU-net",
          "8x deeper than VGG, lower complexity",
          "Ensemble of 6 models: 3.57% top-5 error"]),
        ("Ablation: depth matters",
         ["Plain: 18 → 34 → 50, training error increases",
          "ResNet: 18 → 34 → 50 → 101 → 152, training error decreases",
          "Residual connections enable deep optimization"]),
        ("Comparison to prior SOTA",
         ["ResNet-152: 4.49% top-5 vs VGG-19: 7.32%",
          "Lower model complexity than VGG",
          "Won 1st place ILSVRC 2015 classification"]),
        ("Generalization: detection & segmentation",
         ["Faster R-CNN + ResNet-101: 1st place ImageNet detection",
          "1st place ImageNet localization, COCO detection, COCO segmentation",
          "Same idea works across tasks"]),
        ("Limitations",
         ["Requires careful init + batch norm at extreme depth",
          "Diminishing returns beyond 200 layers",
          "But for 50-152 layers, improvement is consistent"]),
        ("Take-home",
         ["Depth matters — deeper networks should be more powerful",
          "Naive stacking fails — degradation problem",
          "Residual connections fix this — simple + effective"]),
    ]
    for title, bullets in slides:
        s = new_slide(prs)
        build_one_idea(s, title=title, bullets=bullets,
                       figure_placeholder="[Figure / Table here]")
    s = new_slide(prs)
    build_closing(s,
        main="Thanks! Questions?",
        sub="Code at github.com",
        contact="Contact: kaiminghe@microsoft.com")
    prs.save(out_path)
    return prs


def build_thesis_defense_deck(out_path):
    """25-slide thesis defense deck (AlphaFold 1 themed example, simplified)"""
    prs = new_presentation()
    s = new_slide(prs)
    build_cover(s,
        venue="PhD Defense · 2026",
        title="Protein Structure Prediction with AlphaFold",
        authors="[Your Name]",
        affiliation="[University] · [Lab]",
        date="[Defense Date]")
    s = new_slide(prs)
    build_section_header(s, title="Outline", subtitle="Background → Method → Results → Discussion → Contributions")
    # 5 section dividers + 5 one-idea per section = 5+5*3+5+3 = 23 more
    parts = [
        ("Part 1: Background", [
            ("Why protein structure matters", ["Drug discovery: 70% of new drugs target proteins", "Understanding disease mechanisms"]),
            ("Prior methods: homology modeling", ["Requires similar known structure", "Fails for novel folds (30% of human proteome)"]),
            ("What was unsolved: de novo accuracy", ["No prior method achieves < 4 Å on CASP14 hardest targets", "Goal: sub-angstrom accuracy"]),
        ]),
        ("Part 2: Method", [
            ("Our overall framework", ["Input: MSA + template", "Evoformer: 48 blocks, axial attention", "Structure module: 3D coordinates"]),
            ("Evoformer block", ["2D + 3D attention in one block", "Triangle inequality, triangle multiplicative updates"]),
            ("Structure module", ["Invariant point attention (IPA)", "Recycling: 3 rounds"]),
            ("Training details", ["128 TPU v3 cores, 7 days", "Self-distillation + MSA subsampling"]),
        ]),
        ("Part 3: Results", [
            ("CASP14 results", ["Median backbone accuracy: 0.96 Å (vs 4.4 Å prior)", "87% of Ca within 1 Å"]),
            ("Per-residue accuracy", ["0.85 Å on hardest targets", "Side chains: 88% correct vs 50% prior"]),
            ("Comparison to prior SOTA", ["Outperforms all prior methods by 2-3x"]),
            ("Ablation: each module matters", ["Evoformer: -10% accuracy without", "Recycling: -5%"]),
        ]),
        ("Part 4: Discussion", [
            ("Limitation 1: training data is PDB", ["PDB has bias toward solved structures", "Membrane proteins underrepresented"]),
            ("Limitation 2: compute cost", ["128 TPU × 7 days = expensive"]),
            ("Future directions", ["AlphaFold 2/3 already address this"]),
        ]),
        ("Part 5: Contributions", [
            ("My publications (PhD period)", ["Jumper et al. Nature 2021", "Senior et al. Nat Methods 2019", "3 other first-author works"]),
        ]),
    ]
    for part_title, part_slides in parts:
        s = new_slide(prs)
        build_section_header(s, title=part_title)
        for slide_title, bullets in part_slides:
            s = new_slide(prs)
            build_one_idea(s, title=slide_title, bullets=bullets,
                           figure_placeholder="[Figure / Table here]")
    s = new_slide(prs)
    build_closing(s, main="Thanks! Questions?",
                  sub="[5 papers during PhD]",
                  contact="[Your contact]")
    prs.save(out_path)
    return prs


def build_funding_pitch_deck(out_path):
    """10-slide funding pitch deck (NSFC youth fund themed example)"""
    prs = new_presentation()
    s = new_slide(prs)
    build_cover(s,
        venue="NSFC Youth Fund · 2027 Application",
        title="Fast Diffusion-Based Medical Image Denoising",
        authors="[Your Name]",
        affiliation="[Your Institution]",
        date="[Application Date]")
    slides = [
        ("The problem: medical image denoising is slow",
         ["CT/MRI denoising takes minutes with diffusion models",
          "Unusable in real-time clinical workflow",
          "Current SOTA speed: 10 sec / image"]),
        ("Why it matters: clinical impact",
         ["CT radiation dose: 200-1000 mGy per scan",
          "Real-time denoising → lower dose → safer for children/pregnant women"]),
        ("Our vision: real-time denoising (< 1 sec)",
         ["100x speedup over current diffusion SOTA",
          "Maintain accuracy within 0.1 dB of best quality"]),
        ("Our team: 3 PIs + 2 postdocs + 1 PhD",
         ["PI 1: medical imaging (10 yrs exp)",
          "PI 2: diffusion models (8 yrs exp)",
          "PI 3: clinical radiology (15 yrs exp)"]),
        ("Method 1: flow-matching fast sampling",
         ["1-step generation (vs 100-step DDPM)",
          "Quality: 0.05 dB below DDPM",
          "Speed: 50x faster than DDPM on ImageNet"]),
        ("Method 2: clinical-aware timestep",
         ["Adapt number of steps to noise level",
          "Low noise → 1 step; high noise → 4 steps",
          "Average speedup: 100x"]),
        ("Expected impact & deliverables",
         ["3 papers (1 NeurIPS, 1 MICCAI, 1 TMI)",
          "1 open-source dataset (10k clinical CT scans)",
          "1 system demo at 2 hospitals"]),
        ("Budget & 3-year timeline",
         ["Total: 80 万 RMB",
          "Year 1: algorithm (30 万)",
          "Year 2: clinical validation (30 万)",
          "Year 3: deployment (20 万)"]),
    ]
    for title, bullets in slides:
        s = new_slide(prs)
        build_one_idea(s, title=title, bullets=bullets,
                       figure_placeholder="[Figure / Diagram here]")
    s = new_slide(prs)
    build_closing(s, main="Thanks! Looking forward to your feedback",
                  sub="Code & data will be open-sourced",
                  contact="[Your contact]")
    prs.save(out_path)
    return prs

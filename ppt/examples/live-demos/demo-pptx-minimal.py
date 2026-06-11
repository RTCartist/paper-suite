#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Minimal test: can python-pptx create a .pptx with our design tokens?
(Okabe-Ito colors, Helvetica 28pt title, etc.)
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# 16:9 slide
prs = Presentation()
prs.slide_width = Inches(13.33)   # 13.33 in
prs.slide_height = Inches(7.5)    # 7.5 in

# Okabe-Ito palette
OKABE_BLUE = RGBColor(0, 114, 178)
OKABE_ORANGE = RGBColor(213, 94, 0)
OKABE_GRAY = RGBColor(153, 153, 153)
TEXT_DARK = RGBColor(26, 26, 26)
TEXT_MUTED = RGBColor(102, 102, 102)

blank = prs.slide_layouts[6]  # blank

# === SLIDE 1: Cover ===
slide = prs.slides.add_slide(blank)

# accent bar (top)
bar = slide.shapes.add_shape(1, Inches(0.83), Inches(1.5), Inches(1.0), Inches(0.05))
bar.line.fill.background()
bar.fill.solid()
bar.fill.fore_color.rgb = OKABE_BLUE

# Venue
tb = slide.shapes.add_textbox(Inches(0.83), Inches(1.7), Inches(11), Inches(0.6))
tf = tb.text_frame
tf.margin_top = 0
p = tf.paragraphs[0]
p.text = "NeurIPS 2026  Oral"
p.runs[0].font.size = Pt(20)
p.runs[0].font.bold = True
p.runs[0].font.color.rgb = OKABE_BLUE
p.runs[0].font.name = "Helvetica"

# Title
tb = slide.shapes.add_textbox(Inches(0.83), Inches(2.3), Inches(11), Inches(2))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Deep Residual Learning for Image Recognition"
p.runs[0].font.size = Pt(36)
p.runs[0].font.bold = True
p.runs[0].font.color.rgb = TEXT_DARK
p.runs[0].font.name = "Helvetica"

# Authors
tb = slide.shapes.add_textbox(Inches(0.83), Inches(4.5), Inches(11), Inches(0.6))
tf = tb.text_frame
p = tf.paragraphs[0]
p.text = "Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun"
p.runs[0].font.size = Pt(20)
p.runs[0].font.color.rgb = TEXT_DARK
p.runs[0].font.name = "Helvetica"

# Affiliation
tb = slide.shapes.add_textbox(Inches(0.83), Inches(5.0), Inches(11), Inches(0.5))
tf = tb.text_frame
p = tf.paragraphs[0]
p.text = "Microsoft Research"
p.runs[0].font.size = Pt(16)
p.runs[0].font.italic = True
p.runs[0].font.color.rgb = TEXT_MUTED
p.runs[0].font.name = "Helvetica"

# Date
tb = slide.shapes.add_textbox(Inches(0.83), Inches(5.6), Inches(11), Inches(0.4))
tf = tb.text_frame
p = tf.paragraphs[0]
p.text = "December 10, 2015"
p.runs[0].font.size = Pt(14)
p.runs[0].font.color.rgb = OKABE_GRAY
p.runs[0].font.name = "Helvetica"

# Save
import os
script_dir = os.path.dirname(os.path.abspath(__file__))
out_dir = os.path.join(script_dir, "out")
os.makedirs(out_dir, exist_ok=True)
out = os.path.join(out_dir, "resnet_minimal.pptx")
prs.save(out)
print(f"Saved: {out}  ({os.path.getsize(out)/1024:.1f} KB)")
print()
print("User can open in PowerPoint / Keynote / WPS / Google Slides and edit.")

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
verify_fixes.py - End-to-end smoke test for the P0-P2 fixes in paper-suite/ppt.

Asserts:
  1. gen_deck_pptx.py renders a full multi-slide deck from outline.json
  2. Each slide's text content is the REAL user-typed text (not placeholder keys)
  3. CJK text triggers the Microsoft YaHei font fallback
  4. --figure embeds an actual picture shape (not a gray placeholder rectangle)
  5. html_to_pptx.py renders a filled HTML slide correctly
  6. The deck opens cleanly with python-pptx (sanity round-trip)
"""
import io
import json
import subprocess
import sys
from pathlib import Path

# Force UTF-8 stdout/stderr so CJK prints don't blow up on Windows GBK.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from PIL import Image, ImageDraw  # noqa: E402
from pptx import Presentation  # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)

# --- 1. Make a fake figure PNG so we can verify the picture embed path ---
def make_figure(path: Path, label: str):
    img = Image.new("RGB", (800, 500), color="white")
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, 790, 490], outline=(0, 114, 178), width=4)
    d.text((40, 220), label, fill=(0, 114, 178))
    img.save(path)


make_figure(OUT / "fig_curve.png", "Training curve (fake)")
make_figure(OUT / "fig_ours.png", "Our method (fake)")
make_figure(OUT / "fig_sota.png", "Prior SOTA (fake)")

# --- 2. Build a demo outline.json (CJK + English + real figures) ---
outline = [
    {
        "layout": "cover",
        "venue": "NeurIPS 2026 . Oral",
        "title": "Deep Residual Learning for Image Recognition",
        "authors": "Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun",
        "affiliation": "Microsoft Research",
        "date": "December 10, 2015",
    },
    {
        "layout": "section_header",
        "section": "深度残差学习动机",
        "subtitle": "为什么更深的网络反而更难训练",
    },
    {
        "layout": "one_idea",
        "title": "Deeper networks are harder to train",
        "bullets": [
            "56-layer plain net has higher training error than 20-layer",
            "Not overfitting - this is optimization, not generalization",
            "[highlight] Residual connection solves this",
            "Plain vs residual: 34-layer converges, 34-layer plain does not",
        ],
        "figure": str(OUT / "fig_curve.png"),
        "figure_desc": "Training error vs. depth",
    },
    {
        "layout": "two_column",
        "title": "我们方法 vs 之前的 SOTA (3 个 benchmark)",
        "figure_a": str(OUT / "fig_ours.png"),
        "figure_b": str(OUT / "fig_sota.png"),
        "figure_a_desc": "Our method",
        "figure_b_desc": "Prior best",
    },
    {
        "layout": "closing",
        "main": "Thanks! Questions?",
        "sub": "Code: github.com/kaiminghe/resnet",
        "contact": "kaiming@microsoft.com",
    },
]

outline_path = OUT / "demo_outline.json"
outline_path.write_text(json.dumps(outline, indent=2, ensure_ascii=False), encoding="utf-8")

# --- 3. Render the deck via gen_deck_pptx.py ---
deck_pptx = OUT / "demo_deck.pptx"
gen_script = ROOT.parent.parent / "skills" / "deck-page" / "tools" / "gen_deck_pptx.py"
print("Using:", gen_script)
print("Outline:", outline_path)
result = subprocess.run(
    [sys.executable, "-X", "utf8", str(gen_script), str(outline_path), str(deck_pptx)],
    capture_output=True,
)
stdout = result.stdout.decode("utf-8", errors="replace")
stderr = result.stderr.decode("utf-8", errors="replace")
print("STDOUT:", stdout)
if result.returncode != 0:
    print("STDERR:", stderr)
    sys.exit("gen_deck_pptx.py failed (rc=%d)" % result.returncode)
assert deck_pptx.exists(), "Deck not written: %s" % deck_pptx

# --- 4. Round-trip the .pptx and assert real content + picture embedding ---
p = Presentation(deck_pptx)
print()
print("=== Loaded deck: %d slides, %.2f x %.2f in ===" % (
    len(p.slides), p.slide_width/914400, p.slide_height/914400,
))
assert len(p.slides) == 5, "Expected 5 slides, got %d" % len(p.slides)
assert abs(p.slide_width/914400 - 13.33) < 0.01, "slide_width != 13.33"
assert abs(p.slide_height/914400 - 7.5) < 0.01, "slide_height != 7.5"


def all_text(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
    return "\n".join(out)


# --- Cover (English, real content)
slide1_text = all_text(p.slides[0])
print()
print("--- Slide 1 (cover) text ---")
print(slide1_text)
assert "NeurIPS 2026" in slide1_text, "venue missing"
assert "Deep Residual Learning" in slide1_text, "title missing"
assert "Kaiming He" in slide1_text, "authors missing"
assert "Microsoft Research" in slide1_text, "affiliation missing"
for leak in ["[Paper Title]", "[Authors]", "[Affiliation]", "[Venue / Talk Type", "[Date]"]:
    assert leak not in slide1_text, "Placeholder leaked: %r in cover" % leak

# --- Section header (CJK, font fallback)
slide2_text = all_text(p.slides[1])
print()
print("--- Slide 2 (section_header, CJK) text ---")
print(slide2_text)
assert "深度残差学习动机" in slide2_text, "CJK section title missing"
cjk_run = None
for sh in p.slides[1].shapes:
    if sh.has_text_frame and "深度" in sh.text_frame.text:
        for para in sh.text_frame.paragraphs:
            for r in para.runs:
                if "深度" in r.text:
                    cjk_run = r
                    break
            if cjk_run:
                break
    if cjk_run:
        break
assert cjk_run is not None, "CJK run not found"
print("CJK font name on run:", cjk_run.font.name)
assert cjk_run.font.name == "Microsoft YaHei", "Expected YaHei fallback, got %r" % cjk_run.font.name

# --- One-idea: real bullets + picture
slide3 = p.slides[2]
slide3_text = all_text(slide3)
print()
print("--- Slide 3 (one_idea) text ---")
print(slide3_text)
assert "Deeper networks are harder to train" in slide3_text
assert "56-layer plain net has higher training error" in slide3_text
assert "Residual connection solves this" in slide3_text
# Detect a picture shape (PICTURE = 13 in MSO_SHAPE)
picture_count = sum(1 for sh in slide3.shapes if sh.shape_type == 13)
print("Picture shapes on slide 3:", picture_count)
assert picture_count >= 1, "Expected at least 1 picture on one_idea slide"

# --- Two-column: 2 pictures
slide4 = p.slides[3]
pic4 = sum(1 for sh in slide4.shapes if sh.shape_type == 13)
print("Pictures on slide 4:", pic4)
assert pic4 >= 2, "Expected 2 pictures on two_column slide"

# --- Closing: real content
slide5_text = all_text(p.slides[4])
print()
print("--- Slide 5 (closing) text ---")
print(slide5_text)
assert "Thanks" in slide5_text
assert "github.com/kaiminghe/resnet" in slide5_text
assert "kaiming@microsoft.com" in slide5_text

# --- 5. Single-slide via html_to_pptx.py from a filled HTML ---
filled_html = OUT / "filled_cover.html"
filled_html.write_text("""<!DOCTYPE html><html><head><meta charset="UTF-8"></head><body>
<div class="slide">
  <div class="venue">CVPR 2026 - Poster</div>
  <div class="title">MAE: Masked Autoencoders Are Scalable Vision Learners</div>
  <div class="accent-bar"></div>
  <div class="authors">Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollar, Ross Girshick</div>
  <div class="affil">Meta AI / FAIR</div>
  <div class="date">December 2026</div>
</div>
</body></html>""", encoding="utf-8")
single_pptx = OUT / "single_cover.pptx"
html_script = gen_script.parent / "html_to_pptx.py"
result = subprocess.run(
    [sys.executable, "-X", "utf8", str(html_script), str(filled_html), str(single_pptx)],
    capture_output=True,
)
stdout = result.stdout.decode("utf-8", errors="replace")
stderr = result.stderr.decode("utf-8", errors="replace")
print()
print("html_to_pptx stdout:", stdout)
if result.returncode != 0:
    print("html_to_pptx stderr:", stderr)
    sys.exit("html_to_pptx.py failed")
assert single_pptx.exists()
p2 = Presentation(single_pptx)
assert len(p2.slides) == 1
t2 = all_text(p2.slides[0])
print("--- Single cover text ---")
print(t2)
assert "CVPR 2026" in t2
assert "MAE" in t2
assert "Ross Girshick" in t2
for leak in ["[Paper Title]", "[Authors]", "[Venue / Talk Type", "[Date]"]:
    assert leak not in t2, "html_to_pptx still leaking placeholder: %r" % leak

print()
print("=" * 60)
print("ALL ASSERTIONS PASSED")
print("=" * 60)
print("Deck:     %s  (%.1f KB)" % (deck_pptx, deck_pptx.stat().st_size/1024))
print("Single:   %s  (%.1f KB)" % (single_pptx, single_pptx.stat().st_size/1024))


# --- 6. Aspect-ratio invariant: figures MUST be scaled uniformly ---
print()
print("--- Aspect-ratio invariant check ---")
# fig_curve.png is 800x500 (aspect 1.6). The one_idea figure box is
# 6.5 x 4.8 in (aspect 1.354). After uniform scaling, picture must
# keep aspect 1.6 — i.e. letterboxed horizontally (longer box width
# than picture width), centered.
src_aspect = 800 / 500
for i, slide in enumerate(p.slides, 1):
    for sh in slide.shapes:
        if sh.shape_type == 13:  # PICTURE
            pic_w = sh.width / 914400
            pic_h = sh.height / 914400
            pic_aspect = pic_w / pic_h
            drift = abs(pic_aspect - src_aspect) / src_aspect
            print(
                "  slide %d picture: %.2f x %.2f in (aspect=%.3f, "
                "src=%.3f, drift=%.4f%%)"
                % (i, pic_w, pic_h, pic_aspect, src_aspect, drift * 100)
            )
            assert drift < 1e-3, (
                "Non-uniform scaling detected on slide %d: "
                "picture aspect %.3f != source aspect %.3f"
                % (i, pic_aspect, src_aspect)
            )
print("Aspect-ratio invariant holds on every embedded picture.")

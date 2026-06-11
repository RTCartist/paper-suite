#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
verify_v2.py — End-to-end test for the v0.2 expansion (6 new layouts + lint + checklist).

Builds a 12-slide conference-talk-style deck that uses every layout kind
at least once, then runs the linter and asserts no P0 findings.
"""
import io
import json
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

from PIL import Image, ImageDraw  # noqa: E402
from pptx import Presentation  # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
OUT.mkdir(exist_ok=True)

# --- 1. Fake figures for picture-embedding checks ---
def make_figure(path: Path, label: str):
    img = Image.new("RGB", (800, 500), color="white")
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, 790, 490], outline=(0, 114, 178), width=4)
    d.text((40, 220), label, fill=(0, 114, 178))
    img.save(path)

make_figure(OUT / "v2_arch.png",   "Architecture (fake)")
make_figure(OUT / "v2_curve.png",  "Loss curve (fake)")
make_figure(OUT / "v2_qual.png",   "Qualitative (fake)")
make_figure(OUT / "v2_prior.png",  "Prior SOTA (fake)")

# --- 2. 12-slide conference talk outline using every layout kind ---
outline = [
    {
        "layout": "cover",
        "venue": "NeurIPS 2026 . Oral",
        "title": "MAE: Masked Autoencoders Are Scalable Vision Learners",
        "authors": "Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollar, Ross Girshick",
        "affiliation": "Meta AI / FAIR",
        "date": "December 2026",
    },
    {
        "layout": "one_idea",
        "title": "Why self-supervised pretraining matters",
        "bullets": [
            "Labeled data is expensive; unlabeled is everywhere",
            "Mask-and-predict is a simple proxy for representation learning",
            "Scales linearly with model size and data size",
        ],
        "figure_desc": "Pretraining data growth (placeholder)",
    },
    {
        "layout": "section_header",
        "section": "Method",
    },
    {
        "layout": "pipeline",
        "title": "Masked autoencoder pipeline",
        "steps": [
            {"title": "Patchify", "desc": "Split image into 16x16 patches"},
            {"title": "Mask",     "desc": "Randomly mask 75% of patches"},
            {"title": "Encode",   "desc": "ViT encoder on visible patches"},
            {"title": "Decode",   "desc": "Small decoder reconstructs pixels"},
        ],
    },
    {
        "layout": "one_idea",
        "title": "Architecture details",
        "bullets": [
            "ViT-Large backbone, 304M params",
            "Asymmetric encoder/decoder",
            "Pixel-level MSE loss, normalized patches",
        ],
        "figure": str(OUT / "v2_arch.png"),
    },
    {
        "layout": "data_hero",
        "title": "Main result on ImageNet",
        "kpis": [
            {"value": "87.8%",  "label": "Top-1 fine-tuned", "delta": "+1.8 vs ViT-L"},
            {"value": "63.6%",  "label": "Top-1 linear probe", "delta": "+3.1 vs prior"},
            {"value": "304M",   "label": "Parameters", "delta": ""},
            {"value": "75%",    "label": "Mask ratio", "delta": ""},
        ],
        "takeaway": "Masked autoencoders scale: 87.8% fine-tuned, 63.6% linear probe.",
        "figure": str(OUT / "v2_curve.png"),
    },
    {
        "layout": "before_after",
        "title": "Prior self-supervised vs MAE",
        "before": {
            "label": "Prior self-supervised (e.g. SimCLR, MoCo)",
            "bullets": [
                "Contrastive: needs heavy augmentations",
                "Limited scale: small models only",
                "Linear-probe 60-75%",
            ],
        },
        "after": {
            "label": "MAE (ours)",
            "bullets": [
                "Reconstruction: minimal augmentations",
                "Scales: ViT-H / 1B params",
                "Linear-probe 76.6% / fine-tune 87.8%",
            ],
        },
    },
    {
        "layout": "one_idea",
        "title": "Ablation: mask ratio",
        "bullets": [
            "50% mask: 82.6% fine-tuned",
            "75% mask: 84.0% fine-tuned",
            "85% mask: 83.5% fine-tuned",
            "Sweet spot is 70-80%",
        ],
    },
    {
        "layout": "timeline",
        "title": "Project timeline",
        "events": [
            {"date": "2021-Q4", "title": "Initial ViT baseline", "desc": "supervised, 76.5%"},
            {"date": "2022-Q1", "title": "Tried masked pixel reconstruction", "desc": "first 80% result"},
            {"date": "2022-Q2", "title": "Scaled to ViT-H", "desc": "87.8% fine-tuned"},
            {"date": "2022-Q3", "title": "Paper submitted", "desc": "to arXiv, then CVPR 2022"},
        ],
    },
    {
        "layout": "figure_only",
        "title": "Qualitative reconstructions",
        "figure": str(OUT / "v2_qual.png"),
        "caption": "75% mask ratio, ViT-L encoder. Reconstructions look like the input at low frequency.",
    },
    {
        "layout": "quote",
        "quote": "Masked autoencoders scale: simple, fast, accurate.",
        "attribution": "He et al. 2022",
        "source": "CVPR 2022, best paper honorable mention",
    },
    {
        "layout": "closing",
        "main": "Thanks! Questions?",
        "sub": "Code: github.com/facebookresearch/mae",
        "contact": "kaiminghe@meta.com",
    },
]

outline_path = OUT / "v2_outline.json"
outline_path.write_text(json.dumps(outline, indent=2, ensure_ascii=False), encoding="utf-8")

# --- 3. Render the deck via gen_deck_pptx.py ---
deck_pptx = OUT / "v2_deck.pptx"
gen_script = ROOT.parent.parent / "skills" / "deck-page" / "tools" / "gen_deck_pptx.py"
print("Using:", gen_script)
result = subprocess.run(
    [sys.executable, "-X", "utf8", str(gen_script), str(outline_path), str(deck_pptx)],
    capture_output=True,
)
print(result.stdout.decode("utf-8", errors="replace"))
if result.returncode != 0:
    print("STDERR:", result.stderr.decode("utf-8", errors="replace"))
    sys.exit("gen_deck_pptx.py failed")
assert deck_pptx.exists()

# --- 4. Sanity round-trip ---
p = Presentation(deck_pptx)
print("=== Deck: %d slides, %.2f x %.2f in ===" % (
    len(p.slides), p.slide_width/914400, p.slide_height/914400,
))
assert len(p.slides) == 12, "Expected 12 slides"
assert abs(p.slide_width/914400 - 13.33) < 0.01
assert abs(p.slide_height/914400 - 7.5) < 0.01


def all_text(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
    return "\n".join(out)


# --- 5. Per-slide content sanity checks ---
expected_text = {
    1:  ["NeurIPS 2026", "MAE: Masked Autoencoders", "Kaiming He"],
    2:  ["Why self-supervised", "Scales linearly"],
    3:  ["Method"],
    4:  ["Patchify", "Mask", "Encode", "Decode"],
    5:  ["Architecture", "ViT-Large", "Pixel-level"],
    6:  ["87.8%", "63.6%", "304M", "75%"],
    7:  ["Prior self-supervised", "MAE (ours)", "87.8%"],
    8:  ["Ablation", "Sweet spot"],
    9:  ["Project timeline", "2021-Q4", "CVPR 2022"],
    10: ["Qualitative reconstructions", "Reconstructions look like"],
    11: ["Masked autoencoders scale", "He et al. 2022"],
    12: ["Thanks", "github.com/facebookresearch/mae"],
}

for i, expected in expected_text.items():
    t = all_text(p.slides[i - 1])
    for e in expected:
        assert e in t, "slide %d missing %r" % (i, e)
print("All per-slide content checks passed.")

# --- 6. Picture embedding checks ---
total_pics = sum(1 for s in p.slides for sh in s.shapes if sh.shape_type == 13)
print("Embedded pictures:", total_pics)
assert total_pics >= 3, "Expected at least 3 embedded pictures"

# --- 7. Aspect-ratio invariant on every picture ---
src_aspect = 800 / 500
for i, slide in enumerate(p.slides, 1):
    for sh in slide.shapes:
        if sh.shape_type == 13:
            pic_w = sh.width / 914400
            pic_h = sh.height / 914400
            drift = abs(pic_w / pic_h - src_aspect) / src_aspect
            assert drift < 1e-3, "slide %d picture drift %.4f" % (i, drift)
print("Aspect-ratio invariant holds on all %d pictures." % total_pics)

# --- 8. CJK font fallback test: build a tiny deck with 中文 and verify ---
print()
print("--- CJK font fallback smoke test ---")
sys.path.insert(0, str(ROOT.parent.parent / "skills" / "deck-page" / "tools"))
import gen_deck_pptx as gd
prs_cjk = gd.html_to_pptx.make_presentation()
cjk_entry = {"layout": "section_header", "section": "中文版块标题"}
html, figs = gd.outline_entry_to_html(cjk_entry)
content, _ = gd.html_to_pptx.parse_html(html)
slide = prs_cjk.slides.add_slide(prs_cjk.slide_layouts[6])
gd.html_to_pptx.layout_section_header(slide, content, figs)
cjk_run = None
for sh in prs_cjk.slides[0].shapes:
    if sh.has_text_frame and "中文" in sh.text_frame.text:
        for para in sh.text_frame.paragraphs:
            for r in para.runs:
                if "中文" in r.text:
                    cjk_run = r
                    break
            if cjk_run:
                break
    if cjk_run:
        break
assert cjk_run is not None, "CJK run not found"
print("CJK run font:", cjk_run.font.name)
assert cjk_run.font.name == "Microsoft YaHei", "CJK font fallback failed"

# --- 9. Run the linter on the v2 deck ---
print()
print("--- Lint pass on v2_deck.pptx (text/bullet rules) ---")
lint_script = ROOT.parent.parent / "skills" / "deck-page" / "tools" / "lint_deck.py"
result = subprocess.run(
    [sys.executable, "-X", "utf8", str(lint_script), str(deck_pptx)],
    capture_output=True,
)
print(result.stdout.decode("utf-8", errors="replace"))
if result.stderr:
    print("STDERR:", result.stderr.decode("utf-8", errors="replace"))
# A clean v0.2 deck should have zero P0 findings. P1/P2 are tolerated.
assert result.returncode == 0, (
    "Lint reported P0 findings on the rendered .pptx. See output above."
)
print("Lint: no P0 findings.")

# --- 9b. Lint the outline.json for pacing (uses real layout names) ---
print()
print("--- Lint pass on v2_outline.json (pacing rules) ---")
result = subprocess.run(
    [sys.executable, "-X", "utf8", str(lint_script), str(outline_path)],
    capture_output=True,
)
print(result.stdout.decode("utf-8", errors="replace"))
if result.stderr:
    print("STDERR:", result.stderr.decode("utf-8", errors="replace"))
# Pacing should be fine: cover, one_idea, section_header, pipeline, one_idea,
# data_hero, before_after, one_idea, timeline, figure_only, quote, closing.
# 7 distinct kinds, no 3+ consecutive same-kind.
assert result.returncode == 0, "Pacing lint failed on outline"
print("Outline pacing: clean.")

# --- 10. Lint a deliberately-bad deck to confirm linter catches violations ---
print()
print("--- Lint pass on bad_deck.pptx (must report P0) ---")
sys.path.insert(0, str(ROOT.parent.parent / "skills" / "deck-page" / "templates"))
import gen_pptx as g
bad_prs = g.make_presentation()
# Bullet > 15 words: 18-word bullet
long_bullet = " ".join(["word"] * 18)
g.add_slide(bad_prs, "one_idea", title="Bad slide", bullets=[long_bullet])
bad_out = OUT / "v2_bad.pptx"
bad_prs.save(bad_out)
result = subprocess.run(
    [sys.executable, "-X", "utf8", str(lint_script), str(bad_out)],
    capture_output=True,
)
print(result.stdout.decode("utf-8", errors="replace"))
assert result.returncode != 0, "Linter missed the 18-word bullet"
assert "B006" in result.stdout.decode("utf-8"), "Linter did not flag B006 (long bullet)"
print("Linter correctly caught the long bullet (exit %d)." % result.returncode)

print()
print("=" * 60)
print("v0.2 VERIFICATION PASSED")
print("=" * 60)
print("Deck:  %s  (%.1f KB)" % (deck_pptx, deck_pptx.stat().st_size/1024))
print("Bad:   %s  (%.1f KB)" % (bad_out, bad_out.stat().st_size/1024))
print("Outline: %s" % outline_path)

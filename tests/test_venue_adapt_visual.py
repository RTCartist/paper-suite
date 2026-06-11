#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Tests for venue-adapt corpus and visual calibration."""

import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parent.parent
ADAPT = ROOT / "writing" / "skills" / "venue-adapt" / "tools" / "adapt_corpus.py"


def test_venue_adapt_extracts_writing_and_visual_profile(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "paper1.md").write_text(
        """# Abstract
We present a compact model for image reconstruction. The method improves accuracy by 3.7% over the strongest baseline.

# Introduction
Recently, masked reconstruction has become a practical pretraining objective. We show that a small decoder is sufficient for stable optimization.

Figure 1. Overview of the method. (a) Patchify. (b) Mask. (c) Reconstruct. Color palette: #0072B2 and #D55E00.
""",
        encoding="utf-8",
    )
    (corpus / "paper2.md").write_text(
        """# Abstract
We describe a benchmark for scalable vision learners. The benchmark reports top-1 accuracy, latency, and memory across five datasets.

# Methods
The model uses visible image patches as encoder inputs. Results are reported as mean and standard deviation over three seeds.

Fig. 2. Quantitative results. Bars show mean accuracy; error bars show standard deviation. Palette: #56B4E9, #009E73.
""",
        encoding="utf-8",
    )
    out = tmp_path / "out"
    result = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            str(ADAPT),
            "--venue",
            "Nature Methods",
            "--target",
            str(corpus),
            "--out",
            str(out),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0, result.stderr

    profile = (out / "style_profile.md").read_text(encoding="utf-8")
    dynamic = (out / "dynamic_nature_methods_skill.md").read_text(encoding="utf-8")
    assert "Writing Style Profile" in profile
    assert "Visual Style Profile" in profile
    assert "#0072B2" in profile
    assert "#D55E00" in profile
    assert "| Citation style | unknown |" in profile
    assert "Figure and visual calibration" in dynamic
    assert "dynamic venue overlay" in dynamic


def test_venue_adapt_accepts_example_pdf(tmp_path):
    fitz = pytest.importorskip("fitz")
    corpus = tmp_path / "pdf_corpus"
    corpus.mkdir()
    pdf = corpus / "example.pdf"

    doc = fitz.open()
    page = doc.new_page(width=612, height=792)
    page.insert_text(
        (72, 72),
        "Abstract\nWe present a model for scientific figures. Figure 1 shows the overview.",
        fontsize=12,
    )
    page.draw_rect(fitz.Rect(72, 180, 240, 260), color=(0, 0.45, 0.70), fill=(0, 0.45, 0.70))
    page.draw_rect(fitz.Rect(260, 180, 420, 260), color=(0.84, 0.37, 0), fill=(0.84, 0.37, 0))
    doc.save(pdf)
    doc.close()

    out = tmp_path / "out_pdf"
    result = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            str(ADAPT),
            "--venue",
            "IEEE TPAMI",
            "--target",
            str(pdf),
            "--out",
            str(out),
            "--max-pages",
            "2",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0, result.stderr
    profile = (out / "style_profile.md").read_text(encoding="utf-8")
    assert "example.pdf" in profile
    assert "Dominant colors" in profile

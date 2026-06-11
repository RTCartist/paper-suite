#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Regression tests for the executable writing linter."""

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
LINTER = ROOT / "writing" / "skills" / "lint_writing.py"


def run_lint(text: str, tmp_path: Path, *args: str):
    source = tmp_path / "sample.md"
    source.write_text(text, encoding="utf-8")
    return subprocess.run(
        [sys.executable, "-X", "utf8", str(LINTER), str(source), "--json", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def test_lint_writing_flags_ai_tells_and_math_glyphs(tmp_path):
    text = (
        "Furthermore, we leverage a novel and comprehensive framework to delve "
        "into a nuanced problem. It is worth noting that our method is robust "
        "and cutting-edge, and we believe it will be useful for many tasks. "
        "The runtime is O(n²), which is significantly better."
    )
    result = run_lint(text, tmp_path)
    findings = json.loads(result.stdout)
    codes = {item["code"] for item in findings}
    assert result.returncode == 1
    assert "AI001" in codes
    assert "AI002" in codes
    assert "STYLE001" in codes
    assert "MATH001" in codes


def test_lint_writing_allows_tight_academic_paragraph(tmp_path):
    text = (
        "We present a residual learning method for training deeper networks. "
        "On ImageNet, a 152-layer model reaches 3.57% top-5 error while using "
        "lower complexity than VGG. The result shows that residual connections "
        "reduce optimization error rather than only improving regularization."
    )
    result = run_lint(text, tmp_path)
    assert result.returncode == 0
    assert json.loads(result.stdout) == []

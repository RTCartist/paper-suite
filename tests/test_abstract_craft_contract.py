#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Contract checks for abstract-craft calibration output."""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def test_abstract_craft_calibration_does_not_emit_ci_failure_terms():
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / "writing" / "tests" / "test_abstract_craft.py")],
        cwd=ROOT / "writing",
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    output = (result.stdout or "") + (result.stderr or "")
    assert result.returncode == 0
    assert "SOME FAIL" not in output
    assert "NEEDS REVIEW" not in output

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Regression tests for the monorepo self-test runner."""

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))

import test_monorepo  # noqa: E402


def test_run_subprocess_decodes_utf8_output_on_windows_defaults():
    rc, output = test_monorepo.run_subprocess(
        [sys.executable, "-X", "utf8", "-c", "print('CHECK OK ✓')"],
        cwd=ROOT,
    )
    assert rc == 0
    assert "CHECK OK ✓" in output


def test_run_subprocess_preserves_stderr_when_stdout_is_empty():
    rc, output = test_monorepo.run_subprocess(
        [sys.executable, "-X", "utf8", "-c", "import sys; print('ERR OK', file=sys.stderr)"],
        cwd=ROOT,
    )
    assert rc == 0
    assert "ERR OK" in output

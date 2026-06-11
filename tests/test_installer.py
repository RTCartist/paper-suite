#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Installer hygiene checks."""

import importlib.util
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def load_install_module():
    spec = importlib.util.spec_from_file_location("paper_suite_install", ROOT / "install.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_installer_ignores_generated_artifacts():
    install = load_install_module()
    ignored = install.build_ignore(
        str(ROOT),
        ["__pycache__", "out", "out_v2", "test_outputs", "demo.pyc", "SKILL.md"],
    )
    assert "__pycache__" in ignored
    assert "out" in ignored
    assert "out_v2" in ignored
    assert "test_outputs" in ignored
    assert "demo.pyc" in ignored
    assert "SKILL.md" not in ignored


def test_installer_exposes_root_router_as_installable_skill():
    install = load_install_module()
    assert "paper-suite" in install.SKILLS
    assert "paper-writing" in install.SKILLS
    assert "paper-figure" in install.SKILLS
    assert "paper-ppt" in install.SKILLS
    assert install.skill_source("paper-suite") == ROOT
    assert install.skill_source("paper-writing") == ROOT / "writing"
    assert install.skill_source("writing") == ROOT / "writing"

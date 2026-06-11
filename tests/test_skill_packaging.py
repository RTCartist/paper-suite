#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Packaging checks for Claude Code / Codex skill compatibility."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent
ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "metadata",
    "allowed-tools",
}


def read_frontmatter(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{path} must start with YAML frontmatter"
    parts = text.split("---", 2)
    assert len(parts) == 3, f"{path} must close YAML frontmatter"
    return parts[1]


def top_level_keys(frontmatter: str) -> set[str]:
    keys = set()
    for line in frontmatter.splitlines():
        if not line or line.startswith(" ") or line.startswith("\t"):
            continue
        match = re.match(r"^([A-Za-z0-9_-]+):", line)
        if match:
            keys.add(match.group(1))
    return keys


def standard_skill_files() -> list[Path]:
    return sorted(ROOT.rglob("SKILL.md"))


def test_root_skill_entry_exists():
    assert (ROOT / "SKILL.md").exists(), "root router must be discoverable as SKILL.md"


def test_frontmatter_uses_supported_keys_only():
    for skill_md in standard_skill_files():
        keys = top_level_keys(read_frontmatter(skill_md))
        unexpected = keys - ALLOWED_FRONTMATTER_KEYS
        assert not unexpected, f"{skill_md} has unsupported keys: {sorted(unexpected)}"


def test_all_standard_skills_are_codex_aware():
    for skill_md in standard_skill_files():
        frontmatter = read_frontmatter(skill_md)
        assert "metadata:" in frontmatter, f"{skill_md} missing metadata block"
        assert "allowed-tools:" in frontmatter, f"{skill_md} missing allowed-tools"


def test_no_packaged_skill_requires_external_corpus_paths():
    for skill_md in standard_skill_files():
        text = skill_md.read_text(encoding="utf-8")
        assert "writing-style-corpus" not in text, (
            f"{skill_md} references an unpackaged external corpus path"
        )


def test_plugin_and_ui_metadata_exist():
    expected = [
        ROOT / ".codex-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "plugin.json",
        ROOT / ".claude-plugin" / "marketplace.json",
        ROOT / "agents" / "openai.yaml",
        ROOT / "writing" / "agents" / "openai.yaml",
        ROOT / "figure" / "agents" / "openai.yaml",
        ROOT / "ppt" / "agents" / "openai.yaml",
    ]
    for path in expected:
        assert path.exists(), f"missing publish metadata: {path}"


def test_gitignore_excludes_generated_artifacts():
    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ["__pycache__/", "*.pyc", "test_outputs/", "out/", "out_v2/"]:
        assert pattern in gitignore


def test_writing_linter_is_wired_into_writing_skills():
    expected = [
        ROOT / "writing" / "SKILL.md",
        ROOT / "writing" / "skills" / "prose-polish" / "SKILL.md",
        ROOT / "writing" / "skills" / "deai-taste" / "SKILL.md",
        ROOT / "writing" / "skills" / "reviewer-eyes" / "SKILL.md",
    ]
    assert (ROOT / "writing" / "skills" / "lint_writing.py").exists()
    for path in expected:
        assert "lint_writing.py" in path.read_text(encoding="utf-8")


def test_venue_adapt_visual_calibration_is_wired():
    venue_adapt = (ROOT / "writing" / "skills" / "venue-adapt" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    writing_router = (ROOT / "writing" / "SKILL.md").read_text(encoding="utf-8")
    assert (ROOT / "writing" / "skills" / "venue-adapt" / "tools" / "adapt_corpus.py").exists()
    for text in [venue_adapt, writing_router]:
        assert "adapt_corpus.py" in text or "venue-adapt" in text
        assert "palette" in text
        assert "figure" in text
        assert "ppt" in text

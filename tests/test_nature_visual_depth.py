#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Regression tests for Nature-specific depth and visual quality guidance."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def test_nature_reference_pack_exists_and_cites_primary_sources():
    text = read("writing/skills/venue-fit/references/07-nature-deep.md")
    assert "https://www.nature.com/nature/for-authors/formatting-guide" in text
    assert "https://www.nature.com/nature/for-authors/initial-submission" in text
    assert "https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards" in text
    assert "Data Availability" in text
    assert "Code Availability" in text
    assert "display items" in text


def test_writing_skills_wire_nature_deep_reference():
    venue_fit = read("writing/skills/venue-fit/SKILL.md")
    reviewer = read("writing/skills/reviewer-eyes/SKILL.md")
    abstract = read("writing/skills/abstract-craft/SKILL.md")
    assert "07-nature-deep.md" in venue_fit
    assert "07-nature-deep.md" in reviewer
    assert "07-nature-deep.md" in abstract


def test_visual_references_exist_and_are_wired():
    figure_ref = read("figure/skills/plot-mpl/references/nature-nmi-visual-preset.md")
    ppt_ref = read("ppt/references/academic-visual-style.md")
    figure_skill = read("figure/skills/plot-mpl/SKILL.md")
    ppt_skill = read("ppt/skills/deck-page/SKILL.md")
    assert "editable SVG" in figure_ref
    assert "panel labels" in figure_ref
    assert "low-saturation" in figure_ref
    assert "visual QA" in ppt_ref
    assert "academic-visual-style.md" in ppt_skill
    assert "nature-nmi-visual-preset.md" in figure_skill


def test_router_mentions_nature_deep_workflow():
    writing = read("writing/SKILL.md")
    figure = read("figure/SKILL.md")
    assert "Nature deep" in writing
    assert "Nature/NMI visual preset" in figure


def test_figure_contract_is_wired_before_plotting():
    router = read("figure/SKILL.md")
    plot_mpl = read("figure/skills/plot-mpl/SKILL.md")
    contract = read("figure/skills/plot-mpl/references/figure-contract.md")
    assert "Figure Contract" in router
    assert "figure-contract.md" in router
    assert "figure-contract.md" in plot_mpl
    assert "confirm with the user" in contract
    assert "do not write plotting code" in contract

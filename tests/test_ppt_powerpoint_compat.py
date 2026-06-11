#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""PowerPoint compatibility checks for generated deck picture geometry."""

import json
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent.parent
GEN_DECK = ROOT / "ppt" / "skills" / "deck-page" / "tools" / "gen_deck_pptx.py"
SLIDE_W_EMU = 12188952
SLIDE_H_EMU = 6858000


def test_data_hero_picture_uses_valid_powerpoint_geometry(tmp_path):
    fig = tmp_path / "curve.png"
    img = Image.new("RGB", (800, 500), "white")
    draw = ImageDraw.Draw(img)
    draw.rectangle([10, 10, 790, 490], outline=(0, 114, 178), width=4)
    draw.text((40, 230), "Result curve", fill=(0, 114, 178))
    img.save(fig)

    outline = [
        {
            "layout": "data_hero",
            "title": "Main result",
            "kpis": [{"value": "87.8%", "label": "Top-1", "delta": "+1.8"}],
            "takeaway": "The model improves the main metric.",
            "figure": str(fig),
        }
    ]
    outline_path = tmp_path / "outline.json"
    pptx_path = tmp_path / "deck.pptx"
    outline_path.write_text(json.dumps(outline, ensure_ascii=False), encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(GEN_DECK), str(outline_path), str(pptx_path)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr

    with ZipFile(pptx_path) as zf:
        xml = zf.read("ppt/slides/slide1.xml").decode("utf-8")
    matches = re.findall(
        r'<a:off x="([0-9]+)" y="([0-9]+)"/><a:ext cx="([0-9]+)" cy="([0-9]+)"/>',
        xml,
    )
    assert matches, "slide should contain picture geometry"
    # Picture geometry should be in normal slide coordinates, not EMU values
    # accidentally converted through Inches(...) a second time.
    for x, y, cx, cy in matches:
        x, y, cx, cy = map(int, (x, y, cx, cy))
        assert 0 <= x <= SLIDE_W_EMU
        assert 0 <= y <= SLIDE_H_EMU
        assert 0 < cx <= SLIDE_W_EMU
        assert 0 < cy <= SLIDE_H_EMU


def test_deck_deck_documents_real_pptx_workflow():
    deck_deck = (ROOT / "ppt" / "skills" / "deck-deck" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    router = (ROOT / "ppt" / "SKILL.md").read_text(encoding="utf-8")
    assert "gen_deck_pptx.py" in deck_deck
    assert "lint_deck.py" in deck_deck
    assert "figure_only" in deck_deck
    assert "data_hero" in deck_deck
    assert "wide charts in `one_idea` become small" in deck_deck
    assert "editable **PPTX** (default)" in router

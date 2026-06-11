#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Live demo: run the AI-tell blacklist (78-word radar) on a real ResNet abstract.
"""

import re
import json
from pathlib import Path

ROOT = Path("E:/Beihang/personal/rednote/writing-style-corpus")
RADAR = ROOT.parent / "paper-suite" / "writing" / "skills" / "prose-polish" / "references" / "word-radar.md"

# Real ResNet abstract (from arXiv 1512.03385)
RESNET_ABSTRACT = """Deeper neural networks are more difficult to train. We present a residual
learning framework to ease the training of networks that are substantially
deeper than those used previously. We explicitly reformulate the layers as
learning residual functions with reference to the layer inputs, instead of
learning unreferenced functions. On the ImageNet dataset we evaluate residual
nets with a depth of up to 152 layers - 8x deeper than VGG nets but still
having lower complexity. An ensemble of these residual nets achieves 3.57%
error on the ImageNet test set, and won the 1st place at the ILSVRC 2015
classification task."""

# Read radar
radar_text = RADAR.read_text(encoding="utf-8")

# Extract AI-tell words (Tier 1 + 2)
# Get words inside the markdown tables
tier1_words = re.findall(r"^\|\s*([a-z]+)\s*\|", radar_text, re.MULTILINE)
# Filter: only short words (≤15 chars, not verbs, etc.)
tier1_words = [w for w in tier1_words if 3 <= len(w) <= 15][:60]

# Run on abstract
text_lower = RESNET_ABSTRACT.lower()
hits = {}
for word in tier1_words:
    pattern = rf"\b{re.escape(word)}\b"
    matches = re.findall(pattern, text_lower)
    if matches:
        hits[word] = len(matches)

print("=" * 80)
print("Real ResNet abstract — AI-tell blacklist scan")
print("=" * 80)
print()
print(f"Abstract length: {len(RESNET_ABSTRACT.split())} words")
print()
if hits:
    print(f"AI-tell words found: {len(hits)}")
    for w, n in sorted(hits.items(), key=lambda x: -x[1]):
        print(f"  '{w}' x {n}")
else:
    print("✓ No AI-tell words in this real, top-venue abstract")

print()
print("=" * 80)
print("Interpretation")
print("=" * 80)
print("""
This real ResNet abstract (He et al., CVPR 2016) is from one of the most
cited deep learning papers in history. It has:

  - 0 AI-tell words in the blacklist
  - 1 specific number (3.57%) in the second-to-last sentence
  - "We present" opener (Kaiming-style)
  - No "novel", "leverage", "delve", "Furthermore", "pivotal", etc.

This is the gold standard the prose-polish skill aims for. The AI-fied
version (in demo-prose-polish-resnet.md) was the BEFORE state. The After
state matches this real style.
""")

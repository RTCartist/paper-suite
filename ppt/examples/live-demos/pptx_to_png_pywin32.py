#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Convert .pptx → PNG using PowerPoint via win32com (Windows, no LibreOffice).
"""
import os
import sys
from pathlib import Path

PPTX = Path("E:/Beihang/personal/rednote/paper-suite/ppt/examples/live-demos/out/resnet_minimal.pptx")
OUT_DIR = PPTX.parent
PNG = OUT_DIR / "resnet_minimal.png"

import win32com.client

print("Launching PowerPoint via win32com...")
ppt = win32com.client.Dispatch("Powerpoint.Application")
ppt.Visible = 1  # PowerPoint 不允许隐藏窗口 (headless unsupported)
try:
    deck = ppt.Presentations.Open(str(PPTX.resolve()))
    print(f"  Opened {PPTX.name}, {deck.Slides.Count} slides")
    deck.Slides(1).Export(str(PNG.resolve()), "PNG")
    print(f"  Exported to {PNG.name}")
    deck.Close()
finally:
    ppt.Quit()

if PNG.exists():
    print(f"\n  ✓ {PNG}  ({PNG.stat().st_size/1024:.1f} KB)")
else:
    print(f"\n  ✗ Export failed")
    sys.exit(1)

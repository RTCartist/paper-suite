#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Convert .pptx → PNG using PowerPoint COM (if PowerPoint is installed on Windows).

Falls back to LibreOffice CLI (if installed) or unoconv.
"""
import os
import sys
import subprocess
from pathlib import Path

PPTX = Path("E:/Beihang/personal/rednote/paper-suite/ppt/examples/live-demos/out/resnet_minimal.pptx")
OUT_DIR = PPTX.parent

# Method 1: PowerPoint COM (Windows only, requires pywin32 or comtypes)
def via_powerpoint_com():
    try:
        import comtypes.client
    except ImportError:
        return False
    try:
        powerpoint = comtypes.client.CreateObject("Powerpoint.Application")
        powerpoint.Visible = 1
        deck = powerpoint.Presentations.Open(str(PPTX.resolve()))
        png = OUT_DIR / "resnet_minimal.png"
        deck.Slides[1].Export(str(png.resolve()), "PNG")
        deck.Close()
        powerpoint.Quit()
        return png.exists()
    except Exception as e:
        print(f"  PowerPoint COM failed: {e}")
        return False

# Method 2: LibreOffice CLI
def via_libreoffice():
    for cmd in ["soffice", "libreoffice"]:
        try:
            r = subprocess.run(
                [cmd, "--headless", "--convert-to", "pdf", "--outdir", str(OUT_DIR), str(PPTX)],
                timeout=60, capture_output=True
            )
            if r.returncode == 0:
                pdf = OUT_DIR / "resnet_minimal.pdf"
                if pdf.exists():
                    # convert PDF → PNG via PyMuPDF
                    import fitz
                    doc = fitz.open(pdf)
                    pix = doc.load_page(0).get_pixmap(dpi=150)
                    png = OUT_DIR / "resnet_minimal.png"
                    pix.save(png)
                    return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            continue
    return False

# Method 3: just confirm the .pptx exists (user opens in PowerPoint manually)
def fallback():
    print(f"  .pptx is at: {PPTX}")
    print(f"  Open in PowerPoint manually to see it.")
    return False

print("Trying PowerPoint COM...")
if via_powerpoint_com():
    print(f"  ✓ Exported via PowerPoint COM: {OUT_DIR / 'resnet_minimal.png'}")
elif via_libreoffice():
    print(f"  ✓ Exported via LibreOffice: {OUT_DIR / 'resnet_minimal.png'}")
else:
    fallback()

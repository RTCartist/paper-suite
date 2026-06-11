#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Convert .pptx to PNG via PowerPoint COM automation (Windows only).
"""
import subprocess
import os
import sys
from pathlib import Path

PPTX = Path(__file__).parent / "out" / "resnet_minimal.pptx"
OUT_PNG = Path(__file__).parent / "out" / "resnet_minimal.png"

# PowerPoint COM via PowerShell + System.Drawing
script = f'''
Add-Type -AssemblyName System.Drawing
$pp = New-Object -ComObject PowerPoint.Application
$pres = $pp.Presentations.Open("{PPTX}")
$pres.Slides.Item(1).Export("{OUT_PNG}", "PNG", 1280, 720)
$pres.Close()
$pp.Quit()
'''
try:
    subprocess.run(["powershell", "-Command", script], capture_output=True, text=True, timeout=30)
    if OUT_PNG.exists():
        print(f"OK: {OUT_PNG}  ({OUT_PNG.stat().st_size/1024:.1f} KB)")
    else:
        print("PowerPoint ran but no PNG output.")
        print("Stderr:", script)
except Exception as e:
    print(f"PowerPoint COM failed: {e}")
    print("Try opening the .pptx manually in PowerPoint.")

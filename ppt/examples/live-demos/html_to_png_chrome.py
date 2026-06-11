#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Convert HTML slides to PNG using headless Chrome (no Playwright needed).
Uses Chrome/Edge's --screenshot mode via subprocess.
"""
import subprocess
from pathlib import Path

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

htmls = [
    Path(__file__).parent / "demo-resnet-cover.html",
    Path(__file__).parent / "demo-resnet-idea.html",
]

# Try common browser paths on Windows
browsers = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]
chrome = next((b for b in browsers if Path(b).exists()), None)

if not chrome:
    print("Chrome/Edge not found in standard paths.")
    print("Open these HTML files directly in your browser:")
    for html in htmls:
        print(f"  file:///{html}")
    sys.exit(1)

for html in htmls:
    png = OUT / (html.stem + ".png")
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--window-size=1280,720",
        f"--screenshot={png}",
        f"file://{html.resolve()}"
    ]
    try:
        subprocess.run(cmd, timeout=30, capture_output=True, check=False)
        if png.exists():
            print(f"  {html.name} -> {png.name}  ({png.stat().st_size/1024:.1f} KB)")
        else:
            print(f"  [WARN] {html.name}: Chrome ran but no PNG output")
    except Exception as e:
        print(f"  [ERR] {html.name}: {e}")

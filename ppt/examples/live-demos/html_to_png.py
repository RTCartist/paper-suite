#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Convert HTML slides to PNG for inline preview.
Uses Playwright if available, else fallback to imgkit or direct Chromium.
"""
import sys
from pathlib import Path

OUT = Path(__file__).parent / "out"
OUT.mkdir(exist_ok=True)

htmls = [
    Path(__file__).parent / "demo-resnet-cover.html",
    Path(__file__).parent / "demo-resnet-idea.html",
]

# Try playwright first
try:
    from playwright.sync_api import sync_playwright
    USE = "playwright"
except ImportError:
    USE = None

if USE:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for html in htmls:
            page = browser.new_page(viewport={"width": 1280, "height": 720})
            page.goto(f"file://{html.resolve()}")
            png = OUT / (html.stem + ".png")
            page.screenshot(path=str(png), full_page=False)
            print(f"  {html.name} -> {png.name}  ({png.stat().st_size/1024:.1f} KB)")
            page.close()
        browser.close()
    print("\nDone with Playwright.")
else:
    # Fallback: use imgkit (wkhtmltopdf wrapper)
    try:
        import imgkit
        opts = {"enable-local-file-access": None, "width": "1280", "height": "720"}
        for html in htmls:
            png = OUT / (html.stem + ".png")
            imgkit.from_file(str(html), str(png), options=opts)
            print(f"  {html.name} -> {png.name}  ({png.stat().st_size/1024:.1f} KB)")
        print("\nDone with imgkit.")
    except ImportError:
        # Last resort: just confirm HTML files exist, user opens in browser
        print("Neither Playwright nor imgkit installed.")
        print("Open these HTML files directly in your browser:")
        for html in htmls:
            print(f"  {html.resolve()}")

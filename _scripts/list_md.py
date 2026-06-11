#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""列出所有要翻译的 md"""
from pathlib import Path
for skill in ["writing", "figure", "ppt"]:
    print(f"\n=== {skill} ===")
    for f in sorted(Path(f"paper-suite/{skill}").rglob("*.md")):
        rel = f.relative_to(Path("paper-suite") / skill)
        size = f.stat().st_size
        print(f"  {skill}/{rel}  {size/1024:.1f} KB")

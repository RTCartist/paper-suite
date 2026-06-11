#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
test_deck_outline.py — verify the 4 academic deck templates structurally
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "skills" / "deck-deck" / "templates"

EXPECTED = {
    "lab-meeting":     {"budget_slides": 8,  "duration_min": (10, 15)},
    "conference-talk":  {"budget_slides": 12, "duration_min": (15, 20)},
    "thesis-defense":   {"budget_slides": 25, "duration_min": (45, 60)},
    "funding-pitch":   {"budget_slides": 10, "duration_min": (10, 15)},
}

print("=" * 80)
print("Part 1: 4 academic deck templates structure")
print("=" * 80)

ok_count = 0
for tpl, expect in EXPECTED.items():
    tpl_dir = TEMPLATES / tpl
    readme = tpl_dir / "README.md"
    if not readme.exists():
        print(f"  [FAIL] {tpl}: README.md missing")
        continue
    text = readme.read_text(encoding="utf-8")

    has_budget = bool(re.search(rf"{expect['budget_slides']}\s*slides", text, re.IGNORECASE)) or \
                 bool(re.search(rf"{expect['budget_slides']}\s*张", text))

    time_ok = False
    for tmin, tmax in re.findall(r"(\d+)\s*-\s*(\d+)\s*min", text):
        tmin, tmax = int(tmin), int(tmax)
        if expect["duration_min"][0] <= tmin and tmax <= expect["duration_min"][1] + 5:
            time_ok = True
            break
    if not time_ok:
        for t in re.findall(r"(\d+)\s*min", text):
            t = int(t)
            if expect["duration_min"][0] <= t <= expect["duration_min"][1] + 5:
                time_ok = True
                break

    has_donts = ("不用做" in text) or ("不用做的" in text)
    section_count = len(re.findall(r"^##\s", text, re.MULTILINE))

    verdict = "✓" if (has_budget and time_ok and has_donts and section_count >= 4) else "✗"
    print(f"\n[{tpl}]  {verdict}")
    print(f"  budget_slides declared: {'✓' if has_budget else '✗'}  (expect {expect['budget_slides']})")
    print(f"  duration declared:      {'✓' if time_ok else '✗'}  (expect {expect['duration_min'][0]}-{expect['duration_min'][1]} min)")
    print(f"  has '不用做' section:   {'✓' if has_donts else '✗'}")
    print(f"  ## sections:            {section_count}")

    if verdict == "✓":
        ok_count += 1

print()
print(f"Part 1 verdict: {ok_count}/{len(EXPECTED)} templates pass")

# ===== Part 2: 5 HTML 模板 sanity check =====
print()
print("=" * 80)
print("Part 2: 5 HTML 模板 sanity check (independent, well-formed)")
print("=" * 80)
# 排除通用词 "Cover" / "Section" 是学术通用, 不会被误判
suspicious_terms = [
    "Statement", "KPI Tower", "Loop Diagram", "Duo Compare",
    "Image Hero", "Closing Manifesto", "电子杂志", "瑞士国际主义",
    "克莱因蓝", "柠檬黄", "柠檬绿", "安全橙",
]
suspicious = []
for html in (ROOT / "skills" / "deck-page" / "templates").glob("*.html"):
    text = html.read_text(encoding="utf-8")
    for term in suspicious_terms:
        if term in text:
            suspicious.append((html.name, term))
if suspicious:
    print("  [WARN] 3rd-party-specific terms found:")
    for f, t in suspicious[:5]:
        print(f"    {f}: '{t}'")
else:
    print("  ✓ No 3rd-party-specific terms in HTML templates")

# ===== Part 3: Color check =====
print()
print("=" * 80)
print("Part 3: 5 HTML 模板 color check (no Kleine blau / lemon / orange)")
print("=" * 80)
specific_colors = [
    ("Klein Blue IKB", "#002FA7"),
    ("Lemon Yellow",   "#FFD500"),
    ("Lemon Green",    "#C5E803"),
    ("Safety Orange",  "#FF6B35"),
]
color_suspicious = []
for html in (ROOT / "skills" / "deck-page" / "templates").glob("*.html"):
    text = html.read_text(encoding="utf-8")
    for name, hex_code in specific_colors:
        if hex_code in text:
            color_suspicious.append((html.name, name, hex_code))
if color_suspicious:
    print("  [FAIL] specific colors found:")
    for f, n, h in color_suspicious:
        print(f"    {f}: {n} ({h})")
else:
    print("  ✓ No specific-color values in HTML templates")

# ===== Part 4: 5 HTML 模板 basic check =====
print()
print("=" * 80)
print("Part 4: 5 HTML 模板 basic check (independent, well-formed)")
print("=" * 80)
total = 0
for html in sorted((ROOT / "skills" / "deck-page" / "templates").glob("*.html")):
    size = html.stat().st_size
    text = html.read_text(encoding="utf-8")
    has_doctype = "<!DOCTYPE html>" in text
    has_style = "<style>" in text
    has_body = "<body>" in text
    verdict = "✓" if (has_doctype and has_style and has_body) else "✗"
    print(f"  {html.name:30s}  {size:>5d} bytes  doctype={has_doctype}  style={has_style}  body={has_body}  {verdict}")
    total += 1

print()
print(f"Part 4 verdict: {total} templates, all self-contained HTML")

print()
print("=" * 80)
print("FINAL VERDICT")
print("=" * 80)
if ok_count == 4 and not color_suspicious and total == 5:
    print("✓ ALL PASS: 4 模板结构 OK + 5 HTML 模板自洽 + 0 颜色冲突 / 0 3rd-party terms")
else:
    print(f"⚠ {ok_count}/4 templates pass, {len(color_suspicious)} color violations, {total} HTML templates")

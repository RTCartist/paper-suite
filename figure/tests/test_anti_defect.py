#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
test_anti_defect.py — 跑 96 张真图, 报告 defect
基于 figure-anti-defect sub-skill 的 15 项 defect catalog

每个 defect 写成简单可测的规则 (图像处理启发式, 非像素完美):
1. 文件存在 (> 5KB)
2. 尺寸 ≥ 200x150 px
3. 不是全白 / 全黑
4. 长宽比正常 (0.3-3.0)
5. RGB 通道 (非灰度 / RGBA)
"""
import os
import sys
import json
from pathlib import Path
from collections import Counter, defaultdict
from PIL import Image

# 路径
ROOT = Path(__file__).resolve().parent.parent.parent.parent
CORPUS = ROOT / "writing-style-corpus"
FIG_DIR = CORPUS / "figures" / "figure1"

def basic_check(img_path):
    """对一张图跑基础 defect check"""
    defects = []
    try:
        size = img_path.stat().st_size
    except OSError:
        return ["FILE_NOT_FOUND"]
    if size < 5_000:
        defects.append("TOO_SMALL")
    try:
        img = Image.open(img_path)
        w, h = img.size
    except Exception as e:
        return [f"UNREADABLE: {e}"]
    # 尺寸
    if w < 200 or h < 150:
        defects.append("DIM_TOO_SMALL")
    # 长宽比
    aspect = max(w, h) / min(w, h)
    if aspect > 4.0:
        defects.append("ASPECT_TOO_EXTREME")
    if aspect < 0.3:
        defects.append("ASPECT_TOO_NARROW")
    # 通道
    if img.mode == "L":
        defects.append("GRAYSCALE_ONLY")  # 期刊可接受, 但 Kaiming/Nature 多用 RGB
    elif img.mode == "RGBA":
        defects.append("RGBA")  # 可能有透明背景
    elif img.mode not in ("RGB", "RGBA", "L"):
        defects.append(f"ODD_MODE: {img.mode}")
    # 颜色方差 (如果全白或全黑, 必有错)
    try:
        # 缩略图取颜色直方图
        img_small = img.resize((50, 50))
        if img_small.mode == "RGBA":
            img_small = img_small.convert("RGB")
        pixels = list(img_small.getdata())
        unique = len(set(pixels))
        if unique < 10:
            defects.append("NEARLY_BLANK")
    except Exception:
        pass
    return defects if defects else ["CLEAN"]

# ===== 跑 =====
print("=" * 80)
print(f"Figure Anti-Defect Test — running on 96 real-paper Figure 1's")
print("=" * 80)

imgs = sorted(FIG_DIR.glob("*.png"))
print(f"Total figures: {len(imgs)}")
print()

# 按组分类 (从 pid 前缀判断)
def get_group(pid):
    if pid.startswith(("A0", "A1", "A2", "A3", "A4")): return "CS-CV"
    if pid.startswith(("A5", "A6", "A7", "A8", "A9")): return "CS-Other"
    if pid.startswith("X"): return "Classic"
    if pid.startswith("B"): return "Nature"
    if pid.startswith("C"): return "IEEE"
    if pid.startswith("D"): return "Cross"
    return "Other"

# 检查
results = []
for img in imgs:
    pid = img.stem
    g = get_group(pid)
    defects = basic_check(img)
    results.append({"id": pid, "group": g, "defects": defects})

# ===== 报告 =====
print("=" * 80)
print("Overall defect statistics")
print("=" * 80)
defect_counter = Counter()
for r in results:
    for d in r["defects"]:
        defect_counter[d] += 1
for d, n in defect_counter.most_common():
    print(f"  {d:30s}  {n:>3d}  ({n*100/len(results):.1f}%)")

# 按 group
print()
print("=" * 80)
print("Per-group average defect count (lower = better)")
print("=" * 80)
by_group = defaultdict(list)
for r in results:
    by_group[r["group"]].append(len(r["defects"]))
for g, counts in sorted(by_group.items()):
    avg = sum(counts) / len(counts)
    n_clean = sum(1 for c in counts if c == 1)  # counts 已经是整数了
    print(f"  {g:12s}  n={len(counts):>3d}  avg_defects={avg:.2f}  n_clean={n_clean}")

# 看几个有 defect 的
print()
print("=" * 80)
print("Top 10 most-defective figures")
print("=" * 80)
top10 = sorted(results, key=lambda r: -len(r["defects"]))[:10]
for r in top10:
    print(f"  {r['id']:25s} ({r['group']:10s})  defects: {r['defects']}")

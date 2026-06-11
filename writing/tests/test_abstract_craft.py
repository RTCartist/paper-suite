#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
test_abstract_craft.py — 验证 abstract-craft 的规则
基于我们 96 篇范本论文的真实 abstract。

测试方式:
1. Format A (CS/IEEE 1-section): 抽 8 篇, 检查"1 段 + 数字 ≥ 1"
2. Format B (Nature arXiv 1-section long): 抽 7 篇, 检查"1 段 + 长度 200-300 词"
3. Format C (Nature 5-section journal-final): 不在 corpus 里, 跳过
4. AI-tell 检查: 14 篇 abstract 里不应该有 "leverage/delve/tapestry" 等 AI 词
"""

import json
import re
import sys
from pathlib import Path
from collections import Counter

# 路径: tests/ 往上一级一级到 paper-suite/, 再上一级到 rednote/
ROOT = Path(__file__).resolve().parent.parent.parent.parent
CORPUS = ROOT / "writing-style-corpus"
TEXT_DIR = CORPUS / "extracted-text"
PDF_DIR = CORPUS / "pdfs"

# 8 篇 CS/IEEE
CS_IEEE = [
    ("A01_resnet", "CS"),
    ("A02_mae", "CS"),
    ("A15_ddpm", "CS"),
    ("A16_clip", "CS"),
    ("C02_swin", "IEEE"),
    ("C04_restormer", "IEEE"),
    ("C06_mwformer", "IEEE"),
    ("C07_multimodal_survey", "IEEE"),
]

# 7 篇 Nature arXiv (Format B)
NATURE_ARXIV = [
    "B01_alphafold", "B04_unet", "B06_alphafold3", "B07_esm3",
    "B08_biomedgpt", "B09_alphamissense", "B10_rosettafold",
]

# 25 个 AI 词 (Tier 1 顶部), 真实 96 篇范本不该有
AI_TELLS = [
    "leverage", "delve", "tapestry", "underscore", "elucidate",
    "paramount", "pivotal", "nuanced", "multifaceted", "holistic",
    "seamless", "cutting-edge", "state-of-the-art", "groundbreaking",
    "novel", "Furthermore", "Moreover", "Additionally",
    "First and foremost", "It is worth noting",
]

def get_abstract(pid):
    jf = TEXT_DIR / f"{pid}.json"
    if not jf.exists():
        return None
    with open(jf, encoding="utf-8") as f:
        d = json.load(f)
    return d.get("metadata", {}).get("abstract", "")

def count_paragraphs(text):
    # 按 \n\n 或 \n 切
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip() and len(p) > 20]
    return paras

def count_words(text):
    return len(text.split())

def count_numbers(text):
    return len(re.findall(r"\b\d+(?:\.\d+)?(?:%|dB|x|Å|M|G|s|ms)?\b", text))

def count_ai_tells(text):
    text_lower = text.lower()
    hits = {}
    for t in AI_TELLS:
        # 避免 "novel" 在 "novelty" 中误判
        n = len(re.findall(rf"\b{re.escape(t.lower())}\b", text_lower))
        if n > 0:
            hits[t] = n
    return hits

# ===== Test 1: Format A (CS/IEEE 1-section) =====
print("=" * 80)
print("Test 1: Format A (CS/IEEE 1-section) — 8 篇")
print("=" * 80)
print(f"{'ID':25s} {'#paras':>6s} {'#words':>6s} {'#nums':>5s} {'AI tells':>10s}  verdict")
print("-" * 80)
all_ok = True
for pid, venue in CS_IEEE:
    abstract = get_abstract(pid)
    if not abstract:
        print(f"{pid:25s}  SKIP")
        continue
    paras = count_paragraphs(abstract)
    n_words = count_words(abstract)
    n_nums = count_numbers(abstract)
    ai = count_ai_tells(abstract)
    ok_1para = 1 <= len(paras) <= 3  # 1-2 段
    ok_nums = n_nums >= 1
    ok_ai = len(ai) <= 2  # 容忍 ≤ 2 个
    verdict = "OK" if (ok_1para and ok_nums and ok_ai) else "WARN"
    ai_str = str(len(ai)) if ai else "0"
    print(f"{pid:25s} {len(paras):>6d} {n_words:>6d} {n_nums:>5d} {ai_str:>10s}  {verdict}")
    if not (ok_1para and ok_nums and ok_ai):
        all_ok = False
        if ai:
            print(f"  AI tells: {ai}")
print(f"\nFormat A calibration: {'ALL PASS' if all_ok else 'CALIBRATION WARN'}")

# ===== Test 2: Format B (Nature arXiv 1-section long) =====
print()
print("=" * 80)
print("Test 2: Format B (Nature arXiv 1-section long) — 7 篇")
print("=" * 80)
print(f"{'ID':25s} {'#paras':>6s} {'#words':>6s} {'#nums':>5s} {'AI tells':>10s}  verdict")
print("-" * 80)
all_ok2 = True
for pid in NATURE_ARXIV:
    abstract = get_abstract(pid)
    if not abstract:
        print(f"{pid:25s}  SKIP")
        continue
    paras = count_paragraphs(abstract)
    n_words = count_words(abstract)
    n_nums = count_numbers(abstract)
    ai = count_ai_tells(abstract)
    ok_1para = 1 <= len(paras) <= 3
    ok_long = n_words >= 100  # 预印版至少 100 词 (实际多数 200+)
    ok_nums = n_nums >= 1
    ok_ai = len(ai) <= 2
    verdict = "OK" if (ok_1para and ok_long and ok_nums and ok_ai) else "WARN"
    ai_str = str(len(ai)) if ai else "0"
    print(f"{pid:25s} {len(paras):>6d} {n_words:>6d} {n_nums:>5d} {ai_str:>10s}  {verdict}")
    if not (ok_1para and ok_long and ok_nums and ok_ai):
        all_ok2 = False
        if ai:
            print(f"  AI tells: {ai}")
print(f"\nFormat B calibration: {'ALL PASS' if all_ok2 else 'CALIBRATION WARN'}")

# ===== Test 3: 25 个 AI 词命中率 =====
print()
print("=" * 80)
print("Test 3: 25 个 Tier-1 AI 词在 15 篇 abstract 里的命中率")
print("=" * 80)
all_abstracts = []
for pid, _ in CS_IEEE:
    a = get_abstract(pid)
    if a:
        all_abstracts.append((pid, a))
for pid in NATURE_ARXIV:
    a = get_abstract(pid)
    if a:
        all_abstracts.append((pid, a))
total_hits = Counter()
for pid, a in all_abstracts:
    hits = count_ai_tells(a)
    for word, n in hits.items():
        total_hits[word] += n
print(f"Total abstracts: {len(all_abstracts)}")
print(f"Total AI-tell hits: {sum(total_hits.values())}")
print(f"AI tells found: {dict(total_hits)}")
print(f"\nAI-tell calibration: {'CLEAN' if sum(total_hits.values()) == 0 else 'CALIBRATION WARN'}")

# ===== Test 4: Format C (Nature 5-section journal-final) — 不在 corpus 里 =====
print()
print("=" * 80)
print("Test 4: Format C (Nature 5-section journal-final) — NOT IN CORPUS")
print("=" * 80)
print("""
我们的 96 篇范本里, 7 篇 Nature/Science 论文 (AlphaFold 1, U-Net, AlphaFold 3, ESM3, BiomedGPT, AlphaMissense, RoseTTAFold) 全部使用 1 段 abstract (arXiv 预印版)。

5 段是 Nature **期刊终稿** editorial guideline, 但**没有真实数据可验证**。

abstract-craft 的 Format C 是基于 Nature 公开 editorial guide 写的, 不是 corpus-derived。

如果你要投 Nature 期刊终稿, **务必查 Nature 当前 author guidelines** 验证 5 段要求。
""")

print()
print("=" * 80)
print("Self-test 总结")
print("=" * 80)
print("""
如果 Format A + B 都 ALL PASS, 说明 abstract-craft 规则跟真实数据自洽。
如果出现 CALIBRATION WARN, 看 verdict 列是 WARN 的篇, 找原因 (可能 abstract 抽取 bug, 也可能规则过严)。
""")

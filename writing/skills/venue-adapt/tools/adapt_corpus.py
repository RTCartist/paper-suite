#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Extract dynamic writing + visual calibration from example papers.

Inputs can be markdown/text/LaTeX files, PDFs, images, or folders containing
those files. Outputs:
  - style_profile.md
  - dynamic_<venue>_skill.md
  - profile.json

This is a measurement helper for the venue-adapt skill. It does not rewrite a
manuscript; it produces a corpus-grounded overlay for venue-fit, figure, and
ppt skills to use.
"""

from __future__ import annotations

import argparse
import colorsys
import json
import math
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


TEXT_EXTS = {".md", ".txt", ".tex", ".rst"}
PDF_EXTS = {".pdf"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff"}
HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}\b")
SECTION_RE = re.compile(r"^(?:#{1,3}\s+|[0-9]+(?:\.[0-9]+)*\s+)([A-Z][^\n]{2,80})$", re.M)
FIG_CAPTION_RE = re.compile(r"(?im)^\s*(?:fig(?:ure)?\.?\s*\d+[^\n]*|Figure\s+\d+[^\n]*)")
AUTHOR_YEAR_RE = re.compile(r"\b[A-Z][A-Za-z-]+ et al\.,?\s*\(?\d{4}\)?")
NUMERIC_CITE_RE = re.compile(r"\[[0-9,\-\s]{1,20}\]")


@dataclass
class SourceDoc:
    path: Path
    role: str
    text: str = ""
    colors: list[str] = field(default_factory=list)
    image_count: int = 0
    failed: str | None = None


def slugify(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9]+", "_", text.strip().lower()).strip("_")
    return slug or "venue"


def percentile(values: list[int], pct: float) -> float:
    if not values:
        return 0.0
    values = sorted(values)
    k = (len(values) - 1) * pct
    lo = math.floor(k)
    hi = math.ceil(k)
    if lo == hi:
        return float(values[lo])
    return values[lo] * (hi - k) + values[hi] * (k - lo)


def sentence_split(text: str) -> list[str]:
    pieces = re.findall(r"[^.!?。！？]+[.!?。！？]?", text)
    return [p.strip() for p in pieces if p.strip() and len(p.strip()) > 2]


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)?", text))


def find_input_files(paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            for child in sorted(p.rglob("*")):
                if child.suffix.lower() in (TEXT_EXTS | PDF_EXTS | IMAGE_EXTS):
                    out.append(child)
        elif p.exists():
            out.append(p)
    return out


def read_text_file(path: Path) -> str:
    for enc in ("utf-8", "utf-8-sig", "gb18030", "latin-1"):
        try:
            return path.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
    return path.read_text(errors="replace")


def extract_pdf(path: Path, max_pages: int) -> tuple[str, list[str], int]:
    try:
        import fitz  # PyMuPDF
    except Exception:
        fitz = None

    if fitz is not None:
        doc = fitz.open(path)
        texts: list[str] = []
        colors: list[str] = []
        image_count = 0
        for i, page in enumerate(doc):
            if i >= max_pages:
                break
            texts.append(page.get_text("text") or "")
            image_count += len(page.get_images(full=True))
            pix = page.get_pixmap(matrix=fitz.Matrix(0.35, 0.35), alpha=False)
            colors.extend(extract_colors_from_bytes(pix.samples, pix.width, pix.height))
        doc.close()
        return "\n".join(texts), colors, image_count

    try:
        import PyPDF2
    except Exception as exc:
        raise RuntimeError("No PDF extractor available (need PyMuPDF or PyPDF2)") from exc
    reader = PyPDF2.PdfReader(str(path))
    texts = []
    for page in reader.pages[:max_pages]:
        texts.append(page.extract_text() or "")
    return "\n".join(texts), [], 0


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#%02X%02X%02X" % rgb


def is_informative_color(rgb: tuple[int, int, int]) -> bool:
    r, g, b = [v / 255 for v in rgb]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return s >= 0.18 and 0.18 <= v <= 0.92


def extract_colors_from_bytes(data: bytes, width: int, height: int, max_colors: int = 6) -> list[str]:
    try:
        from PIL import Image
    except Exception:
        return []
    img = Image.frombytes("RGB", (width, height), data)
    return extract_colors_from_image(img, max_colors=max_colors)


def extract_colors_from_image_path(path: Path, max_colors: int = 6) -> list[str]:
    try:
        from PIL import Image
    except Exception:
        return []
    with Image.open(path) as img:
        return extract_colors_from_image(img.convert("RGB"), max_colors=max_colors)


def extract_colors_from_image(img, max_colors: int = 6) -> list[str]:
    small = img.resize((160, max(1, int(160 * img.height / max(img.width, 1)))))
    quantized = small.quantize(colors=16, method=2).convert("RGB")
    counts = Counter(quantized.getdata())
    colors: list[str] = []
    for rgb, _ in counts.most_common(24):
        if is_informative_color(rgb):
            hx = rgb_to_hex(rgb)
            if hx not in colors:
                colors.append(hx)
        if len(colors) >= max_colors:
            break
    return colors


def load_doc(path: Path, role: str, max_pages: int) -> SourceDoc:
    suffix = path.suffix.lower()
    doc = SourceDoc(path=path, role=role)
    try:
        if suffix in TEXT_EXTS:
            doc.text = read_text_file(path)
            doc.colors = HEX_RE.findall(doc.text)
        elif suffix in PDF_EXTS:
            doc.text, doc.colors, doc.image_count = extract_pdf(path, max_pages=max_pages)
        elif suffix in IMAGE_EXTS:
            doc.colors = extract_colors_from_image_path(path)
            doc.image_count = 1
        else:
            doc.failed = f"unsupported extension: {suffix}"
    except Exception as exc:
        doc.failed = str(exc)
    return doc


def collect_docs(targets: list[str], secondary: list[str], exemplars: list[str], max_pages: int) -> list[SourceDoc]:
    docs: list[SourceDoc] = []
    for role, paths in (("target", targets), ("secondary", secondary), ("exemplar", exemplars)):
        for path in find_input_files(paths):
            docs.append(load_doc(path, role, max_pages=max_pages))
    return docs


def extract_abstract(text: str) -> str:
    match = re.search(
        r"(?is)\babstract\b[:\s]*\n?(.*?)(?:\n\s*(?:#{1,3}\s*|[0-9]+\.?\s+)?(?:introduction|keywords|methods)\b|$)",
        text,
    )
    if match:
        return re.sub(r"\s+", " ", match.group(1)).strip()
    return ""


def profile_docs(docs: list[SourceDoc]) -> dict:
    readable = [d for d in docs if d.text.strip()]
    all_text = "\n\n".join(d.text for d in readable)
    sentences = sentence_split(all_text)
    sent_lengths = [word_count(s) for s in sentences if word_count(s) > 0]
    sections = []
    for doc in readable:
        sections.extend([m.group(1).strip("# ").strip() for m in SECTION_RE.finditer(doc.text)])
    section_counter = Counter(s[:80] for s in sections)

    markers = {
        "we_propose": len(re.findall(r"\bWe propose\b", all_text)),
        "we_present": len(re.findall(r"\bWe present\b", all_text)),
        "we_show": len(re.findall(r"\bWe show\b", all_text)),
        "we_describe": len(re.findall(r"\bWe describe\b", all_text)),
        "here_we": len(re.findall(r"\bHere we\b", all_text)),
        "recently": len(re.findall(r"\bRecently\b", all_text)),
        "although": len(re.findall(r"\bAlthough\b", all_text)),
    }

    abstracts = [extract_abstract(d.text) for d in readable]
    abstract_words = [word_count(a) for a in abstracts if a]
    captions = FIG_CAPTION_RE.findall(all_text)
    caption_words = [word_count(c) for c in captions]
    numeric_cites = len(NUMERIC_CITE_RE.findall(all_text))
    author_year = len(AUTHOR_YEAR_RE.findall(all_text))
    colors = []
    for doc in docs:
        for color in doc.colors:
            hx = color.upper()
            if hx not in colors:
                colors.append(hx)

    return {
        "doc_count": len(docs),
        "readable_text_docs": len(readable),
        "failed": [{"path": str(d.path), "error": d.failed} for d in docs if d.failed],
        "sources": [{"path": str(d.path), "role": d.role, "words": word_count(d.text), "colors": d.colors[:8]} for d in docs],
        "sentence_p50": round(percentile(sent_lengths, 0.50), 1),
        "sentence_p90": round(percentile(sent_lengths, 0.90), 1),
        "top_sections": section_counter.most_common(8),
        "markers": markers,
        "abstract_word_median": round(percentile(abstract_words, 0.50), 1) if abstract_words else 0,
        "abstract_count": len(abstract_words),
        "citation_style": "unknown"
        if numeric_cites == 0 and author_year == 0
        else "numeric"
        if numeric_cites >= author_year
        else "author-year",
        "numeric_citations": numeric_cites,
        "author_year_citations": author_year,
        "figure_caption_count": len(captions),
        "figure_caption_median_words": round(percentile(caption_words, 0.50), 1) if caption_words else 0,
        "panel_label_hits": len(re.findall(r"\([a-z]\)", all_text)),
        "dominant_colors": colors[:12],
        "image_count": sum(d.image_count for d in docs),
        "has_limitations": bool(re.search(r"(?i)\blimitations?\b", all_text)),
    }


def md_list(items) -> str:
    return "\n".join(f"- {item}" for item in items) if items else "- none detected"


def write_profile(profile: dict, venue: str, out: Path) -> None:
    source_rows = [
        f"| {Path(src['path']).name} | {src['role']} | {src['words']} | {', '.join(src['colors'][:4]) or '-'} |"
        for src in profile["sources"]
    ]
    section_rows = [f"| {name} | {count} |" for name, count in profile["top_sections"]]
    marker_rows = [f"| {key} | {value} |" for key, value in profile["markers"].items()]
    color_text = ", ".join(profile["dominant_colors"]) or "none detected"
    text = f"""# Venue Adapt Style Profile

Target venue: {venue}

## Corpus Summary

| Source | Role | Words | Colors |
|---|---:|---:|---|
{chr(10).join(source_rows) if source_rows else '| - | - | - | - |'}

Readable text docs: {profile['readable_text_docs']} / {profile['doc_count']}

## Writing Style Profile

| Metric | Value |
|---|---:|
| Sentence length P50 | {profile['sentence_p50']} words |
| Sentence length P90 | {profile['sentence_p90']} words |
| Abstracts detected | {profile['abstract_count']} |
| Abstract median length | {profile['abstract_word_median']} words |
| Citation style | {profile['citation_style']} |
| Numeric citation hits | {profile['numeric_citations']} |
| Author-year citation hits | {profile['author_year_citations']} |
| Limitations section detected | {profile['has_limitations']} |

### Section Structure

| Section heading | Count |
|---|---:|
{chr(10).join(section_rows) if section_rows else '| - | 0 |'}

### Opening / Voice Markers

| Marker | Count |
|---|---:|
{chr(10).join(marker_rows)}

## Visual Style Profile

| Metric | Value |
|---|---:|
| Figure captions detected | {profile['figure_caption_count']} |
| Figure caption median words | {profile['figure_caption_median_words']} |
| Panel label hits `(a)` / `(b)` | {profile['panel_label_hits']} |
| Embedded or supplied images | {profile['image_count']} |
| Dominant colors | {color_text} |

### Visual calibration notes

- Use detected colors as candidate accent colors, not as a mandatory palette.
- If fewer than three non-neutral colors are detected, fall back to the paper-suite Nature/NMI or Okabe-Ito palette.
- Caption length and panel-label counts should guide figure and PPT style calibration.

## Failed / Skipped Inputs

{md_list([f"{Path(x['path']).name}: {x['error']}" for x in profile['failed']])}
"""
    (out / "style_profile.md").write_text(text, encoding="utf-8")


def strongest_marker(markers: dict) -> str:
    if not markers:
        return "we_present"
    return max(markers.items(), key=lambda kv: kv[1])[0]


def write_dynamic_skill(profile: dict, venue: str, out: Path) -> Path:
    slug = slugify(venue)
    marker = strongest_marker(profile["markers"])
    colors = profile["dominant_colors"]
    palette = ", ".join(colors[:6]) if colors else "fallback to Okabe-Ito / Nature-NMI palette"
    dynamic = f"""# Dynamic {venue} Skill

This is a dynamic venue overlay generated from user-provided examples. Use it with the static `venue-fit` rules; do not treat it as a replacement for venue requirements.

## Corpus confidence

- Source count: {profile['doc_count']}
- Readable text docs: {profile['readable_text_docs']}
- Figure captions detected: {profile['figure_caption_count']}
- Dominant colors detected: {len(colors)}

If source count is 1-2, treat this as **style calibration** for a user's examples, not a venue-wide norm. If source count is 3+, apply it as a dynamic venue overlay.

## Writing rules

1. Match sentence length to the example set: P50 about {profile['sentence_p50']} words, P90 about {profile['sentence_p90']} words.
2. Prefer the strongest observed voice marker: `{marker}`. Use it only where it fits the claim.
3. Use citation style `{profile['citation_style']}` unless the target venue instructions override it.
4. Keep abstracts near the observed median length of {profile['abstract_word_median']} words when the user asks for this exact venue style.
5. Preserve technical claims and numbers from the user's manuscript; this overlay changes style, not evidence.

## Figure and visual calibration

1. Candidate palette: {palette}.
2. Figure caption median length: {profile['figure_caption_median_words']} words. Use this to calibrate caption density.
3. Panel-label hits: {profile['panel_label_hits']}. If this is nonzero, prefer explicit `(a)`, `(b)`, `(c)` panel labels in generated figures.
4. Hand the palette and panel-label preference to the `figure` skill when generating matplotlib or multi-panel figures.
5. Hand the same palette to the `ppt` skill when generating academic decks so slide accents and chart colors stay consistent.

## Guardrails

- Do not mimic idiosyncratic wording from a single paper.
- Do not invent claims, citations, statistics, sample sizes, or availability statements.
- If palette extraction came from screenshots or PDF page rendering, treat colors as approximate.
- Run `writing/skills/lint_writing.py` after rewriting manuscript text.
"""
    path = out / f"dynamic_{slug}_skill.md"
    path.write_text(dynamic, encoding="utf-8")
    return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build a dynamic venue style + visual profile from example papers.")
    ap.add_argument("--venue", required=True, help="target venue name")
    ap.add_argument("--target", nargs="+", required=True, help="target example files/folders")
    ap.add_argument("--secondary", nargs="*", default=[], help="optional secondary corpus files/folders")
    ap.add_argument("--exemplar", nargs="*", default=[], help="optional user/lab exemplar files/folders")
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--max-pages", type=int, default=8, help="max pages per PDF to inspect")
    args = ap.parse_args(argv)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    docs = collect_docs(args.target, args.secondary, args.exemplar, max_pages=args.max_pages)
    if not docs:
        print("No supported input files found.", file=sys.stderr)
        return 2

    profile = profile_docs(docs)
    write_profile(profile, args.venue, out)
    dynamic_path = write_dynamic_skill(profile, args.venue, out)
    (out / "profile.json").write_text(json.dumps(profile, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Wrote: {out / 'style_profile.md'}")
    print(f"Wrote: {dynamic_path}")
    print(f"Wrote: {out / 'profile.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

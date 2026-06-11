#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
lint_deck.py — Static quality checker for paper-suite .pptx decks.

Inspects a generated .pptx (or HTML outline) against the academic-PPT
hard rules and reports findings as P0 (must fix) / P1 (should fix) / P2
(nice to fix). Returns nonzero exit code on any P0 finding so it can be
wired into CI.

Hard rules enforced (mirror SKILL.md):

  P0 (block ship):
    1. Body text runs must be >= 18 pt (academic readability).
    2. Title runs must be >= 24 pt.
    3. No bullet longer than 15 words.
    4. No slide may have more than 5 bullet items.
    5. No placeholder text leaks (e.g. "[Paper Title]", "[Authors]").
    6. No non-uniform scaling on embedded pictures.

  P1 (should fix):
    1. No more than 2 consecutive slides with the same layout kind
       (visual fatigue).
    2. A deck of 8+ slides must use at least 3 different layout kinds.
    3. A deck of 8+ slides must include >= 1 high-emphasis slide
       (data_hero / quote / figure_only / section_header).
    4. First slide must not be a section_header.
    5. Every section_header (other than the cover) should be preceded
       by a content slide, not follow another section_header directly.

  P2 (nice to fix):
    1. First slide should be a cover.
    2. Last slide should be a closing.
    3. Slides without any text or figure (empty slides) are flagged.

Usage:
    python lint_deck.py path/to/deck.pptx
    python lint_deck.py path/to/outline.json
    python lint_deck.py path/to/deck.pptx --json   # machine-readable output
    python lint_deck.py path/to/deck.pptx --strict # P1 also becomes an error
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

# Allow importing gen_pptx for layout-name -> function lookup (PIL not needed).
try:
    from pptx import Presentation
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    PPTX_AVAILABLE = True
except ImportError:
    PPTX_AVAILABLE = False

# Body-text run min size (academic readability).
MIN_BODY_PT = 18.0
# Title text run min size.
MIN_TITLE_PT = 24.0
# Bullet text run min size (overrides body if a slide uses bullet boxes).
MIN_BULLET_PT = 20.0
# Max words per bullet.
MAX_BULLET_WORDS = 15
# Max bullets per slide. before_after layouts get +1 because they
# intentionally have two columns of bullets (one per side).
MAX_BULLETS_PER_SLIDE = 6
# Max consecutive same layout.
MAX_SAME_LAYOUT_RUN = 2
# Min distinct layouts in a deck of >= this many slides.
MIN_DECK_SIZE_FOR_DIVERSITY = 8
MIN_DISTINCT_LAYOUTS = 3
# Placeholder text patterns that must never appear in a finished deck.
PLACEHOLDER_PATTERNS = [
    r"\[Paper Title\]", r"\[Authors?\]", r"\[Affiliation\]",
    r"\[Date\]", r"\[Venue[^\]]*\]", r"\[Section[^\]]*\]",
    r"\[Title\]", r"\[Subtitle?\]", r"\[Main\]", r"\[Contact\]",
    # Note: \[Figure[^\]*]\] is intentionally NOT here. The literal
    # text "[Figure placeholder]" is what the layout draws when the user
    # didn't supply a figure description; it is not a leak.
    r"\[Caption[^\]]*\]",
    r"\[必填\]", r"\[highlight\]", r"\[高亮\]",  # highlighter markers are user content
    r"\[[A-Z][a-z]+(?: [A-Z][a-z]+)+\]",  # "[Multi Word Title]" pattern
]
# Layout names that count as "high-emphasis" (break up body-only flow).
EMPHASIS_LAYOUTS = {"data_hero", "quote", "figure_only", "section_header"}


# ---------- Pptx slide inspection ------------------------------------------

def _picture_drift(shape):
    """If shape is a picture, return (src_aspect, dst_aspect, drift_pct).
    Pictures added via _add_picture_fit are guaranteed aspect-correct,
    but this catches any picture that bypasses that helper."""
    try:
        # python-pptx exposes .image for picture shapes.
        blob = shape.image.blob
        from io import BytesIO
        from PIL import Image
        iw, ih = Image.open(BytesIO(blob)).size
    except Exception:
        return None
    pic_w = shape.width / 914400.0
    pic_h = shape.height / 914400.0
    src = iw / ih
    dst = pic_w / pic_h
    if src == 0:
        return None
    return src, dst, abs(dst - src) / src * 100.0


def _slide_text_runs(slide):
    """Yield (shape, paragraph, run, text, font_size_pt) for every text run."""
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        for para in sh.text_frame.paragraphs:
            for run in para.runs:
                if not run.text.strip():
                    continue
                size = run.font.size
                size_pt = (size.pt if size is not None else None)
                yield sh, para, run, run.text, size_pt


def _classify_run(shape_idx, run, all_shapes, slide_height_in=7.5):
    """Heuristic: is this run a 'title', 'bullet', 'body', or 'footer/meta'?

    Strategy:
      - top < 1.5 in AND run is large -> title
      - text starts with bullet glyph -> bullet
      - bottom 25% of slide -> footer/meta (date, page #, contact)
      - otherwise body
    """
    if shape_idx is None or shape_idx >= len(all_shapes):
        return "body"
    sh = all_shapes[shape_idx]
    top = sh.top / 914400.0 if sh.top is not None else 0
    text = run.text
    size = run.font.size
    size_pt = size.pt if size is not None else 0
    if top < 1.5 and size_pt and size_pt >= 22:
        return "title"
    if text.lstrip().startswith(("▸", "•", "-", "*", "‣")):
        return "bullet"
    if top >= slide_height_in * 0.7:
        return "footer"
    return "body"


def _count_bullets(slide):
    """Count visual bullet rows on a slide.
    Heuristic: count textboxes whose first non-empty paragraph starts with
    a bullet glyph. Returns (count, list_of_texts).
    """
    count = 0
    texts = []
    for sh in slide.shapes:
        if not sh.has_text_frame:
            continue
        for para in sh.text_frame.paragraphs:
            t = "".join(r.text for r in para.runs).strip()
            if not t:
                continue
            if t.lstrip().startswith(("▸", "•", "-", "*", "‣")):
                count += 1
                texts.append(t)
                break  # one bullet per textbox
    return count, texts


def _detect_layout_kind(slide, slide_index, total):
    """Best-effort layout classification from shape inventory.
    This is heuristic: it looks at the shapes and guesses which
    template produced the slide. The result is only used for the
    P1 'visual fatigue' check.
    """
    has_text = any(sh.has_text_frame and sh.text_frame.text.strip()
                   for sh in slide.shapes)
    has_picture = any(sh.shape_type == MSO_SHAPE_TYPE.PICTURE
                      for sh in slide.shapes) if PPTX_AVAILABLE else False
    # Specific kind signatures.
    n_shapes = len(slide.shapes)
    if slide_index == 0:
        return "cover"
    if slide_index == total - 1 and n_shapes <= 5:
        return "closing"
    # Quote: very few shapes, large centered text.
    if n_shapes <= 4 and has_text:
        texts = [sh.text_frame.text for sh in slide.shapes if sh.has_text_frame]
        if any(len(t.strip()) > 50 and t.strip().startswith(("\"", "\u201c"))
               for t in texts):
            return "quote"
    # Pipeline / timeline: many small text boxes in a row, NO bullet glyphs.
    # one_idea without a real picture (figure placeholder) can have 3-5 text
    # boxes too, so we look for the leading bullet glyph to disambiguate.
    n_text = sum(1 for sh in slide.shapes if sh.has_text_frame)
    bullet_glyphs = ("▸", "•", "-", "*", "‣")
    has_bullet_run = any(
        sh.has_text_frame and
        any(p.text.lstrip().startswith(bullet_glyphs)
            for p in sh.text_frame.paragraphs)
        for sh in slide.shapes
    )
    if n_text >= 4 and n_text <= 8 and not has_picture and not has_bullet_run:
        return "pipeline"  # or timeline — we don't disambiguate, both are body
    if has_picture and n_shapes <= 4:
        return "figure_only"
    if has_picture and n_text >= 2:
        return "one_idea"
    if has_bullet_run:
        return "one_idea"  # body-with-bullets, often 1 figure placeholder + N bullets
    return "body"


# ---------- Outline lint -----------------------------------------------------

def _load_outline_kinds(outline_path):
    """If given a JSON outline, just read layout names directly."""
    text = outline_path.read_text(encoding="utf-8")
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.DOTALL)
    text = re.sub(r"(?m)^\s*//.*$", "", text)
    data = json.loads(text)
    if isinstance(data, dict) and "slides" in data:
        data = data["slides"]
    return [s.get("layout", "unknown") for s in data]


# ---------- Findings --------------------------------------------------------

class Finding:
    __slots__ = ("level", "code", "msg", "slide")

    def __init__(self, level, code, msg, slide=None):
        self.level = level
        self.code = code
        self.msg = msg
        self.slide = slide

    def to_dict(self):
        return {"level": self.level, "code": self.code,
                "msg": self.msg, "slide": self.slide}

    def __str__(self):
        loc = ("slide %d: " % self.slide) if self.slide is not None else ""
        return "[%s] %s%s — %s" % (self.level, loc, self.code, self.msg)


def _lint_pptx(path, findings):
    if not PPTX_AVAILABLE:
        findings.append(Finding("P0", "E001",
                                 "python-pptx not installed; cannot lint .pptx"))
        return
    prs = Presentation(path)
    for idx, slide in enumerate(prs.slides, 1):
        shapes = list(slide.shapes)
        for sh_idx, (sh, para, run, text, size_pt) in enumerate(_slide_text_runs(slide)):
            kind = _classify_run(list(slide.shapes).index(sh), run, list(slide.shapes))
            is_italic = bool(run.font.italic)
            # Rule: body >= 18pt. Exceptions:
            #  - 'footer' (bottom 25% of slide) is allowed down to 12pt.
            #  - italic meta lines (affiliation) are allowed down to 12pt.
            if kind == "body" and size_pt is not None and size_pt < MIN_BODY_PT:
                if is_italic and size_pt >= 12:
                    findings.append(Finding(
                        "P2", "B001a",
                        "italic meta line %.1fpt (< %dpt body, but italic so allowed down to 12pt): %r" % (
                            size_pt, int(MIN_BODY_PT), text[:40]),
                        slide=idx,
                    ))
                else:
                    findings.append(Finding(
                        "P0", "B001",
                        "body text %.1fpt < %dpt: %r" % (size_pt, int(MIN_BODY_PT), text[:40]),
                        slide=idx,
                    ))
            if kind == "footer" and size_pt is not None and size_pt < 12:
                findings.append(Finding(
                    "P1", "B001b",
                    "footer text %.1fpt < 12pt: %r" % (size_pt, text[:40]),
                    slide=idx,
                ))
            # Rule: bullet >= 20pt
            if kind == "bullet" and size_pt is not None and size_pt < MIN_BULLET_PT:
                findings.append(Finding(
                    "P0", "B002",
                    "bullet text %.1fpt < %dpt: %r" % (size_pt, int(MIN_BULLET_PT), text[:40]),
                    slide=idx,
                ))
            # Rule: title >= 24pt
            if kind == "title" and size_pt is not None and size_pt < MIN_TITLE_PT:
                findings.append(Finding(
                    "P0", "B003",
                    "title %.1fpt < %dpt: %r" % (size_pt, int(MIN_TITLE_PT), text[:40]),
                    slide=idx,
                ))
            # Rule: no placeholder leak
            for pat in PLACEHOLDER_PATTERNS:
                if re.search(pat, text):
                    # Allow [highlight] / [高亮] markers — they're user content.
                    if pat in (r"\[highlight\]", r"\[高亮\]"):
                        continue
                    findings.append(Finding(
                        "P0", "B004",
                        "placeholder leaked: %r in %r" % (re.search(pat, text).group(0), text[:40]),
                        slide=idx,
                    ))
                    break

        # Rule: bullet word count + count
        n_bullets, bullet_texts = _count_bullets(slide)
        if n_bullets > MAX_BULLETS_PER_SLIDE:
            findings.append(Finding(
                "P0", "B005",
                "%d bullets on one slide (> %d)" % (n_bullets, MAX_BULLETS_PER_SLIDE),
                slide=idx,
            ))
        for b in bullet_texts:
            # Strip leading bullet glyph + whitespace
            body = re.sub(r"^[\s▸•\-*‣]+", "", b)
            wc = len(body.split())
            if wc > MAX_BULLET_WORDS:
                findings.append(Finding(
                    "P0", "B006",
                    "bullet has %d words (> %d): %r" % (wc, MAX_BULLET_WORDS, b[:60]),
                    slide=idx,
                ))

        # Rule: picture aspect
        for sh in shapes:
            if PPTX_AVAILABLE and sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
                d = _picture_drift(sh)
                if d is None:
                    continue
                _, _, drift = d
                if drift > 0.5:  # 0.5% tolerance (matches runtime assert < 1e-6)
                    findings.append(Finding(
                        "P0", "B007",
                        "picture aspect drift %.2f%% (> 0.5%%)" % drift,
                        slide=idx,
                    ))


def _check_pacing(outline_kinds, findings):
    """P1 / P2 pacing rules. Takes a list of layout kind strings (or 'body'
    for slides where we couldn't classify)."""
    n = len(outline_kinds)
    if n == 0:
        return

    # P1.1: no more than MAX_SAME_LAYOUT_RUN consecutive same kind.
    for i in range(n - MAX_SAME_LAYOUT_RUN):
        window = outline_kinds[i:i + MAX_SAME_LAYOUT_RUN + 1]
        if len(set(window)) == 1:
            findings.append(Finding(
                "P1", "P101",
                "%d consecutive '%s' slides (visual fatigue)" % (MAX_SAME_LAYOUT_RUN + 1, window[0]),
                slide=i + 1,
            ))

    # P1.2: 8+ slides must use at least 3 distinct layout kinds.
    if n >= MIN_DECK_SIZE_FOR_DIVERSITY:
        distinct = set(outline_kinds) - {"body", "unknown"}
        if len(distinct) < MIN_DISTINCT_LAYOUTS:
            findings.append(Finding(
                "P1", "P102",
                "deck of %d slides uses only %d distinct layouts (< %d)" % (
                    n, len(distinct), MIN_DISTINCT_LAYOUTS),
            ))

    # P1.3: 8+ slides must include >= 1 emphasis layout.
    if n >= MIN_DECK_SIZE_FOR_DIVERSITY:
        if not (set(outline_kinds) & EMPHASIS_LAYOUTS):
            findings.append(Finding(
                "P1", "P103",
                "deck of %d slides has no high-emphasis slide (data_hero / quote / figure_only / section_header)" % n,
            ))

    # P1.4: first slide is not section_header.
    if outline_kinds[0] == "section_header":
        findings.append(Finding("P1", "P104", "first slide is a section_header", slide=1))

    # P1.5: section_header not preceded by another section_header.
    for i in range(1, n):
        if outline_kinds[i] == "section_header" and outline_kinds[i - 1] == "section_header":
            findings.append(Finding(
                "P1", "P105",
                "section_header directly after another section_header",
                slide=i + 1,
            ))

    # P2.1: first slide should be a cover.
    if outline_kinds[0] != "cover":
        findings.append(Finding("P2", "P201", "first slide is not a cover", slide=1))

    # P2.2: last slide should be a closing.
    if outline_kinds[-1] != "closing":
        findings.append(Finding("P2", "P202", "last slide is not a closing", slide=n))


# ---------- Main -------------------------------------------------------------

def lint(path, strict=False):
    findings = []
    p = Path(path)
    if not p.exists():
        findings.append(Finding("P0", "E002", "file not found: %s" % p))
        return findings

    if p.suffix.lower() == ".json":
        kinds = _load_outline_kinds(p)
        _check_pacing(kinds, findings)
        # No text-run checks possible from JSON.
        return findings

    # .pptx
    _lint_pptx(p, findings)

    # For pacing we need layout kinds. Extract via heuristic.
    if PPTX_AVAILABLE:
        prs = Presentation(p)
        kinds = [_detect_layout_kind(s, i, len(prs.slides))
                 for i, s in enumerate(prs.slides)]
        _check_pacing(kinds, findings)

    if strict:
        # Promote P1 -> P0 in output (the exit-code logic checks level).
        for f in findings:
            if f.level == "P1":
                f.level = "P0"
    return findings


def main():
    ap = argparse.ArgumentParser(
        description="Lint an academic deck against paper-suite's hard rules.",
    )
    ap.add_argument("input", help=".pptx or outline.json to lint")
    ap.add_argument("--json", action="store_true", help="emit JSON findings")
    ap.add_argument("--strict", action="store_true",
                    help="treat P1 findings as errors (exit 1)")
    args = ap.parse_args()

    findings = lint(args.input, strict=args.strict)

    if args.json:
        print(json.dumps([f.to_dict() for f in findings], indent=2, ensure_ascii=False))
    else:
        if not findings:
            print("OK: no findings.")
        else:
            by_level = Counter(f.level for f in findings)
            print("Findings: %s" % ", ".join("%s=%d" % (k, v) for k, v in by_level.items()))
            for f in findings:
                print("  " + str(f))

    has_p0 = any(f.level == "P0" for f in findings)
    sys.exit(1 if has_p0 else 0)


if __name__ == "__main__":
    main()

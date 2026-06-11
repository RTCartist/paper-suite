#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""lint_writing.py - executable guardrails for paper-suite writing skills.

This linter catches mechanical problems that agents often miss after a rewrite:
AI-tell words, filler phrases, weak epistemic verbs, long sentences, long
paragraphs, Unicode math glyphs, and presentation-only LaTeX commands. It is a
soft style checker, not a factual reviewer.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


AI_WORDS = [
    "leverage",
    "delve",
    "tapestry",
    "underscore",
    "elucidate",
    "paramount",
    "pivotal",
    "nuanced",
    "multifaceted",
    "holistic",
    "robust",
    "seamless",
    "cutting-edge",
    "state-of-the-art",
    "groundbreaking",
    "novel",
    "comprehensive",
]

FILLER_PHRASES = [
    "Furthermore",
    "Moreover",
    "Additionally",
    "First and foremost",
    "It is worth noting that",
    "It should be pointed out that",
    "It is important to note that",
    "It is interesting to note that",
    "In the realm of",
    "In the context of",
    "In the landscape of",
    "At this point in time",
    "Due to the fact that",
]

WEAK_CLAIMS = [
    "we believe",
    "we feel",
    "we think",
    "it is obvious",
    "there is no doubt",
]

UNICODE_MATH = ["√", "²", "³", "₀", "₁", "₂", "₃", "≤", "≥", "±"]
LATEX_PRESENTATION = [r"\\textbf\{", r"\\emph\{", r"\\cite\{"]


@dataclass
class Finding:
    level: str
    code: str
    message: str
    line: int | None = None
    excerpt: str | None = None

    def to_dict(self) -> dict:
        return {
            "level": self.level,
            "code": self.code,
            "message": self.message,
            "line": self.line,
            "excerpt": self.excerpt,
        }

    def __str__(self) -> str:
        loc = f"line {self.line}: " if self.line else ""
        excerpt = f" — {self.excerpt!r}" if self.excerpt else ""
        return f"[{self.level}] {loc}{self.code} — {self.message}{excerpt}"


def line_for_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def excerpt_around(text: str, start: int, end: int, limit: int = 110) -> str:
    left = max(0, start - 45)
    right = min(len(text), end + 45)
    excerpt = re.sub(r"\s+", " ", text[left:right]).strip()
    if len(excerpt) > limit:
        excerpt = excerpt[: limit - 1] + "..."
    return excerpt


def find_literal(text: str, phrase: str, *, case_sensitive: bool = False):
    flags = 0 if case_sensitive else re.IGNORECASE
    pattern = r"\b" + re.escape(phrase) + r"\b"
    if " " in phrase or "-" in phrase:
        pattern = re.escape(phrase)
    yield from re.finditer(pattern, text, flags)


def split_sentences(text: str) -> list[tuple[int, str]]:
    pattern = re.compile(r"[^.!?。！？]+[.!?。！？]?")
    out = []
    for match in pattern.finditer(text):
        sentence = match.group(0).strip()
        if sentence:
            out.append((match.start(), sentence))
    return out


def count_words(sentence: str) -> int:
    return len(re.findall(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)?", sentence))


def lint_text(text: str, *, max_sentence_words: int = 40, max_paragraph_words: int = 200) -> list[Finding]:
    findings: list[Finding] = []

    for word in AI_WORDS:
        for match in find_literal(text, word):
            findings.append(
                Finding(
                    "P1",
                    "AI001",
                    f"AI-tell word or phrase: {word}",
                    line_for_offset(text, match.start()),
                    excerpt_around(text, match.start(), match.end()),
                )
            )

    for phrase in FILLER_PHRASES:
        for match in find_literal(text, phrase, case_sensitive=phrase[0].isupper()):
            findings.append(
                Finding(
                    "P1",
                    "AI002",
                    f"filler phrase: {phrase}",
                    line_for_offset(text, match.start()),
                    excerpt_around(text, match.start(), match.end()),
                )
            )

    for phrase in WEAK_CLAIMS:
        for match in find_literal(text, phrase):
            findings.append(
                Finding(
                    "P1",
                    "STYLE001",
                    f"weak or subjective claim marker: {phrase}",
                    line_for_offset(text, match.start()),
                    excerpt_around(text, match.start(), match.end()),
                )
            )

    for glyph in UNICODE_MATH:
        start = text.find(glyph)
        while start != -1:
            findings.append(
                Finding(
                    "P0",
                    "MATH001",
                    f"Unicode math glyph in body prose: {glyph}",
                    line_for_offset(text, start),
                    excerpt_around(text, start, start + len(glyph)),
                )
            )
            start = text.find(glyph, start + len(glyph))

    for pattern in LATEX_PRESENTATION:
        for match in re.finditer(pattern, text):
            findings.append(
                Finding(
                    "P0",
                    "MATH002",
                    "presentation-only LaTeX command in prose",
                    line_for_offset(text, match.start()),
                    excerpt_around(text, match.start(), match.end()),
                )
            )

    for start, sentence in split_sentences(text):
        words = count_words(sentence)
        if words > max_sentence_words:
            findings.append(
                Finding(
                    "P2",
                    "LEN001",
                    f"long sentence: {words} words > {max_sentence_words}",
                    line_for_offset(text, start),
                    sentence[:120],
                )
            )

    paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    offset = 0
    for para in paragraphs:
        pos = text.find(para, offset)
        offset = pos + len(para) if pos >= 0 else offset
        words = count_words(para)
        if words > max_paragraph_words:
            findings.append(
                Finding(
                    "P2",
                    "LEN002",
                    f"long paragraph: {words} words > {max_paragraph_words}",
                    line_for_offset(text, pos if pos >= 0 else 0),
                    para[:120],
                )
            )

    return findings


def read_input(path: str | None) -> str:
    if not path or path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint academic prose for paper-suite writing rules.")
    parser.add_argument("input", nargs="?", help="text/markdown file, or '-' / omitted for stdin")
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument("--strict", action="store_true", help="treat P1/P2 findings as exit-code failures")
    parser.add_argument("--max-sentence-words", type=int, default=40)
    parser.add_argument("--max-paragraph-words", type=int, default=200)
    args = parser.parse_args(argv)

    findings = lint_text(
        read_input(args.input),
        max_sentence_words=args.max_sentence_words,
        max_paragraph_words=args.max_paragraph_words,
    )

    if args.json:
        print(json.dumps([f.to_dict() for f in findings], ensure_ascii=False, indent=2))
    elif not findings:
        print("OK: no findings.")
    else:
        for finding in findings:
            print(finding)

    has_blocker = any(f.level == "P0" for f in findings)
    has_strict = args.strict and bool(findings)
    return 1 if has_blocker or has_strict else 0


if __name__ == "__main__":
    raise SystemExit(main())

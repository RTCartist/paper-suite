---
name: paper-ppt
description: "Academic presentation skill router. Use when the user asks to create or edit academic PPTX decks, slide outlines, single slides, speaker notes, group-meeting decks, conference talks, thesis defenses, or funding pitches."
metadata:
  version: "0.3.0"
  codex_adapter: true
  upstream_suite: "paper-suite/ppt"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *), Bash(pip install *)
---

# PPT Plugin Entry

Read `../../ppt/SKILL.md` and execute that router inline. Use the referenced sub-skill
files, templates, scripts, and references from `../../ppt/`.

Prefer editable PPTX output and run the deck verification workflow when files are produced.

---
name: paper-writing
description: "Academic paper writing skill router. Use when the user asks to polish prose, remove AI-tell wording, adapt to NeurIPS/CVPR/Nature/IEEE/AER style, learn writing and figure style from example papers/PDFs, write abstracts, review drafts, or respond to reviewers."
metadata:
  version: "0.3.0"
  codex_adapter: true
  upstream_suite: "paper-suite/writing"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Bash(python *), Bash(python3 *)
---

# Writing Plugin Entry

Read `../../writing/SKILL.md` and execute that router inline. Use the referenced sub-skill
files, scripts, and references from `../../writing/`.

Do not replace the bundled workflow with an improvised rewrite.

---
name: paper-suite
description: "Academic research paper suite for writing, figures, and presentations. Use when the user asks for academic prose polishing, abstract writing, venue fitting, example/PDF style adaptation, reviewer-style checks, rebuttal drafting, contract-first matplotlib/TikZ/draw.io paper figures, figure defect checks, or editable academic PPT decks. Routes to paper-writing, paper-figure, or paper-ppt."
metadata:
  version: "0.3.0"
  codex_adapter: true
  upstream_suite: "paper-suite"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Bash(python *), Bash(python3 *), Bash(pip *)
---

# Paper Suite Plugin Entry

Read `../../SKILL.md` and execute that router inline. The root router dispatches to
`../../writing/SKILL.md`, `../../figure/SKILL.md`, or `../../ppt/SKILL.md`.

Do not stop after announcing the route. Continue through the selected workflow and run its
verification step when files are produced.

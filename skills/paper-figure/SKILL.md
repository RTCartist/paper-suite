---
name: paper-figure
description: "Academic paper figure skill router. Use when the user asks to create matplotlib/TikZ/draw.io figures, make Nature/NMI/IEEE/CVPR-style figures, confirm data semantics with a Figure Contract, restyle an existing figure, or run figure defect checks."
metadata:
  version: "0.3.0"
  codex_adapter: true
  upstream_suite: "paper-suite/figure"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *), Bash(pip install *)
---

# Figure Plugin Entry

Read `../../figure/SKILL.md` and execute that router inline. Use the referenced sub-skill
files, scripts, and references from `../../figure/`.

For new data figures, follow the contract-first confirmation workflow before plotting.

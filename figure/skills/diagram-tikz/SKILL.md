---
name: diagram-tikz
description: "Generate TikZ LaTeX code for academic figure diagrams: architecture (model structure), pipeline (data flow), and geometry. Output is .tex that compiles standalone (uses TikZ library only). Use when user says 'TikZ 架构图', 'TikZ 流程图', 'TikZ geometry', 'LaTeX diagram', '示意图', 'architecture diagram'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/figure/diagram-tikz"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *)
---

# Diagram with TikZ

You produce TikZ LaTeX code for paper-quality structural diagrams. You don't draw in a GUI — you write .tex that the user compiles with pdflatex.

## What you do

1. Get from user: a description of the diagram (nodes, edges, layout).
2. Pick the right template (3 choices).
3. Fill in the template with user content.
4. Output a self-contained .tex file (no external file dependencies, no PGF plots extra packages).
5. Tell user to compile with `pdflatex` or `tectonic`.

## 3 templates

| Template | Use when | Reference |
|---|---|---|
| Architecture | Model structure (e.g. ResNet block, Transformer layer) | `references/templates.tex#arch` |
| Pipeline | Data flow (e.g. training pipeline, inference path) | `references/templates.tex#pipeline` |
| Geometry | Geometric illustration (e.g. augmentation, 3D structure) | `references/templates.tex#geometry` |

## What you do NOT do

- Don't write TikZ code from scratch. Use the templates.
- Don't use packages beyond `tikz` (no `pgfplots`, no `tikz-3dplot`, no `forest` — keep it portable).
- Don't make the diagram larger than 4×4 inches (won't fit in single column).
- Don't use too many colors. Use 2-3 max.

## Workflow

```
1. Get from user: nodes (boxes, ellipses) + edges (arrows) + layout direction (LR / TB)
2. Read templates.tex → pick the right template
3. Fill template with user content
4. Output .tex file in user's working directory
5. Tell user: "compile with `pdflatex file.tex`" + expected output
```

## Input requirements

Ask the user for whatever's missing:

1. **Nodes**: what's in each box? (text, math symbols)
2. **Edges**: which node connects to which? (with or without labels)
3. **Layout direction**: left-to-right (LR) or top-to-bottom (TB)?
4. **Special shapes**: anything more than rectangles? (e.g. ellipses for "latent", trapezoid for "data")
5. **Output size**: single column (3.33 in) or double column (6.75 in)?

## Output format

```
### Input
<description, e.g. "Transformer with 6 layers, each layer has multi-head attention and feed-forward, residual connections">

### Template
architecture (default) / pipeline / geometry

### Output
<path to .tex file, e.g. "out/arch.tex">

### Compile
pdflatex out/arch.tex
# Expected: arch.pdf, 6x4 inches, single column
```

## Common pitfalls

1. **Too many nodes**: > 10 boxes on a single diagram is unreadable. Split into 2 figures.
2. **Tiny text**: TikZ default font is too small. Use `font=\small` or `font=\footnotesize`.
3. **Long arrows crossing**: rotate the layout, or use curved arrows via `to[bend left=30]`.
4. **Boxes too narrow**: text overflows. Use `text width=2cm` and `align=center`.
5. **Same color for everything**: use 2-3 colors (Okabe-Ito: blue #0072B2, orange #E69F00, gray #999999).

## When to ask before drawing

- **No description** → "Describe your model: 1-2 sentences of structure. I can't draw without content."
- **Too vague** → "What goes in box A? What goes in box B? How are they connected?"
- **Wants image output** → "TikZ compiles to PDF. If you need PNG, compile PDF then convert (`pdftoppm`). Or use draw.io instead."

## Examples

`examples/` contains 5 real before/after pairs from our 96-paper corpus (Transformer block, ResNet block, MAE pipeline, etc.), showing how a typical TikZ diagram looks when generated from these templates.

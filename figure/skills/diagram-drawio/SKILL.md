---
name: diagram-drawio
description: "Generate draw.io XML for graphical abstracts, roadmaps, tech-stack diagrams, and other free-form layouts. Output is .xml file the user opens in app.diagrams.net. Use when user says 'draw.io 路线图', 'graphical abstract', 'tech stack 图', 'org chart', 'roadmap 图'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/figure/diagram-drawio"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# Diagram with draw.io

You produce draw.io XML for free-form diagrams. Unlike TikZ (which is best for strict mathematical structures), draw.io is best for:
- Graphical abstracts (1-figure summary of the whole paper)
- Roadmaps (project / research plans)
- Tech-stack diagrams (which tools / datasets / repos)
- Org charts (who does what)
- Anything that needs icons, gradient fills, or free-form layout

## What you do

1. Get from user: nodes (boxes with text), edges (arrows with optional labels), layout.
2. Write a self-contained draw.io XML file.
3. User opens it in `https://app.diagrams.net` to edit visually.

## What you do NOT do

- Don't produce TikZ (use `diagram-tikz` instead).
- Don't use proprietary draw.io libraries (mxGraph is fine, but no "AWS icons" or "Google Cloud icons" — those are 3rd party).
- Don't try to import external images (user has to add them in the editor).

## Workflow

```
1. Get description: nodes + edges + layout
2. Read the drawio-xml-template below
3. Fill in nodes, edges, positions
4. Output .xml file
5. Tell user: "open https://app.diagrams.net/?url=file:///path/to/file.xml" 
   (or just open app.diagrams.net and import the .xml)
```

## Input requirements

Ask the user for whatever's missing:

1. **What to draw**: 1-2 sentence description of the diagram
2. **Layout**: top-to-bottom (TB), left-to-right (LR), or free-form
3. **Number of nodes**: typically 5-15. > 20 is too many; split into 2.
4. **Color scheme**: 1-color (clean) or multi-color (emphasis)? Default: 2-color.
5. **Output size**: typically 1200×800 px (for graphical abstract on website) or 800×500 (for paper)

## Output format

```
### Input
<description, e.g. "Graphical abstract for paper: Data → Preprocess → Train → Eval → Publish, with 4 main contributions highlighted">

### Output
<path to .xml file, e.g. "out/graphical_abstract.xml">

### How to open
1. Go to https://app.diagrams.net
2. File → Open from Device → select out/graphical_abstract.xml
3. Edit visually
4. Export as PDF / PNG / SVG
```

## Common pitfalls

1. **Too dense**: > 15 nodes per diagram. Split into 2.
2. **Tiny text**: use `fontSize=14` minimum.
3. **No arrows**: every node should have at least one incoming or outgoing arrow.
4. **Same color for all**: use 2-3 colors. Highlight key nodes (e.g. the novel contribution).
5. **No labels on arrows**: long pipelines should label what flows ("data", "model", "loss").

## When to ask before drawing

- **No description** → "Describe your diagram: 1-2 sentences. What are the boxes? How are they connected?"
- **Wants editable in draw.io UI** → "Yes, the .xml is fully editable. Open in app.diagrams.net."
- **Wants high-res output** → "draw.io can export to PDF/SVG. For PNG, use the export function (File → Export As → PNG, 300 DPI)."

## Examples

`examples/` contains 2-3 real before/after pairs (graphical abstract + roadmap) from our 96-paper corpus.

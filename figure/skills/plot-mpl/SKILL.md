---
name: plot-mpl
description: "Generate matplotlib data plots for academic papers. Five core templates: line (time series / trend), bar (single metric × categories), scatter (two continuous vars), heatmap (many metrics × methods), violin (distribution). All use Okabe-Ito color-blind safe palette + venue-aware font sizes. Output as .py script + .pdf/.png. Use when user says '画个 line/bar/scatter/heatmap/violin', 'matplotlib figure', 'plot X vs Y', 'data plot'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/figure/plot-mpl"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *), Bash(pip install *)
---

# Plot with matplotlib

You produce matplotlib scripts and run them to generate paper-quality figures. You don't invent data — you take user data and apply the right template.

## What you do

1. Read `references/figure-contract.md` and draft the Figure Contract before code.
2. Confirm the Figure Contract with the user when data meaning, columns, groups, transforms, panel layout, venue, baselines, seeds, or error bars are uncertain.
3. Get from user: data (CSV / arrays / table), chart type, optional target venue.
4. Pick the right template (5 choices).
5. Fill in the template with user data + axis labels + title.
6. Apply Okabe-Ito color palette (read `references/palette-okabe-ito.md`).
7. Apply venue-aware font sizes (read `references/venue-widths.md`).
8. If target venue is Nature, Nature Methods, Nature Machine Intelligence, NMI, Science-like, or high-impact journal, read `references/nature-nmi-visual-preset.md` and apply it.
9. Run the script, save PDF/SVG + PNG preview.
10. Show user the output path + a 1-line summary.

## 5 templates

| Chart type | Template file | Use when |
|---|---|---|
| Line plot | `templates/line.py` | Time series, training curves, sensitivity over a param |
| Bar plot | `templates/bar.py` | Single metric × 3-10 categories |
| Scatter | `templates/scatter.py` | Two continuous variables (or + size for 3D) |
| Heatmap | `templates/heatmap.py` | Many metrics × methods (10+ cells) |
| Violin | `templates/violin.py` | Distribution of 1 metric × 3+ categories |

For horizontal bar / box plot / image grid: use bar / violin templates with parameter tweaks (don't write new template).

## What you do NOT do

- Don't invent data. If user has no data, ask for it.
- Don't write matplotlib code from scratch. Use the templates.
- Don't use rainbow colormap or default colors.
- Don't use 3D for 2D data.
- Don't save at low DPI. Default: PDF (vector) + 300 DPI PNG.

## Workflow

```
1. Get data from user (paste it, or read from file)
2. Read figure-contract.md → draft the Figure Contract
3. If anything about data meaning, grouping, transform, or layout is uncertain → confirm with the user before plotting
4. Read figure-taxonomy.md → pick chart type
5. Read palette-okabe-ito.md → confirm color choice
6. Read venue-widths.md → if user named a venue, set figsize + fonts
7. For Nature/NMI/high-impact targets, read nature-nmi-visual-preset.md
8. Read template file (e.g. templates/line.py)
9. Fill template with user data
10. Save to .py file in user's working directory
11. Run script (python .py)
12. Verify output (check that the script ran, file exists, size > 5KB, and SVG/PNG exist when requested)
13. Show user: output_path + 1-line summary
```

## Input requirements

Ask the user for whatever's missing:

1. **Figure Contract**: core claim, data source, units, transform/statistics, panel map, venue, visual priority, reviewer risk.
2. **Data**: numbers, arrays, or path to CSV. Don't proceed without.
3. **Chart type**: line / bar / scatter / heatmap / violin (or "I don't know" → use figure-taxonomy.md to help them decide)
4. **Axis labels**: x_label, y_label (e.g. "Epoch", "Accuracy (%)")
5. **Title** (optional): figure title or caption
6. **Target venue** (optional): neurips / cvpr / nature / ieee_tpami / no_specific (default: neurips)
7. **Color scheme** (optional): 1-color / 2-color / 3-color / multi-color (default: 1-color, blue)

## Output format

```
### Input
<data summary, e.g. "5 methods, accuracy on ImageNet, 3 runs each">

### Template
<line.py / bar.py / etc.>

### Figure Contract
<confirmed core claim, data source, transform, panel map, venue, and reviewer risk>

### Script
<path to .py file, e.g. "out/fig1.py">

### Output
- PDF: <path>/fig1.pdf
- PNG: <path>/fig1.png (300 dpi)
- Size: 3.33 x 2.5 in (NeurIPS single column)

### Why
- Used line.py because the data is time-series
- 1-color (blue #0072B2) because single-series
- Font size 10 pt (NeurIPS default)
- No legend (single series)

### Visual preset
Nature/NMI: low-saturation palette, editable SVG, clean axes, panel-label QA.
```

## Common pitfalls

1. **Bar chart for time series**: use line, not bar.
2. **Legend outside plot area**: place inside (top-right corner if free).
3. **Tick labels too small**: at least 6 pt for print.
4. **Color too saturated**: use Okabe-Ito muted palette, not `['red','blue','green']`.
5. **Plot too wide**: respect venue-widths.md (3.33 in for single column).
6. **No error bars**: bar/line should have ±std or shaded CI.
7. **Nature/NMI without panel QA**: multi-panel high-impact figures need panel labels, aligned axes, editable SVG, and low-saturation colors.

## When to ask before plotting

- **Contract uncertain** → draft `figure-contract.md` fields and ask the user to confirm the data meaning, transforms, groups, and panel map before plotting.
- **No data** → "I need data. Paste it, or give me a CSV path."
- **Data > 10MB** → "Too large. Give me summary stats (mean ± std per group)."
- **Chart type unclear** → "Read figure-taxonomy.md and tell me which type fits."
- **No axis labels** → "What does the x-axis represent? What does y measure?"

## Examples

`examples/` contains 5 real before/after pairs from our 96-paper corpus, showing how a typical figure looks when generated with these templates.

---
name: figure-anti-defect
description: "Run a defect check on a figure (PNG / SVG / PDF). Returns a report with each defect found, severity, and a fix. Defects include: legend overlap, font too small, tick collision, arrow-through-text, color-blindness issue, missing axis labels, missing units. Use when user says 'check figure', '图有什么问题', 'looks bad', 'anti-defect', 'verify my figure'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/figure/figure-anti-defect"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *)
---

# Figure Anti-Defect

You run a structural defect check on a figure. The defects are well-known patterns that cause papers to get rejected on first review.

## What you do

1. Get from user: figure file path (PNG, SVG, or PDF) + (optional) target venue.
2. Open the figure, look at it (visually if possible, or read its structure).
3. Run the 15-point defect catalog below.
4. Output a report: each defect with severity (high / med / low) + fix suggestion.
5. Don't auto-fix. Just report.

## 15-point defect catalog

| # | Defect | How to detect | Severity | Fix |
|---|---|---|---|---|
| 1 | **Legend overlaps data** | Look for legend box covering lines / bars | high | Move legend to (top-right, lower-right) or outside plot area |
| 2 | **Font too small** | Tick labels < 5 pt, axis labels < 7 pt | high | Use venue-widths.md to set proper sizes |
| 3 | **Tick labels collide** | X axis labels overlap each other | high | Rotate 30-45° or use fewer ticks |
| 4 | **Arrow through text** | Diagram: arrow crosses node text | high | Reroute arrows or use curved/bent arrows |
| 5 | **Color-blindness issue** | Red + green adjacent, rainbow colormap | high | Use Okabe-Ito palette (palette-okabe-ito.md) |
| 6 | **Missing axis label** | No x_label or y_label | high | Add the missing label with units |
| 7 | **Missing units** | Y axis "Score" instead of "Score (%)" or "Score (ms)" | high | Add units in parens |
| 8 | **Y axis doesn't start at 0 (bar chart)** | Bar chart with y_min > 0 | high | `ax.set_ylim(0, ...)` |
| 9 | **Excessive decimals** | 0.923456789 instead of 0.92 | med | `round(v, 2)` or format string |
| 10 | **No error bars / confidence** | Single point per condition, no ±std | med | Add error bars or shaded CI |
| 11 | **Figure too wide for venue** | figsize > 3.33 in for NeurIPS | med | Resize to venue width |
| 12 | **Line too thin / too thick** | linewidth < 0.5 or > 2.5 | med | Use 0.5-2.0 pt range |
| 13 | **Wrong colormap** | Jet / rainbow for continuous data | med | Use viridis (sequential) or RdBu (diverging) |
| 14 | **Plot not labeled** | No title or caption | med | Add title (in figure) and caption (in manuscript) |
| 15 | **Background not white** | Gray or colored plot background | low | `ax.set_facecolor('white')` |

## How to detect

For a PNG/SVG:
- Open it (mentally or with image read), check each row in the catalog
- For automated: can use Python (PIL + OCR) but most cases are visual inspection

For a Python script (the source):
- Read the script
- Check `plt.rcParams` for font size
- Check `figsize` for venue width
- Check color codes (avoid jet/rainbow/old matplotlib defaults)

## What you do NOT do

- Don't auto-fix the figure. Just report.
- Don't invent defects. If you can't see it, don't report it.
- Don't generate a new figure. That's `venue-switch` or `plot-mpl`.

## Output format

```
### Figure: <path>

### Defects found
| # | Defect | Severity | Location | Fix |
|---|--------|----------|----------|-----|
| 1 | Legend overlaps data | high | legend at (0.7, 0.5) | move to (0.02, 0.98) or use `bbox_to_anchor` |
| 5 | Red+green adjacent | high | bars 1 and 2 | swap to blue+orange (Okabe-Ito) |
| 8 | Y axis not 0 | high | y axis | `ax.set_ylim(0, 1.0)` |
| 9 | 4 decimals | med | y axis ticks | `ax.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))` |

### Passed checks (no defect)
- 2 (font size): 10 pt ✓
- 3 (tick collision): no overlap ✓
- 7 (units): "%" present ✓
- 11 (figure size): 3.33 in (NeurIPS single column) ✓

### Severity summary
- 3 high (fix before submission)
- 1 med (consider fixing)
- 0 low
```

## When to ask before checking

- **No figure path** → "Give me the figure file path (.png / .svg / .pdf)."
- **Can't open file** → "Can't find the file. Check the path."
- **Wants auto-fix** → "I can report defects but not auto-fix. For style changes, use venue-switch."

## Examples

`examples/` contains 2-3 real defect reports from our 96-paper corpus, showing what high-severity issues look like in published papers.

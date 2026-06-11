# Figure Defect Catalog (15 Common Errors)

> Hand-curated. Inspired by the "render→view→fix" loop pattern from public industry descriptions, but **all specific errors and fixes are independently compiled** from our 96-paper corpus and general Wikipedia principles on misleading graphics.

## 15 Errors

### 1. Legend covers data (high)
- Symptom: legend box in middle of plot, covering line / bar
- Detection: look at figure
- Fix: move to plot corner (top-right, lower-right) or use `bbox_to_anchor=(1.02, 1)`

### 2. Font too small (high)
- Symptom: tick label < 5pt, axis label < 7pt
- Detection: read `plt.rcParams`
- Fix: use venue-widths.md font sizes

### 3. Tick labels overlap (high)
- Symptom: x axis "Method1 Method2 Method3..." overlap into a mess
- Detection: look at figure
- Fix: rotate 30-45° or fewer ticks (e.g. `MaxNLocator(nbins=5)`)

### 4. Arrow through text (high)
- Symptom: TikZ/drawio figure, arrow穿过 node text
- Detection: look at figure
- Fix: re-layout or use弯曲 arrows (`to[bend left=30]`)

### 5. Color-blind unsafe (high)
- Symptom: red + green adjacent, rainbow colormap
- Detection: look at figure or read colormap name
- Fix: change to Okabe-Ito (palette-okabe-ito.md)

### 6. Missing axis label (high)
- Symptom: no x_label or y_label
- Detection: read script or look at figure
- Fix: add label, with units

### 7. Missing units (high)
- Symptom: y axis "Score" not "Score (%)" or "Score (ms)"
- Detection: look at figure
- Fix: `ax.set_ylabel('Score (%)')`

### 8. Bar chart Y not from 0 (high)
- Symptom: bar chart y_min > 0, visual夸张
- Detection: look at y axis
- Fix: `ax.set_ylim(0, max*1.1)`

### 9. Too many decimals (med)
- Symptom: y axis "0.923456789"
- Detection: look at y axis
- Fix: `FormatStrFormatter('%.2f')` or `round(v, 2)`

### 10. No error bars (med)
- Symptom: each condition single point, no ±std
- Detection: look at bar / line
- Fix: bar add `yerr=std`, line add `fill_between(x, y-std, y+std)`

### 11. Figure too wide (med)
- Symptom: submit to NeurIPS, figsize = (6.0, 4.0) (double column wide)
- Detection: `plt.rcParams['figure.figsize']`
- Fix: change to single column width per venue-widths.md

### 12. Line width not consistent (med)
- Symptom: linewidth = 0.2 (too thin) or 4.0 (too thick)
- Detection: `plt.rcParams['lines.linewidth']`
- Fix: between 0.5-2.0 pt

### 13. Wrong colormap (med)
- Symptom: use jet / rainbow for continuous data
- Detection: `cmap=` parameter
- Fix: sequential data use viridis / Blues, diverging use RdBu

### 14. No title (med)
- Symptom: no title, no caption
- Detection: `ax.set_title()` / paper figure caption
- Fix: add title (in figure) + caption (in manuscript)

### 15. Background not white (low)
- Symptom: ax.set_facecolor('gray')
- Detection: read script
- Fix: delete, default white

## Severity Classification

| Severity | Impact |
|---|---|
| high | Reviewer will immediately see the problem, must fix |
| med | Improvement, not fixing is not fatal |
| low | Style preference, almost no impact |

## 96 Corpus Statistics

In our 96 Figure 1's:
- ~30% have legend position issues (although readable)
- ~20% have too-small fonts
- ~10% missing units
- ~5% color-blind unsafe
- Most have **at least 1 improvable point**

This shows "anti-defect" tools have real value — top-journal papers also have defects.

## How to Use for self-test

`tests/test_anti_defect.py` runs 96 real figures, reports per-figure defect count and type. If your self-made figure has fewer defects than the 96 real ones, you did better than the median NeurIPS paper.

## Sources

- Public industry descriptions of "render→view→fix" loop pattern
- Wikipedia "Misleading graph" + "Chartjunk"
- Tufte "The Visual Display of Quantitative Information" (public)
- Our 96-paper corpus observation

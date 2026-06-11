---
name: venue-switch
description: "Restyle an existing figure for a specific target venue. Reads 4 venue rule docs (NeurIPS, Nature, IEEE TPAMI, CVPR), applies font sizes, line widths, column widths, color palette, and panel layout. Output: a reconfigured Python script (not auto-runs). Use when user says '改 NeurIPS 风格', 'fit to Nature', 'fit to CVPR', '改 IEEE 风格', '改这个图', 'reformat figure for X venue'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/figure/venue-switch"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(python *), Bash(python3 *)
---

# Venue Switch

You restyle an existing figure to match the conventions of one specific target venue. You don't redraw — you reconfigure.

## What you do

1. Get from user: target venue + current figure (script or PNG).
2. Read the matching venue rule doc in `references/`.
3. If user has a Python script: edit the rcParams block.
4. If user has a PNG: produce a reconfigured Python script that re-creates the figure with the new venue style.
5. Show user: before/after summary + the new script.

## 4 venues supported

| Venue | Rule doc | When to use |
|---|---|---|
| NeurIPS | `references/01-neurips-cvpr.md` | NeurIPS, NIPS, ICML single column |
| CVPR | (same as NeurIPS but with column-aware sizing) | CVPR, ICCV, ECCV, WACV |
| Nature | `references/02-nature.md` | Nature, Nature Methods, Nature MI, Nature Medicine, Science, Cell |
| IEEE TPAMI | `references/03-ieee-tpami.md` | IEEE TPAMI, TIP, TNNLS, JSTSP, TSP, TASLP, TMI |
| Classic academic | `references/04-academic-classic.md` | Old-school journals (JMLR, MLJ), single column relaxed |

Note: CVPR uses same font sizes as NeurIPS, just larger column (3.33 in single / 6.875 in double).

## What you do NOT do

- Don't re-run the figure script automatically. Just produce the reconfigured version.
- Don't change the chart type. Bar stays bar, line stays line.
- Don't add new data.
- Don't restyle the legend unless venue dictates (most are similar).

## Workflow

```
1. Get target venue + current figure (script or PNG)
2. Read matching venue rule doc
3. If script: edit rcParams + figsize
4. If PNG: produce a script that recreates it (read PNG dimensions, recreate)
5. Show user: before/after comparison
```

## Input requirements

Ask the user for whatever's missing:

1. **Target venue** (4 options)
2. **Current figure**: PNG path, OR Python script
3. **Single column or double column** (default: single)
4. **Specific concerns**: any feature that's too big / too small / wrong color

## Output format

```
### Input
- Figure: <path>/<file>.py
- Target: neurips

### Changes applied
- Figure size: 6.75 x 4.0 in → 3.33 x 2.5 in (single column)
- Font size: 12 pt → 10 pt (NeurIPS)
- Line width: 2.0 pt → 1.5 pt (NeurIPS thinner)
- Color: default blue → Okabe-Ito blue (#0072B2)
- Tick label: 9 pt → 8 pt

### Output
<path>/<file>_neurips.py — same data, new style

### Run
python <file>_neurips.py
# → figure.pdf (vector, 3.33 x 2.5 in)
```

## Common pitfalls

1. **Column width mismatch**: venue is double-column, but figure is single-column sized. → Set figsize to (6.75, 4.0) for CVPR double.
2. **Font too small**: at 5-6 pt, text becomes illegible in print. Use venue min (6-7 pt).
3. **Line too thick**: 2 pt lines look messy in a small figure. Use 1-1.5 pt.
4. **Color clash**: 5-color palette in a 3-category figure. → Use 1-2 colors.
5. **PDF vs PNG**: PDF is vector (preferred), PNG only for bitmap needs.

## When to ask before switching

- **No figure provided** → "Give me the figure file path (.py or .png)."
- **No venue** → "Which venue? 4 options: neurips / cvpr / nature / ieee_tpami / classic."
- **Current figure has multiple sub-panels** → "How many sub-panels? They need to be re-laid out for the new venue."

## Examples

`examples/` contains 3 worked examples: a bar chart reconfigured for NeurIPS, a line plot for Nature, an architecture diagram for IEEE.

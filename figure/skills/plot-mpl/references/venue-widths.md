# 4 Major Venues' Font Size + Column Width Specification

> Data from each venue's official LaTeX template user guide + our 96-paper corpus actual measurement.

## 4 Major Venues Quick Reference

| Venue | Single column | Double column | Caption font | Axis label | Tick | Line width |
|---|---|---|---|---|---|---|
| **NeurIPS** | 3.33 in / 8.46 cm | N/A (single) | 10 pt | 10 pt | 8 pt | 0.5 pt |
| **CVPR** | 3.33 in / 8.46 cm | 6.875 in / 17.46 cm | 8 pt | 8 pt | 6 pt | 0.5 pt |
| **ICML** | 3.33 in / 8.46 cm | 6.75 in / 17.15 cm | 9 pt | 9 pt | 7 pt | 0.5 pt |
| **Nature** | 1 col = 89 mm = 3.5 in | 183 mm = 7.2 in | 7 pt | 6-7 pt | 5-6 pt | 0.25-0.5 pt |
| **IEEE TPAMI** | 3.5 in / 8.89 cm | 7.16 in / 18.19 cm | 8 pt | 8 pt | 6 pt | 0.5 pt |

## Font Size Heuristics

- **Figure caption font = body text font** (e.g. NeurIPS body 10pt → caption 10pt)
- **Axis label font ≤ caption font** (never larger than caption)
- **Tick label font < axis label** (e.g. 6pt vs 8pt)
- **Don't go below 5pt** (illegible in print)

## Column Width Heuristics

- 96 corpus: Kaiming派 **single图 3.3-3.5 in** (single column)
- Nature single column = 89 mm = **3.5 in**, double column = 183 mm = **7.2 in**
- Double column图 **don't use满 7.2 in**, leave 0.1 in margin, actual = 7.0 in
- **Single图多于 7.2 in**: should split into (a) (b) (c) three sub-figures

## Output Format

- **Preferred vector**: PDF or SVG (zoom无损)
- **Not recommended PNG**: unless venue explicitly requires位图
- **DPI**: at least 300 dpi (print), 600 dpi (poster)
- **matplotlib default `savefig('out.pdf')`**: vector
- **matplotlib `savefig('out.png', dpi=300)`**: bitmap

## matplotlib One-Click Venue Switch

```python
def apply_venue_style(venue='neurips'):
    import matplotlib.pyplot as plt
    if venue == 'neurips':
        plt.rcParams.update({
            'font.size': 10,
            'axes.titlesize': 10,
            'axes.labelsize': 10,
            'xtick.labelsize': 8,
            'ytick.labelsize': 8,
            'legend.fontsize': 9,
            'lines.linewidth': 1.0,
            'figure.figsize': (3.33, 2.5),
        })
    elif venue == 'cvpr':
        plt.rcParams.update({
            'font.size': 8,
            'axes.labelsize': 8,
            'xtick.labelsize': 6,
            'ytick.labelsize': 6,
            'figure.figsize': (3.33, 2.5),  # Single column
        })
    elif venue == 'nature':
        plt.rcParams.update({
            'font.size': 7,
            'axes.labelsize': 6,
            'xtick.labelsize': 5,
            'ytick.labelsize': 5,
            'figure.figsize': (3.5, 2.6),  # Single column
        })
    elif venue == 'ieee_tpami':
        plt.rcParams.update({
            'font.size': 8,
            'axes.labelsize': 8,
            'xtick.labelsize': 6,
            'ytick.labelsize': 6,
            'figure.figsize': (3.5, 2.6),  # Single column
        })
```

## How to Layout Double-Column Figures

CVPR / IEEE double column图 = **3.33 in + 0.1 in gutter = 6.66 in** (double column)
Actual = **6.75 in** (含 gutter偏置)

```python
fig, ax = plt.subplots(figsize=(6.75, 4.0))  # Double column CVPR
# or
fig, ax = plt.subplots(figsize=(3.33, 2.5))  # Single column
```

## Figure 1 Required

Per our 96-paper corpus, **Figure 1 is always bigger than other figures** (more panels, self-contained):
- Kaiming派 Figure 1: 3.33 in wide, 3-4 sub-panels
- Nature派 Figure 1: 7.2 in wide (double column), 6-8 sub-panels
- IEEE派 Figure 1: 3.5 in wide (single column), 3-5 sub-panels

**Figure 1 caption length**:
- Kaiming派: 50-100 words (concise)
- Nature派: 200-400 words (self-contained)
- IEEE派: 80-150 words

## Sources

- NeurIPS 2024 LaTeX template (official, public)
- CVPR 2024 template (official, public)
- Nature official figure guidelines (public web)
- IEEE TPAMI LaTeX class (public)
- Our 96-paper corpus actual figure measurement

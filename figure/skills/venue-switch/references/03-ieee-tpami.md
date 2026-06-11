# IEEE TPAMI / TIP / TNNLS Style (IEEE Family)

> Data from IEEE LaTeX class (public) + our 96-paper corpus measurement.

## Single + Double Column

- **Single column**: 3.5 in (88.9 mm)
- **Double column**: 7.16 in (181.8 mm)
- **Figure height**: ≤ 8.75 in (22.2 cm)
- **Caption font**: 8 pt (TPAMI default)
- **Axis label**: 8 pt
- **Tick label**: 6 pt
- **Legend**: 7 pt
- **Line width**: 0.5-1.0 pt
- **PNG**: 300 dpi minimum

## Palette (IEEE style)

IEEE系 prefers **few colors** (1-2 main colors + gray):
- Main: Blue `#0072B2`
- Emphasis: Red `#D55E00`
- Baseline: Gray `#999999`

Our corpus IEEE 14 papers all遵循:
- Most use 1 main color
- "Our method" red, baseline gray
- Not超过 3 colors

## matplotlib One-Click Configuration

```python
def apply_ieee_tpami_style(column='single'):
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        'font.size': 8,
        'axes.titlesize': 8,
        'axes.labelsize': 8,
        'xtick.labelsize': 6,
        'ytick.labelsize': 6,
        'legend.fontsize': 7,
        'lines.linewidth': 0.75,
        'lines.markersize': 4,
        'figure.figsize': (3.5, 2.6) if column == 'single' else (7.16, 4.0),
    })
```

## IEEEtran.cls Integration

```latex
\documentclass[journal]{IEEEtran}
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.16}

% Font commands
% \footnotesize = 8pt
% \scriptsize = 7pt
% \tiny = 6pt
```

## Caption Template (IEEE journals)

> "Fig. 1. Overview of the proposed method. (a) Encoder. (b) Decoder. The encoder extracts features from input, and the decoder reconstructs the output. Compared to the baseline, our method improves by 3.7% (Table I)."

Features:
- Short (1-3 sentences, 80-150 words)
- Uses "Fig." (abbreviation) not "Figure"
- Uses "Table I" not "Table 1" (IEEE prefers Roman numerals)

## IEEE 96 Papers Common Patterns

1. **TPAMI long paper ≥ 8 figures + 3-5 main results tables**
2. **Figure caption below figure** (IEEE required)
3. **Table caption above table** (differs from Nature/CS top-tier)
4. **Formula uses `eq.`** not `Equation`
5. **Algorithm block uses `\begin{algorithm}`** standalone environment

## Font Size vs. CS Top-tier (Comparison)

| Element | IEEE TPAMI | NeurIPS |
|---|---|---|
| Caption | 8 pt | 10 pt |
| Axis label | 8 pt | 10 pt |
| Tick | 6 pt | 8 pt |
| Line width | 0.75 pt | 1.5 pt |
| Single column wide | 3.5 in | 3.33 in |

## Sources

- IEEE official LaTeX class (public)
- IEEE Author Center guidelines (public)
- Our 96 corpus IEEE 14 papers
- Swin, Restormer, MWFormer, Compressed Sensing actual measurement

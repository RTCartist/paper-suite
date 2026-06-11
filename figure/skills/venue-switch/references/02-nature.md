# Nature / Science Style (Nature Methods, Nature MI, Nature Medicine, Science, Cell)

> Data from Nature official figure guidelines (public web) + our 96-paper corpus measurement.

## Single + Double Column

- **Single column**: 89 mm = 3.5 in
- **Double column**: 183 mm = 7.2 in
- **Figure height**: ≤ 240 mm (double column)
- **Caption font**: 7 pt
- **Axis label**: 6-7 pt
- **Tick label**: 5-6 pt
- **Line width**: 0.25-0.5 pt (Nature thinner)
- **PNG**: 300 dpi minimum, 600 dpi for print

## Palette (Nature style)

Nature prefers **柔和 colored fills**:
- Main: Blue `#0072B2` (same as Okabe-Ito)
- Emphasis: Red `#D55E00`
- Gray scale: `#999999`
- **Forbidden**: 鲜艳原色 (大红大绿), 黑色填充

Our corpus Nature系 13 papers all遵循:
- 6-8 distinguishing colors (colored figure)
- Font size比 CS top-tier smaller
- Lines thinner (0.25-0.5 pt)
- Almost no thick black borders

## matplotlib One-Click Configuration

```python
def apply_nature_style(column='single'):
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        'font.size': 7,
        'axes.titlesize': 7,
        'axes.labelsize': 6,
        'xtick.labelsize': 5,
        'ytick.labelsize': 5,
        'legend.fontsize': 6,
        'lines.linewidth': 0.5,
        'lines.markersize': 3,
        'figure.figsize': (3.5, 2.6) if column == 'single' else (7.2, 4.0),
    })
```

## Caption Template (Nature journal final)

**Important**: Nature editor requires caption **self-contained**, 200-400 words, reader不看正文能懂图.

> "Figure 1. The proposed method for protein structure prediction. (a) The input is a multiple sequence alignment. (b) The Evoformer block uses attention and geometric reasoning. (c) The structure module refines 3D coordinates. (d) Predicted structure (left) vs experimental (right) for 5 challenging CASP14 targets. Our method achieved 0.96 Å median backbone accuracy, surpassing previous SOTA by 0.4 Å (Table 1). See Methods for details."

## Nature系 96 Papers Common Patterns

1. **Figure 1 is multi-panel self-contained图** (6-8 sub-panels), almost takes whole page double column
2. **Main result uses figure + table mixed** (figure给趋势, table给数字)
3. **Extended Data standalone file** (5-10 supplementary figures)
4. **Method figures用蓝色调**, result figures用暖色调
5. **Figure 1 is manuscript's "门面"**——比 CS top-tier花 2-3 倍

## Font Size vs. CS Top-tier (Comparison)

| Element | Nature | NeurIPS |
|---|---|---|
| Caption | 7 pt | 10 pt |
| Axis label | 6-7 pt | 10 pt |
| Tick | 5-6 pt | 8 pt |
| Legend | 6 pt | 8 pt |
| Line width | 0.5 pt | 1.5 pt |
| Single column wide | 3.5 in | 3.33 in |

## Sources

- Nature official figure guidelines (public web)
- Our 96 corpus Nature/Sci/Cell 13 papers
- AlphaFold series papers actual measurement

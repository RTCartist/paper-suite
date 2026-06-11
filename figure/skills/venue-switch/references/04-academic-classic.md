# Classic Academic Style (JMLR, MLJ, Single Column Relaxed)

> Data from JMLR / MLJ / old-school journals style guides + our 96-paper corpus (LeNet, AlexNet, VGG, etc.) measurement.

## Single Column Relaxed (JMLR / MLJ style)

- **Single column wide**: 4.5 in (JMLR) / 4.0 in (MLJ)
- **Figure height**: ≤ 6.0 in
- **Caption font**: 9-10 pt
- **Axis label**: 9-10 pt
- **Tick label**: 7-8 pt
- **Line width**: 1.0-1.5 pt (old-school偏粗)
- **PNG**: 300 dpi minimum

## Palette (Classic style)

Old-school papers (LeNet, AlexNet, VGG) use **black-and-white + 1 emphasis color**:
- Main line: Black `#000000` (1.5 pt)
- Emphasis: Red `#D55E00` or blue `#0072B2` (1.5 pt)
- Gray: Light gray `#999999` (1.0 pt, baseline)

Our corpus Classic 10 papers almost all **only use 1-2 colors**.

## matplotlib One-Click Configuration

```python
def apply_classic_style():
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        'font.size': 9,
        'axes.titlesize': 9,
        'axes.labelsize': 9,
        'xtick.labelsize': 7,
        'ytick.labelsize': 7,
        'legend.fontsize': 8,
        'lines.linewidth': 1.5,
        'lines.markersize': 5,
        'figure.figsize': (4.5, 3.0),  # JMLR single column
    })
```

## Classic 96 Papers Common Patterns

1. **Figure大字号粗** (font 9-10, line 1.5 pt)
2. **Few colors**: black-and-white + 1 emphasis
3. **Figure caption 1-2 sentences** (concise, not like Nature long)
4. **Short行 figure caption** (50-100 words)
5. **Black-and-white print priority** (grayscale safe)

## When to Use Classic

- **Submit to JMLR / MLJ**: strict by this
- **arXiv single column relaxed version**: suitable
- **arXiv double column version (NeurIPS style)**: suitable

Don't submit Classic to NeurIPS/CVPR (will be too wide).

## Font Size vs. NeurIPS (Comparison)

| Element | Classic (JMLR) | NeurIPS |
|---|---|---|
| Caption | 9-10 pt | 10 pt |
| Axis label | 9-10 pt | 10 pt |
| Tick | 7-8 pt | 8 pt |
| Line width | 1.5 pt | 1.5 pt (same) |
| Single column wide | 4.5 in | 3.33 in |

## Sources

- JMLR style guide (public)
- MLJ author guidelines (public)
- Our 96 corpus Classic 10 papers (LeNet, AlexNet, VGG, GoogLeNet, Dropout, BN, Adam, GAN, VAE, ImageNet)

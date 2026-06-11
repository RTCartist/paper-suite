# Okabe-Ito Color-Blind Safe Palette (Wong 2011)

> Based on Okabe & Ito 2008 paper (CC BY) and Nature Methods Wong 2011 (open journal). We use this palette so that color-blind readers (8% of men + 0.5% of women) can distinguish our series.

## Main palette (8 colors)

| Name | HEX | RGB | Use |
|---|---|---|---|
| Black | `#000000` | (0, 0, 0) | Main body, lines |
| Orange | `#E69F00` | (230, 159, 0) | Series 1 |
| Sky blue | `#56B4E9` | (86, 180, 233) | Series 2 |
| Bluish green | `#009E73` | (0, 158, 115) | Series 3 |
| Yellow | `#F0E442` | (240, 228, 66) | Series 4 |
| Blue | `#0072B2` | (0, 114, 178) | Series 5 |
| Vermillion | `#D55E00` | (213, 94, 0) | Series 6 |
| Reddish purple | `#CC79A7` | (204, 121, 167) | Series 7 |

## Grayscale (1 color)

| Gray | HEX | Use |
|---|---|---|
| Medium gray | `#999999` | Less-important baseline / annotation |

## Sequential use

If only plotting 3-4 series, use this order:
1. Blue `#0072B2`
2. Orange `#E69F00`
3. Bluish green `#009E73`
4. Vermillion `#D55E00`
5. Reddish purple `#CC79A7`

## Don't use these (not color-blind safe)

- ❌ Pure red `#FF0000` + pure green `#00FF00` (red-green colorblind can't see it)
- ❌ Blue `#0000FF` + purple `#8B00FF` (color-weak hard to distinguish)
- ❌ Yellow `#FFFF00` + white `#FFFFFF` (brightness too close)
- ❌ Rainbow / Jet colormap (not color-blind safe)
- ❌ Default matplotlib colors (overlap when printed in grayscale)

## Grayscale-print safe

If users print their figure in black-and-white (many conference papers do), **only use 2-3 colors with different "brightness"**:
- Black (brightness 0%)
- Orange (brightness ~50%)
- Light yellow (brightness ~80%)

Or use line styles (solid / dashed / dotted), not just colors.

## Empirical (from our 96-paper corpus)

- Kaiming派 (ResNet, MAE, MoCo, Focal) uses **black-and-white lines** + red/blue emphasis
- Nature派 (AlphaFold, U-Net) uses **colored fills** + 6-8 distinguishing colors
- IEEE派 (Swin, Restormer) **few colors**, mostly 1-2 main colors + gray

**Conclusion**: Choose 1-2 main colors + gray = you can never go wrong.

## matplotlib integration

```python
import matplotlib.pyplot as plt
from cycler import cycler
plt.rcParams['axes.prop_cycle'] = cycler(color=[
    '#0072B2', '#E69F00', '#009E73', '#D55E00',
    '#CC79A7', '#56B4E9', '#F0E442', '#000000',
])
```

## Citations

- Okabe & Ito 2008, "Color Universal Design"
- Wong 2011, Nature Methods 8:441, "Points of view: Color blindness"
- https://jfly.uni-koeln.de/color/ (CC BY)

---

## Semantic palette (recommended for academic figures)

Naming colors by **role** rather than by hue gives consistent multi-panel figures.
This is the same convention used by figures4papers (which powers our `nature-figure`
sub-skill) and is widely adopted in Nature Machine Intelligence multi-panel figures.

```python
PALETTE = {
    # Primary / hero method
    'blue_main':      '#0F4D92',
    'blue_secondary': '#3775BA',

    # Positive / improvement shades
    'green_1': '#DDF3DE',
    'green_2': '#AADCA9',
    'green_3': '#8BCF8B',

    # Baseline / contrast
    'red_1':      '#F6CFCB',
    'red_2':      '#E9A6A1',
    'red_strong': '#B64342',

    # Neutral support
    'neutral_light': '#CFCECE',
    'neutral_mid':   '#767676',
    'neutral_dark':  '#4D4D4D',
    'neutral_black': '#272727',

    # Accent (use sparingly)
    'gold':    '#FFD700',
    'teal':    '#42949E',
    'violet':  '#9A4D8E',
    'magenta': '#EA84DD',
}
```

**Semantic mapping convention**:
`blue_main` = your method / hero series. `green_3` = positive variants. `red_strong` = baselines.
`neutral_light` = reference / background. Apply this consistently across every panel in the figure.

---

## NMI pastel palette (recommended for dense multi-panel Nature-style figures)

For 1-page multi-panel figures where 4-8 panels must feel visually unified, prefer
**one coherent baseline family** + **one coherent hero family** + neutrals. Do not
maximize hue separation. Inspired by recent *Nature Machine Intelligence* result figures.

```python
PALETTE_NMI_PASTEL = {
    # Baseline / comparison family (cool blue-grey)
    'baseline_dark': '#484878',
    'baseline_mid':  '#7884B4',
    'baseline_soft': '#B4C0E4',

    # Hero / proposed family (lilac → rose)
    'ours_tiny':  '#E4E4F0',
    'ours_base':  '#E4CCD8',
    'ours_large': '#F0C0CC',

    # Background blocks for overview / concept panels
    'bg_lilac': '#E0E0F0',
    'bg_aqua':  '#E0F0F0',
    'bg_peach': '#F0E0D0',

    # Neutral support
    'neutral_light': '#D8D8D8',
    'neutral_mid':   '#A8A8A8',
    'neutral_dark':  '#606060',

    # Accent only for directional annotations
    'delta_up':   '#2E9E44',
    'delta_down': '#E53935',
}

DEFAULT_COLORS_NMI_PASTEL = [
    PALETTE_NMI_PASTEL['baseline_dark'],
    PALETTE_NMI_PASTEL['baseline_mid'],
    PALETTE_NMI_PASTEL['baseline_soft'],
    PALETTE_NMI_PASTEL['ours_tiny'],
    PALETTE_NMI_PASTEL['ours_base'],
    PALETTE_NMI_PASTEL['ours_large'],
]
```

**Use `DEFAULT_COLORS_NMI_PASTEL` when**:
- comparing related model families such as `Tiny / Base / Large`
- building 1-page result atlases where multiple panels must feel visually unified
- matching low-saturation editorial styling rather than maximum category separation

**Practical rule**: The same method family keeps the same hue family in every panel.
Do not recolor a model from blue-grey in panel `a` to green in panel `d` just because
that panel needs more contrast.

---

## Choosing a palette (decision tree)

```
What kind of figure?
├── 1 panel, 1-2 series, CS top-tier (NeurIPS / CVPR)
│     → Okabe-Ito sequential (1-2 colors + gray)
├── 1 panel, 1-2 series, Nature / NMI style
│     → NMI pastel (blue-grey baseline + lilac hero)
├── 1 panel, 3-5 series comparison
│     → Okabe-Ito sequential (5 colors)
├── 1 panel, 5+ series, dense
│     → NMI pastel (use baseline_dark → baseline_soft family)
├── 3+ panel multi-panel, comparison across model families
│     → NMI pastel (use same hue family across panels)
└── Schematic / 概念图
      → semantic PALETTE (blue_main, red_strong, neutral)
```

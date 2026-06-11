# Example 4: Venue Switch

## Scenario

**User**: "I have an arXiv single-column line plot, want to change to Nature journal-final, single column"

**Sub-skill used**: `venue-switch`

## Step-by-step

### 1. Current vs target

| | Current (arXiv) | Target (Nature) |
|---|---|---|
| Figsize | 4.0 x 3.0 in | 3.5 x 2.6 in (single column) |
| Font size | 11 pt | 7 pt |
| Tick size | 9 pt | 5-6 pt |
| Line width | 1.5 pt | 0.5 pt |
| Color | blue #1f77b4 (default) | #0072B2 (Okabe-Ito) |

### 2. venue-switch reads `references/02-nature.md`

Get Nature style:
- font 7
- figsize (3.5, 2.6)
- line width 0.5
- color #0072B2 (Okabe-Ito)

### 3. venue-switch outputs new script

```python
# change: only rcParams block + figsize + color
# everything else unchanged (data, plot type, axis labels)

import matplotlib.pyplot as plt
import numpy as np

# === CHANGE START: old (arXiv) ===
# plt.rcParams.update({'font.size': 11, ...})
# figsize = (4.0, 3.0)
# color = '#1f77b4'
# === CHANGE END ===

# === CHANGE START: new (Nature) ===
plt.rcParams.update({
    'font.size': 7,
    'axes.titlesize': 7,
    'axes.labelsize': 6,
    'xtick.labelsize': 5,
    'ytick.labelsize': 5,
    'legend.fontsize': 6,
    'lines.linewidth': 0.5,
    'lines.markersize': 3,
    'figure.figsize': (3.5, 2.6),
})
COLOR = '#0072B2'  # Okabe-Ito blue
# === CHANGE END ===

# (the rest of the code is unchanged)
x = np.linspace(0, 100, 50)
y = 1 - 0.8 * np.exp(-x / 20) + np.random.normal(0, 0.01, len(x))
fig, ax = plt.subplots()
ax.plot(x, y, color=COLOR, label='Our method')
ax.set_xlabel('Epoch')
ax.set_ylabel('Accuracy')
ax.legend()
plt.tight_layout()
plt.savefig('out_nature.pdf')
plt.savefig('out_nature.png', dpi=300)
```

### 4. Run
```bash
python script_nature.py
# → out_nature.pdf (3.5 x 2.6 in, 7pt, Okabe-Ito blue, 0.5pt line)
```

### 5. Comparison
| | Old (arXiv) | New (Nature) |
|---|---|---|
| Figsize | 4.0 x 3.0 in | 3.5 x 2.6 in |
| Font | 11 pt | 7 pt |
| Line | 1.5 pt | 0.5 pt |
| Color | #1f77b4 (default) | #0072B2 (Okabe-Ito) |

✅ Nature style compliant, ready to submit.

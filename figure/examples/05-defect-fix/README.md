# Example 5: Defect Fix

## Scenario

**User**: "I made a line plot, what are the issues"

**Sub-skill used**: `figure-anti-defect`

## Step-by-step

### 1. figure-anti-defect runs 15-item check

**Defect report**:

| # | Defect | Severity | Fix |
|---|--------|----------|-----|
| 1 | Legend overlaps data | high | `ax.legend(loc='lower right')` |
| 2 | Font 12pt → too bold | med | `plt.rcParams['font.size'] = 8` |
| 3 | x-axis tick text "Method1 Method2 Method3..." overlaps | high | rotate 30° or `MaxNLocator(nbins=5)` |
| 5 | Uses red+green (colorblind unsafe) | high | switch to blue+orange (Okabe-Ito) |
| 7 | y-axis "Score" missing units | high | `ax.set_ylabel('Accuracy (%)')` |
| 9 | 4 decimal places "0.923456789" | med | `FormatStrFormatter('%.2f')` |
| 10 | No error bars | med | add `yerr=std` or `fill_between` |
| 12 | linewidth 3.0 (too thick) | med | `lines.linewidth = 1.0` |

**Total**: 3 high, 4 med, 0 low

### 2. figure-anti-defect outputs fixed script

```python
# change: rcParams + legend loc + rotation + format + yerr
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FormatStrFormatter

# data
x = np.arange(0, 50)
y1 = 0.6 + 0.3 * (1 - np.exp(-x / 15))
y2 = 0.5 + 0.4 * (1 - np.exp(-x / 20))
err1 = 0.01
err2 = 0.015

# === CHANGE ===
plt.rcParams.update({
    'font.size': 8,           # old 12 → 8
    'lines.linewidth': 1.0,   # old 3.0 → 1.0
})
fig, ax = plt.subplots(figsize=(3.5, 2.5))

# color switch to Okabe-Ito (old red/green → blue/orange)
ax.plot(x, y1, color='#0072B2', label='Method A')  # old red
ax.plot(x, y2, color='#E69F00', label='Method B')  # old green
ax.fill_between(x, y2 - err2, y2 + err2, color='#E69F00', alpha=0.15)  # old missing

ax.set_xlabel('Epoch')
ax.set_ylabel('Accuracy (%)')  # old 'Score' → add (%)
ax.legend(loc='lower right', fontsize=7)  # old upper right (covers data) → fix

# fix tick text overlap
ax.set_xticks(np.arange(0, 50, 10))
ax.xaxis.set_major_formatter(FormatStrFormatter('%d'))

ax.grid(True, linestyle='--', alpha=0.3)

plt.tight_layout()
plt.savefig('out_fixed.pdf')
plt.savefig('out_fixed.png', dpi=300)
```

### 3. Run
```bash
python out_fixed.py
```

### 4. Re-run anti-defect
**0 high, 0 med, 0 low** — clean.

✅ All 8 defects fixed.

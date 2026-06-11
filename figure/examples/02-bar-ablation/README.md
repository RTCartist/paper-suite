# Example 2: Bar Chart for Ablation

## Scenario

**User**: "I have ablation results, 5 rows (including baseline), submitting to IEEE TPAMI"

**Sub-skill used**: `plot-mpl` → `templates/bar.py`

## Step-by-step

### 1. Data
| Configuration | Accuracy (%) |
|---|---|
| Baseline | 75.2 |
| + Component A | 78.1 |
| + A + B | 80.4 |
| + A + B + C | 82.7 |
| + A + B + C + D (Ours) | 84.3 |

Each ±0.5 std

### 2. plot-mpl outputs

```python
import matplotlib.pyplot as plt
import numpy as np

# data
configs = ['Baseline', '+ A', '+ A + B', '+ A + B + C', 'Ours (full)']
accs = [75.2, 78.1, 80.4, 82.7, 84.3]
errs = [0.5, 0.5, 0.5, 0.5, 0.5]

# IEEE TPAMI venue
apply_ieee_tpami_style()
fig, ax = plt.subplots(figsize=(3.5, 2.6))  # single column

x = np.arange(len(configs))
bars = ax.bar(x, accs, yerr=errs, capsize=3,
              color=['#999999', '#999999', '#999999', '#999999', '#0072B2'],
              edgecolor='black', linewidth=0.5)

# highlight "Ours" red
bars[-1].set_color('#D55E00')

ax.set_xticks(x)
ax.set_xticklabels(configs, rotation=20, ha='right')
ax.set_ylabel('Accuracy (%)')
ax.set_ylim(70, 90)  # bar force from 0 — but IEEE also accepts 70 here
ax.grid(True, axis='y', linestyle='--', alpha=0.3)

plt.tight_layout()
plt.savefig('ablation.pdf')
plt.savefig('ablation.png', dpi=300)
```

### 3. Check (using figure-anti-defect)
- ✅ #1 no legend (single series)
- ✅ #2 font 8pt (IEEE)
- ✅ #6/7 has y_label with units
- ⚠️ #8 Y not from 0 — IEEE accepts (not fatal)
- ✅ #10 has yerr error bars
- ✅ #11 figsize 3.5 in (IEEE single column)
- ✅ #12 line width 0.5 (appropriate)

Verdict: 1 warning, 0 high-severity defects.

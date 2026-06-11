# Example 1: Line Plot

## Scenario

**User**: "I have a set of training curves (3 methods, 50 epochs), want to submit to NeurIPS"

**Sub-skill used**: `plot-mpl` (because there is data)

## Step-by-step

### 1. User provides data
```
3 methods: ResNet, ViT, Ours
X axis: epoch (0-49)
Y axis: top-1 accuracy on ImageNet val
3 runs per method (mean ± std)
```

### 2. plot-mpl reads `references/figure-taxonomy.md`
- Type: **line** (time series)
- Template: `templates/line.py`
- Venue: **NeurIPS** → apply `apply_neurips_style()`

### 3. plot-mpl outputs script

```python
# line_training_curves.py
import matplotlib.pyplot as plt
import numpy as np

# data (user-provided)
x = np.arange(50)
acc_resnet = 0.6 + 0.3 * (1 - np.exp(-x / 15)) + np.random.normal(0, 0.005, 50)
acc_vit = 0.5 + 0.4 * (1 - np.exp(-x / 20)) + np.random.normal(0, 0.005, 50)
acc_ours = 0.5 + 0.45 * (1 - np.exp(-x / 18)) + np.random.normal(0, 0.005, 50)
err = 0.01

# venue
apply_neurips_style()
fig, ax = plt.subplots(figsize=(3.33, 2.5))

# plot
ax.plot(x, acc_resnet, color='#999999', label='ResNet', linewidth=1.0)  # baseline gray
ax.plot(x, acc_vit, color='#0072B2', label='ViT', linewidth=1.5)
ax.plot(x, acc_ours, color='#D55E00', label='Ours', linewidth=1.5)  # emphasis red
ax.fill_between(x, acc_ours - err, acc_ours + err, color='#D55E00', alpha=0.15)

ax.set_xlabel('Epoch')
ax.set_ylabel('Top-1 Accuracy')
ax.legend(loc='lower right', fontsize=8)
ax.grid(True, linestyle='--', alpha=0.3)

plt.tight_layout()
plt.savefig('training_curves.pdf')
plt.savefig('training_curves.png', dpi=300)
```

### 4. Run
```bash
python line_training_curves.py
# → training_curves.pdf (vector, 3.33 x 2.5 in)
# → training_curves.png (300 dpi)
```

### 5. User sees
- 3.33 in wide (NeurIPS single column)
- 10pt font
- gray + blue + red (Okabe-Ito colorblind-safe)
- ±std shaded
- legend in corner
- ✅ Style K compliant

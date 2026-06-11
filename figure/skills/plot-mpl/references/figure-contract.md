# Figure Contract

Use this before any new matplotlib figure, especially Nature/NMI, IEEE, multi-panel, ablation, benchmark, or reviewer-facing figures.

## Purpose

The figure contract prevents the agent from plotting the wrong data well. It turns the user's request into a short scientific and data agreement before code is written.

## Required contract

Draft this contract in plain language:

| Field | What to capture |
|---|---|
| Core claim | The one sentence the figure should make obvious. |
| Data source | File path, pasted table, arrays, simulated demo data, or summary statistics. |
| Data unit | Rows, columns, groups, runs, seeds, time points, folds, subjects, samples, or images. |
| Transform | Mean, std, CI, normalization, smoothing, aggregation, filtering, log scale, or no transform. |
| Panel map | For each panel: question answered, chart type, x/y variables, comparison groups. |
| Venue | Nature/NMI, IEEE, NeurIPS/CVPR, journal default, or no specific venue. |
| Visual priority | What the reader should see first: method ranking, trend, distribution, correlation, failure mode, or mechanism. |
| Reviewer risk | The most likely objection: missing units, unclear baseline, cherry-picked metric, too many colors, overclaim, unreadable ticks. |

## Confirmation gate

After drafting the contract, confirm with the user before plotting whenever any of these are true:

- Data was pasted informally, read from a file whose schema has not been inspected, or inferred from prose.
- The request involves Nature/NMI/Science-style, IEEE, multi-panel, or camera-ready output.
- There are multiple plausible chart types or panel layouts.
- Metrics, units, baselines, seeds, error bars, or statistical transforms are unclear.
- The agent would need to choose which columns, rows, panels, methods, or samples to include.

Ask a concise confirmation question with the contract included. Do not ask for aesthetic approval only; ask the user to confirm the data meaning and figure intention.

Template:

```markdown
Before I plot, please confirm this Figure Contract:

- Core claim:
- Data source and units:
- Transform/statistics:
- Panel map:
- Venue/style:
- Reviewer risk I will guard against:

Is this correct, especially the data columns/groups and the transform?
```

## When not to stop

If the user gives an explicit, complete plotting command and the schema is already inspected or self-evident, proceed after writing a one-line contract in the response. Example: "Plot `epoch` vs `accuracy` from `runs.csv`, mean +- std over `seed`, Nature single-column."

## Hard rule

If the contract has unresolved data meaning, missing axis variables, unknown group mapping, or uncertain transform, do not write plotting code. Ask the confirmation question first.

## After confirmation

Use the confirmed contract to choose:

1. `figure-taxonomy.md` for chart type.
2. `palette-okabe-ito.md` for color.
3. `venue-widths.md` and optional `nature-nmi-visual-preset.md` for style.
4. The closest template under `templates/`.
5. `figure-anti-defect` after rendering if the output is user-facing.

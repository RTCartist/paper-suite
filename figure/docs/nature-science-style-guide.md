# Nature-Science Style Guide

> A working reference for the `venue='nature_science'` preset in
> `figure_venue.apply_venue()`. Distilled from observing 6 months of
> *Nature Methods*, *Science*, and *Cell* final-paper figures.

## TL;DR

The single biggest difference between "a CS conference figure" and
"a Nature/Science final figure" is **typography hierarchy + ink color**.

CS top (NeurIPS / CVPR):
  - Arial, weight Regular
  - Pure black text
  - Bright accent colors (vermillion, sky-blue) for "ours"
  - Single color family, all saturated

Nature / Science:
  - Helvetica, weight Regular for body, SemiBold for headings
  - **Cool charcoal** text (`#1A1A1A`, never pure black)
  - **One** warm accent (deep terracotta `#B33A29`) for "ours"
  - Cool blue-grey baselines + cool charcoal ink
  - Tight letter-spacing on small labels (tracking -10 to -20)
  - Thicker axis lines (2.5 pt) for stronger figure frame

## The palette

```
Nature-Science 6-color cycler (in order):
  1. baseline_1  #3F4A6B   primary baseline (ink-blue, the "old way")
  2. baseline_2  #6E7793   mid baseline
  3. baseline_3  #A7ADBF   soft baseline (light ink-blue)
  4. hero_dark   #B33A29   deep terracotta — RESERVED for "ours" / novel
  5. hero_mid    #D77257   lighter terracotta
  6. hero_soft   #F2C3B4   soft terracotta fill

Charcoal ladder (replaces neutral_light/mid/dark for body text):
  ink_1   #1A1A1A   body text
  ink_2   #333333   secondary text
  ink_3   #595959   tertiary text / annotations
  ink_4   #8C8C8C   axis ticks
  ink_5   #BFBFBF   faint dividers
  ink_6   #E8E8E8   background blocks (neutral)
```

The cool baseline family (`#3F4A6B` → `#A7ADBF`) and the warm hero family
(`#B33A29` → `#F2C3B4`) are kept strictly separate. A model never
switches from blue-grey to terracotta across panels. A figure's "ours"
series keeps the same terracotta family across all its panels.

## Typography ladder

```
                        weight   size  (single column 89mm)
  ─────────────────────────────────────────────────
  Display number        light    16-22 pt  (KPI callouts, big stats)
  Heading (a/b/c labels) semibold 14-16 pt  (panel labels)
  Title                 semibold 12 pt
  Axis label            regular  10.5 pt
  Tick label            regular   8.5 pt
  In-cell / small caps  semibold  6-7 pt   (OURS / BASELINE tags)
  Caption               regular   7 pt
```

## Hard rules (enforced in matplotlib rcParams)

  1. `font.sans-serif` stack: Helvetica → Helvetica Neue → Arial → DejaVu Sans
     → Liberation Sans. NEVER just Arial (it's a Windows metric, Nature
     typesetters use Helvetica).
  2. `svg.fonttype='none'` (text stays editable in Illustrator/Inkscape).
  3. `pdf.fonttype=42` (Type 42 TrueType for vector PDF, not paths).
  4. Right + top spines off. Left + bottom spines ON, linewidth=2.5, color=ink_1.
  5. Legend frame off. `frameon=False` in rcParams.
  6. Tick direction='out' (Nature default; CS conferences usually use 'in').
  7. Tick color = ink_4 `#8C8C8C` (faint grey, not black).
  8. Body / axis-label color = ink_1 `#1A1A1A` (charcoal, not pure black).
  9. Figure edge color = ink_1 (matches axis edge).
 10. `lines.solid_capstyle='butt'` (sharper line endings than round).
 11. Panel labels a/b/c are SemiBold 14-16 pt at top-left via
     `ax.text(-0.05, 1.06, 'a', transform=ax.transAxes)`.
 12. Bottom-margin panel labels / hero family text are usually **lower case**;
     tick labels are **upper case** if showing units (e.g. `ms`, `MB`).

## How to use the preset

```python
from figure_venue import apply_venue, save_figure, PALETTE_NATURE_SCIENCE

apply_venue(venue="nature_science", backend="python")
# ... draw your figure ...
fig.savefig("fig.svg", bbox_inches="tight")  # save_figure() handles this
```

Or via the CLI:

```bash
python plot_mpl.py demo line --venue nature_science --out fig.svg
python multi_panel.py --venue nature_science --layout 2x2 --out fig.svg
python venue_switch.py nature_science fig.svg
```

## The 3-axis typography rule

For every figure: ask "what's the typographic ratio between body and title?"

| Single column 3.5 in  | title | body  | ratio |
| --------------------- | ----- | ----- | ----- |
| CS top (NeurIPS)      | 10 pt | 10 pt | 1.0   |
| NMI pastel            | 14 pt | 10 pt | 1.4   |
| **Nature-Science**    | 12 pt |  9 pt | 1.33  |

Nature is *compressed* — the body is 9 pt, smaller than CS conferences. But
the title is still 12 pt and the panel label is 16 pt. The 16 / 9 = 1.78x
ratio between panel label and body is what gives Nature figures their
"typeset" feel: hierarchy is huge, body is small, white space dominates.

CS conference figures compress this: 22 pt panel label / 10 pt body = 2.2x,
but everything is chunky and loud. NMI pastels are in between.

## Common Nature-Science mistakes to avoid

- ❌ Using pure `#000000` text. It feels harsh next to `#1A1A1A`. Soften it.
- ❌ Using saturated `#FF0000` or `#007FFF` for emphasis. Use the
  hero_dark terracotta or the baseline ink-blue instead.
- ❌ Big "OURS" labels in red. Nature uses small caps in charcoal with
  letter-spacing +1.5 (see `set_text_typography("small_caps")`).
- ❌ Two "highlight" colors on one figure. One accent, used sparingly.
- ❌ Title on every panel. In Nature, only the cover panel gets a title
  (or none at all — the figure caption does the work).
- ❌ Tick labels in pure black. They should be ink_4 `#8C8C8C` so the
  data, not the labels, is the visual focus.

## How to think about a Nature figure

Open *Nature Methods* (any issue 2024+) and pick a figure. Ask:

  1. **What's the typographic ladder?** Title bigger than body? Panel
     labels *much* bigger than title? Yes → 16/12/9.
  2. **Is the ink warm or cool?** The text is usually charcoal
     `#1A1A1A`, NOT pure black. The "ours" series is one warm
     terracotta, not two contrasting colors.
  3. **Is there breathing room?** Tighter panel-label/body ratio
     means more white space between elements. Most Nature figures
     have fewer panels than CS figures but each panel is larger.
  4. **Is the figure self-explanatory?** A reader should be able to
     understand the result without reading the caption. The caption
     is *context*, not *explanation*.

## The reproduction checklist

- [ ] Helvetica (or Arial as substitute) — NOT Times, NOT Courier
- [ ] `font.sans-serif=['Helvetica', 'Helvetica Neue', 'Arial', 'DejaVu Sans', 'Liberation Sans']`
- [ ] `svg.fonttype='none'`
- [ ] `pdf.fonttype=42`
- [ ] Right + top spines off
- [ ] `legend.frameon=False`
- [ ] `axes.linewidth=2.5`
- [ ] `axes.edgecolor='#1A1A1A'`
- [ ] `xtick.color='#8C8C8C'`, `ytick.color='#8C8C8C'`
- [ ] `xtick.direction='out'`, `ytick.direction='out'`
- [ ] Panel labels a/b/c are SemiBold 14-16 pt, top-left, lowercase
- [ ] One warm accent (hero_dark `#B33A29`) for "ours" / novel
- [ ] Three cool baselines (`#3F4A6B` → `#A7ADBF`) for everything else
- [ ] In-bar / in-cell text luminance-checked (`luminance_text_color()`)
- [ ] Body 9 pt, title 12 pt, panel label 16 pt (compressed 1.33x ratio)
- [ ] `lines.solid_capstyle='butt'`
- [ ] `tight_layout(pad=2)` before save
- [ ] `plt.close(fig)` after save

If you tick every box, the figure will pass the Nature desk editor's
first visual scan.

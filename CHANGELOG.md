# Changelog

All notable changes to paper-suite are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] — 2026-06-11

### Added

- **Contract-first figure generation**: `figure-contract.md` now makes agents confirm
  data semantics, encodings, panels, venue target, and output constraints before plotting.
- **Nature / high-impact visual depth**: expanded Nature-oriented figure guidance and
  real render tests for publication-style multi-panel figures.
- **Writing lint**: `writing/skills/lint_writing.py` checks AI-tell phrasing,
  unsupported claims, weak transitions, and venue-fit risks before polishing.
- **Venue adaptation from examples/PDFs**: `venue-adapt/tools/adapt_corpus.py`
  extracts corpus-grounded writing style plus visual palette, layout, and figure cues.
- **PPTX compatibility checks**: academic deck templates now include PowerPoint-oriented
  render checks for image geometry and bullet layout.

### Fixed

- Fixed PowerPoint-incompatible `data_hero` image sizing.
- Fixed `before_after` bullet overlap in generated academic decks.
- Fixed Windows UTF-8 output issues in writing and venue-adapt scripts.

## [0.2.2] — 2026-06-10

### Added

- **Cross-platform packaging** (Claude Code + Codex)
  - `metadata.version` + `metadata.codex_adapter` + `metadata.cross_platform` in every SKILL.md frontmatter
  - `allowed-tools:` field declares WebSearch / Bash / Read / Write / Edit / Glob / Grep
    so Codex agents know they can call external tools (citation verification, etc.)
- Repo-root `VERSION` and `CHANGELOG.md` files
- `docs/CROSS_PLATFORM.md` documenting Claude Code vs Codex behavior differences
- **figure v0.2.2** — `nature_science` venue preset (Helvetica stack, charcoal ink,
  single warm terracotta hero accent, semi-bold 600 panel labels) end-to-end
  applied to multi_panel.py renderers
- **ppt v0.2.x** — 11 academic layouts, lint_deck.py, academic-checklist.md
- **writing v0.2.x** — see writing/CHANGELOG for sub-skill-level changes

### Changed

- `install.py` now produces a clear "Claude Code vs Codex" detection message
  and lists which skills landed where
- figure `multi_panel.py` — OURS annotation, n= / p= stat, in-bar value labels
  now use axes-fraction coordinates so they never escape the panel

## [0.2.0] — 2026-05-XX (figure only)

### Added

- `nature_nmi` multi-panel venue (lilac + rose pastel, 6 colors)
- `multi_panel.py` (4-panel GridSpec with 2x2 / top-wide / side-wide layouts)
- `image_grid.py` (attention / segmentation sample plate)
- `figure_venue.py` unified entry: `apply_venue(venue, backend='python')`
- `plot_mpl.py` CLI for line / bar / scatter / heatmap / violin
- `venue_switch.py` CLI for reconfigure_figure()
- `lint_figure.py` — actual 13 of 15 catalog checks
- `fix_figure.py` — auto-patch 7 P0 defects (font, color, rotation, units, labels, bbox, close)

### Changed

- All 5 base templates (line / bar / scatter / heatmap / violin) now use
  Arial/DejaVu/Liberation font stack + `svg.fonttype='none'` + Nature-Science
  hard rules (right + top spines off, legend frame off, etc.)

## [0.1.0] — 2026-04-XX

### Added

- 5 sub-skill routers (writing, figure, ppt) under `paper-suite/`
- `writing/` — style-k, prose-polish, abstract-craft, venue-fit, rebuttal-helper
- `figure/` — plot-mpl, diagram-tikz, diagram-drawio, venue-switch, figure-anti-defect
- `ppt/` — deck-outline, deck-page, speaker-notes, deck-deck
- `install.py` for Claude Code + Codex
- 96-paper corpus foundation (`writing-style-corpus/`)

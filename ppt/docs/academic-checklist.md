# Academic PPT Checklist

> Self-audit before delivering any paper-suite generated `.pptx`. Run
> `python tools/lint_deck.py path/to/deck.pptx` for automated P0 checks.
> This file is the human companion — covers visual, structural and
> delivery-side rules that no linter can see.

Levels:

- **P0 — Block ship.** Hard violation of academic-conventions.md or the
  paper-suite hard rules. Fix before showing the deck to anyone.
- **P1 — Should fix.** Audience will notice but won't fail you. Address
  before the actual talk.
- **P2 — Nice to fix.** Polish; not required for an academic talk.
- **P3 — Aspirational.** Improvements worth doing over multiple decks.

---

## P0 — Block ship

### Content

1. **Every text frame is a real `add_textbox`.** No slide is a screenshot
   or image. Run `python -c "from pptx import Presentation; p=Presentation('deck.pptx'); ..."`
   to verify or open the file in PowerPoint and click any text — it should
   become editable.
2. **No placeholder text leaked.** Grep the deck for `[Paper Title]`,
   `[Authors]`, `[Affiliation]`, `[Date]`, `[Figure placeholder]`, `[必填]`.
   Lint rule B004 catches this.
3. **No non-uniform scaling on figures.** All pictures must be uniformly
   scaled. `add_picture_fit` enforces this with an `assert` on the
   aspect ratio. Lint rule B007.
4. **No bullet longer than 15 words.** Lint rule B006.
5. **No slide has more than 5 bullets.** Lint rule B005.

### Typography

6. **Body text ≥ 18 pt.** Lint rule B001.
7. **Bullet text ≥ 20 pt.** Lint rule B002.
8. **Title text ≥ 24 pt.** Lint rule B003.
9. **Footer / date / contact ≥ 12 pt** (italic meta allowed down to 12pt).
   Lint rule B001b.
10. **CJK text uses Microsoft YaHei** (or equivalent CJK font). The
    `has_cjk()` detector in `html_to_pptx.py` switches fonts
    automatically. Verify by opening a Chinese-text slide and checking
    the font dropdown in PowerPoint.

### Structure

11. **First slide is a cover.** Title + authors + affiliation + venue + date.
    Lint rule P201.
12. **Last slide is a closing.** "Thanks! Questions?" or "Q&A" or
    "I'm hiring". Lint rule P202.
13. **Every content slide has at least one figure or table** OR is a
    `section_header` / `quote` / `data_hero` (text-only by design).

### Output

14. **Aspect ratio is 16:9 (13.33 × 7.50 in).** No 4:3. The skill
    hard-codes 16:9; if you need 4:3 you must change it explicitly and
    re-lint.
15. **File opens cleanly in PowerPoint, Keynote, WPS, and Google Slides.**
    Test at least PowerPoint — it's the strictest reader.

---

## P1 — Should fix

### Content

1. **Title is a takeaway, not a section header.** "Why depth matters:
   ImageNet degradation problem" is good. "Section 3.2: Methodology" is
   not. Source: Kaiming 2015 / Nature / Science oral conventions.
2. **Numbers are specific.** "3.57% top-5 error" not "significant
   improvement". Source: 96-paper corpus.
3. **Every results slide names the benchmark and comparison method.**
   "ResNet-152 vs VGG-19 on ImageNet" not "our method beats baselines".
4. **The "limitations" slide exists and is honest.** Nature-style
   academic talks never hide weaknesses. Required for conference-talk
   and thesis-defense scenarios.

### Pacing

5. **No more than 2 consecutive slides with the same layout kind.**
   Lint rule P101. Use `data_hero` / `quote` / `figure_only` /
   `section_header` as breathing-room slides.
6. **A deck of 8+ slides uses at least 3 distinct layout kinds.**
   Lint rule P102.
7. **A deck of 8+ slides includes at least one emphasis slide**
   (`data_hero` / `quote` / `figure_only` / `section_header`).
   Lint rule P103.
8. **First slide is not a `section_header`.** Lint rule P104.
9. **Two `section_header` slides are not adjacent.** Lint rule P105.

### Typography

10. **No emoji anywhere.** Academic = no emoji. Use Lucide-style text
    glyphs only when you need an icon.
11. **Mixed font families do not appear on the same slide.** All runs
    on a slide should share one of: Helvetica / Microsoft YaHei /
    your institution's brand font. Italic / bold are not font
    changes.
12. **The accent color appears at most 2-3 times per slide.** Beyond
    that it's visual noise, not emphasis. Source: Nature figure
    guidelines.

### Figures

13. **Every figure has a caption or self-explains.** "Figure 1 from
    ResNet paper" is fine; "Screenshot 2024-12-12 154233.png" is not.
14. **Figure text inside the image is ≥ 14 pt** (rendered for screen
    at the source resolution). Lint can't see this — measure it.
15. **Figures are not duplicated across slides.** Use `figure_only`
    once, then refer back to it in the speaker notes.

### Delivery

16. **Speaker notes exist for every non-trivial slide** (60–200 words
    per slide). Use the `speaker-notes` sub-skill.
17. **The deck fits the time budget** (8 slides / 10 min lab-meeting,
    12 / 20 min conference-talk, 25 / 60 min thesis-defense, 10 /
    15 min funding-pitch). 1.5 min per slide is the empirical
    average.
18. **Backup PDF is generated** for venues that hand out printed
    proceedings.

---

## P2 — Nice to fix

### Content

1. **1 figure per 1.5 slides** on average. Kaiming 2015 / AlphaFold
   conference talks average 1 figure per 1.5 slides. Below this is
   text-heavy; above is figure-heavy.
2. **Citations appear on the slide where the result is shown.** Not
   in a final "References" slide.
3. **The "one thing to remember" slide is explicit.** Either a
   `quote` layout or a single-sentence summary at the end.

### Visual

4. **Accent bar (the small colored rectangle on every slide) is
   present and consistent** (always `OKABE_BLUE` at MARGIN).
5. **Slide numbers appear in the bottom-right** (academic-conventions
   don't require this but most venues expect it).
6. **Animations: zero.** No fade-in, no bullet-by-bullet. Static
   slides only. (Live conference talks sometimes want fade for build
   slides — use the venue's own animation tool, not our generator.)
7. **Hyperlinks are live.** If you cite a paper / repo, embed the
   URL as a clickable link on the closing or references slide.

### Hygiene

8. **The .pptx file is under 50 MB** for upload to conference
   systems (some cap at 25 MB).
9. **File name follows the convention**: `scenario_topic_yyyymmdd.pptx`,
   e.g. `conference-talk_mae_20261210.pptx`.
10. **Versioned in git.** Even a one-shot deck benefits from a
    commit history.

---

## P3 — Aspirational

1. **The opening slide tells a story in one sentence.** Not "Today's
   talk is about..." but "Imagine you can predict protein structure
   from sequence alone — that's what AlphaFold does."
2. **The 30-second pitch is rehearsed and timed.** "If you remember
   one thing: [sentence]." This is what you say when the session
   chair interrupts you at 14:55.
3. **The deck has been dry-run at least once**, with a friend
   clicking through while you talk.
4. **The figures are also exported as PNGs** in `figures/` so you
   can drop them into LaTeX / Word / Notion later.
5. **A second speaker note pass removes all "umm" / "let me explain"
   hedging** that creeps in on first pass.
6. **A version that fits the absolute minimum time** (1 slide = 1
   minute) is also prepared, in case Q&A is generous and you get
   cut short.

---

## Linter usage

```bash
# Run on a generated deck — exit code 1 if any P0 finding.
python tools/lint_deck.py path/to/deck.pptx

# Machine-readable output (for CI / GitHub Actions):
python tools/lint_deck.py path/to/deck.pptx --json

# Treat P1 findings as errors (use in CI on main branch):
python tools/lint_deck.py path/to/deck.pptx --strict
```

Current rules implemented (v0.2):

| Code | Level | Rule |
|---|---|---|
| B001 | P0 | body text < 18pt |
| B001a | P2 | italic meta line 12-17pt (informational) |
| B001b | P1 | footer text < 12pt |
| B002 | P0 | bullet text < 20pt |
| B003 | P0 | title text < 24pt |
| B004 | P0 | placeholder text leaked |
| B005 | P0 | more than 5 bullets on one slide |
| B006 | P0 | bullet longer than 15 words |
| B007 | P0 | non-uniform picture scaling |
| P101 | P1 | 3+ consecutive same-layout slides |
| P102 | P1 | 8+ slide deck with < 3 distinct layouts |
| P103 | P1 | 8+ slide deck with no emphasis slide |
| P104 | P1 | first slide is a section_header |
| P105 | P1 | section_header right after section_header |
| P201 | P2 | first slide is not a cover |
| P202 | P2 | last slide is not a closing |

## Source

These rules are derived from:

- 96-paper corpus (Kaiming He, AlphaFold, NeurIPS oral standards,
  IEEE, NSFC funding talks)
- Nature / Science public author presentation guidelines
- NSF / NIH / DARPA funding talk examples
- The paper-suite hard rules documented in
  `skills/deck-page/SKILL.md`
- The lint_deck.py implementation in `tools/lint_deck.py`
- The design-decisions rationale in `docs/design-decisions.md`

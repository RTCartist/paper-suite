# Academic Visual Style

Use for academic decks, especially Nature journal clubs, conference talks, thesis defenses, and funding pitches. The goal is not a marketing deck; it is a clear, inspectable research artifact.

## Visual Direction

Academic slides should feel:
- precise
- quiet
- evidence-first
- easy to scan from the back of a room
- editable after generation

Avoid:
- decorative hero sections
- marketing slogans
- excessive cards
- gradient blobs
- stock-photo atmosphere
- tiny chart screenshots
- stretched figures

## Nature Journal Club Style

Use this when the audience is a lab, reading group, or journal club:
- restrained off-white or white background
- one accent color only
- title states the slide claim, not the section name
- one figure or one comparison per slide
- figure caption reduced to the one fact the audience needs
- small citation line at the bottom when discussing prior work

Good slide title:
- "AlphaFold resolves fold-level structure for most CASP14 targets"

Weak slide title:
- "Results"

## Conference Talk Style

Use this when the audience is broader:
- larger type
- fewer panels per slide
- one claim per slide
- no more than 3 bullets unless there is no figure
- repeat color semantics across the deck

## Thesis Defense Style

Use this when the audience includes committee members:
- denser than conference talks, but still one argument per slide
- explicit section dividers
- methods diagrams before results
- backup slides for ablations, statistics, and failure cases

## Visual QA

Run this visual QA before returning a slide or deck:
- no figure is non-uniformly stretched
- body text is at least 18 pt equivalent in 16:9
- chart labels are readable
- no text overlaps or spills outside its box
- every results slide has a figure, table, or equation
- no slide has more than one main visual unless it is a deliberate comparison
- color is consistent and not over-saturated
- title is a claim when the slide contains evidence
- PowerPoint text remains editable when generating `.pptx`

## Template Mapping

| Need | Template |
|---|---|
| Title / authors / venue | cover |
| New section | section-header |
| One main result | one-idea or figure-only |
| Baseline vs ours | before-after or two-column |
| Method overview | pipeline |
| Main quantitative result | data-hero plus figure |
| Closing | closing |

## Output Note

When using this guide, include:

```
### Visual QA
- Figure scaling: preserved / not applicable
- Text fit: checked
- Main visual per slide: checked
- Academic style: journal-club / conference / defense / funding
```

# End-to-end example 3: Thesis Defense (AlphaFold 1)

> A complete 25-slide PhD defense deck, source paper is DeepMind AlphaFold 1 (Nature 2021).

## Scenario

**User**: DeepMind team member PhD defense, topic AlphaFold 1
**Target**: 25-slide deck, 50 min
**paper**: AlphaFold 1 (Senior et al. 2021, Nature 596: 583-589)

## 5-section 25-slide structure

| Part | Slides | Content |
|---|---|---|
| Cover | 1 | title, your name, supervisor, committee |
| Outline | 1 | (1 slide) |
| **Part 1: Background** | 3-6 | protein structure matters, prior methods, gap |
| **Part 2: Method** | 7-12 | overall framework, Evoformer, structure module, recycling |
| **Part 3: Results** | 13-18 | CASP14, TM-score, accuracy |
| **Part 4: Discussion** | 19-22 | limitations (data, compute), future work |
| **Part 5: Contributions** | 23-25 | my publications, thanks, Q&A |

## Outline example (deck_outline output)

```json
{
  "scenario": "thesis_defense",
  "duration_min": 50,
  "page_count": 25,
  "slides": [
    {"n": 1, "title": "Cover", "layout": "cover"},
    {"n": 2, "title": "Outline", "layout": "one-idea"},
    {"n": 3, "title": "Part 1: Background", "layout": "section-header"},
    {"n": 4, "title": "Why protein structure matters", "layout": "one-idea"},
    {"n": 5, "title": "Prior methods: homology + simulation", "layout": "one-idea"},
    {"n": 6, "title": "What was unsolved: de novo accuracy", "layout": "one-idea"},
    {"n": 7, "title": "Part 2: Method", "layout": "section-header"},
    {"n": 8, "title": "Our overall framework", "layout": "one-idea"},
    {"n": 9, "title": "Evoformer block", "layout": "one-idea"},
    {"n": 10, "title": "Structure module", "layout": "one-idea"},
    {"n": 11, "title": "Recycling inference", "layout": "one-idea"},
    {"n": 12, "title": "Training details", "layout": "one-idea"},
    {"n": 13, "title": "Part 3: Results", "layout": "section-header"},
    {"n": 14, "title": "CASP14 results (Figure 4)", "layout": "one-idea"},
    {"n": 15, "title": "Median backbone accuracy 0.96 A", "layout": "one-idea"},
    {"n": 16, "title": "Per-residue accuracy", "layout": "one-idea"},
    {"n": 17, "title": "Comparison to prior methods", "layout": "one-idea"},
    {"n": 18, "title": "Ablation: each module contribution", "layout": "one-idea"},
    {"n": 19, "title": "Part 4: Discussion", "layout": "section-header"},
    {"n": 20, "title": "Limitation 1: training data bias", "layout": "one-idea"},
    {"n": 21, "title": "Limitation 2: compute cost", "layout": "one-idea"},
    {"n": 22, "title": "Future directions: AlphaFold 2 / 3", "layout": "one-idea"},
    {"n": 23, "title": "Part 5: Contributions", "layout": "section-header"},
    {"n": 24, "title": "My publications (PhD period)", "layout": "one-idea"},
    {"n": 25, "title": "Thanks! Questions?", "layout": "closing"}
  ]
}
```

## 5 "one-idea" template usage examples

| Slide | Title | Bullets |
|---|---|---|
| 9 (Evoformer) | "Evoformer: 2D + 3D attention in one block" | 48 blocks, axial attention, triangle inequality, end-to-end |
| 14 (CASP14) | "We won CASP14" | 92/87 median backbone, 0.96/0.85 A, vs 4.4 A prior |
| 20 (Limitation 1) | "Honest limitation: training data is PDB" | PDB has bias toward solved structures, membrane proteins underrepresented |
| 24 (Publications) | "PhD publications (3 years)" | Senior et al. Nature 2021, Jumper et al. Nature 2021, Senior et al. Nat Methods 2019 |

## speaker-notes (25 paragraphs, 150-200 words/paragraph)

Each slide is 2 min pace, committee members want to hear "why / how / what are the limitations".

Example (Slide 14 CASP14):

```
"Slide 14, CASP14 results. CASP - Critical Assessment of protein Structure Prediction - is the gold standard benchmark. It's held every 2 years. CASP14 was in late 2020.

We entered AlphaFold as a single submission. The result: on the most challenging targets, our median backbone accuracy was 0.85 A - meaning our predicted atom positions are off by less than one angstrom. That's better than any previous method, by a factor of 2 to 3.

The detailed numbers: 92% of the Ca positions were within 1 A of the experimental structure. The best prior method achieved 60% at the same threshold.

This result surprised the field. The CASP organizers described AlphaFold as 'essentially solving' the protein structure prediction problem. Pause. [let it sink in]

The result is shown in Figure 4, which is a complex multi-panel figure. Let me walk you through it."
```

## Output

```
alphafold_defense/
├── outline.json
├── outline.md
├── notes.md                          # 25 paragraphs of script
└── slides/
    ├── 01-cover.html
    ├── 02-outline.html
    ├── 03-section-header.html        # Part 1
    ├── 04-why-protein-structure.html
    ├── 05-prior-methods.html
    ├── 06-what-unsolved.html
    ├── 07-section-header.html        # Part 2
    ├── 08-our-framework.html
    ├── 09-evoformer.html
    ├── 10-structure-module.html
    ├── 11-recycling.html
    ├── 12-training-details.html
    ├── 13-section-header.html        # Part 3
    ├── 14-casp14.html
    ├── 15-accuracy.html
    ├── 16-per-residue.html
    ├── 17-comparison.html
    ├── 18-ablation.html
    ├── 19-section-header.html        # Part 4
    ├── 20-limitation1.html
    ├── 21-limitation2.html
    ├── 22-future.html
    ├── 23-section-header.html        # Part 5
    ├── 24-publications.html
    └── 25-thanks.html
```

## Estimated time

- deck-deck auto-generation: 5-8 min
- User fine-tuning (especially Figure 4's complex diagram): 3-4 hours
- Defense 50 min + Q&A 10 min

# End-to-end example 4: Funding Pitch (NSFC Youth Fund)

> A complete 10-slide funding pitch deck, topic "Diffusion-based medical image denoising".

## Scenario

**User**: a biomedical engineering PhD student applying for NSFC Youth Fund
**Target**: 10-slide deck, 12 min
**Project**: diffusion-based medical image denoising (innovation: fast sampling + clinical data)

## 5-section header dividers structure

| # | Type | Title |
|---|---|---|
| 1 | cover | (project name / applicant / institution / funding agency) |
| 2 | one-idea | "The problem: medical image denoising is slow" |
| 3 | one-idea | "Why it matters: clinical impact" |
| 4 | one-idea | "Our vision: real-time denoising (< 1 sec)" |
| 5 | one-idea | "Our team: 3 PIs + 2 postdocs + 1 PhD" |
| 6 | one-idea | "Method 1: flow-matching fast sampling" |
| 7 | one-idea | "Method 2: clinical-aware timestep" |
| 8 | one-idea | "Expected impact & deliverables" (3-5 specific) |
| 9 | one-idea | "Budget & 3-year timeline" |
| 10 | closing | "Thanks! Looking forward to your feedback" |

## Time allocation (12 min)

| Slide | Min | Speaker action |
|---|---|---|
| 1 | 0.5 | Self-introduction |
| 2 | 1.5 | Pain point (slow = not clinically usable) |
| 3 | 1.0 | Why it matters (CT scan time / patient safety) |
| 4 | 1.0 | Big picture (1 slide = 1 vision) |
| 5 | 1.0 | Team (reviewers care about "who does it") |
| 6 | 2.0 | Innovation 1: flow-matching |
| 7 | 2.0 | Innovation 2: clinical-aware |
| 8 | 1.5 | Impact: 3 papers + 1 dataset + 1 system |
| 9 | 1.0 | Budget + 3-year timeline |
| 10 | 0.5 | Q&A starts here, 5-8 min |

## Key differences (vs conference talk)

| Dimension | conference talk | funding pitch |
|---|---|---|
| Audience | research peers | review panel (not peers) |
| Focus | method details | innovation + team + impact |
| Numbers | specific (3.57%) | expected (3 papers, 1 system) |
| Pain point | academic gap | social / economic / clinical |
| Style | rigorous conservative | moderately optimistic |
| "Thank you" | required | **required** (panel scores on closing) |

## Don't do

- ❌ add "References" slide (panel won't check citations)
- ❌ add "Related work" slide (panel reviewers all know your field)
- ❌ split Method into 5+ slides (panel wants "what you did", not "how you did it")
- ❌ self-praise: "our method achieves state-of-the-art" (panel doesn't like this)
- ❌ no deliverables (panel most cares about "show me the delivery list")

## Real example

Reference NSFC Youth Fund open defense examples (YouTube / bilibili):
- 10 slides, 1 team, 1 impact
- Method 2 slides (core innovation)
- Budget + timeline 1 slide (3 years, 800k RMB)
- "Looking forward to your feedback" closing

## Output

```
funding_pitch/
├── outline.json
├── outline.md
├── notes.md
└── slides/
    ├── 01-cover.html
    ├── 02-problem.html
    ├── 03-why-it-matters.html
    ├── 04-our-vision.html
    ├── 05-our-team.html
    ├── 06-method1.html
    ├── 07-method2.html
    ├── 08-impact.html
    ├── 09-budget.html
    └── 10-thanks.html
```

## Estimated time

- deck-deck auto-generation: 2-3 min
- User fine-tuning (especially team slide needs real PI photos): 1-2 hours
- Defense 12 min + Q&A 5-8 min

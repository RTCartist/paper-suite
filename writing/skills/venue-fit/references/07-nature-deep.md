# Nature Deep Reference

Use this reference when the target is Nature, Nature Portfolio, Nature Methods, Nature Machine Intelligence, Science/Nature-style high-impact journals, or when the user says "Nature deep", "NMI style", "Nature journal-final", "Nature desk screen", or "fit to Nature".

Primary sources checked June 2026:
- Nature formatting guide: https://www.nature.com/nature/for-authors/formatting-guide
- Nature initial submission guide: https://www.nature.com/nature/for-authors/initial-submission
- Nature Portfolio reporting standards: https://www.nature.com/nature-portfolio/editorial-policies/reporting-standards
- Springer Nature code policy: https://www.springernature.com/gp/open-science/code-policy

## Decision Gate

Ask first:
1. Is this a flexible initial submission, a revised manuscript after editorial interest, or a journal-final manuscript?
2. Which item is being edited: title, abstract/first paragraph, introduction, results, methods, figure legend, data/code availability, or cover letter?
3. Is this Nature itself or a Nature Portfolio journal such as Nature Methods or Nature Machine Intelligence?

Reason: Nature says initial submissions are flexible within reason, but its formatting guide gives a stricter order and structure for prepared contributions and revisions.

## Structure

For Nature Articles, organize the manuscript in this order when the user is preparing a serious submission or revision:

1. Title
2. Authors and affiliations
3. Bold first paragraph / abstract-style opening
4. Main text
5. Main references
6. Tables
7. Figure legends
8. Methods, with Data Availability and Code Availability statements
9. Methods references
10. Acknowledgements, funding, author contributions, competing interests, additional information
11. Extended Data legends

For an initial submission, do not overfit formatting if the science is still changing. Focus on editor-facing clarity: broad significance, strong first paragraph, clean figures, numbered lines, and legends placed near figures when preparing a PDF or Word file.

## Nature Article Writing Pattern

Nature style is not "fancier prose"; it is broad significance plus controlled claim density.

Use this paragraph arc:
- Opening: one concrete field-level problem that a broad scientific reader can understand.
- Gap: what current methods, data, or theory cannot explain or do.
- Here-we move: one sentence saying what this paper provides.
- Evidence: specific results with numbers, model/data scale, or measured effect.
- Implication: what changes for the field without promising clinical/social impact the paper has not shown.

Avoid:
- Long literature-review openings.
- "In recent years", "rapidly growing interest", "significant advancement", "novel", "holistic".
- CS-style benchmark-first framing when the venue needs biological, physical, clinical, or general scientific implication.
- Claims of mechanism, causality, generality, or translational value not backed by experiments.

## Abstract / First Paragraph

Nature's initial-submission guide asks for a general introduction and a brief non-technical summary of main results and implications. Use that as the core requirement.

Default:
- Preprint or early draft: one strong paragraph, usually 150-250 words.
- Journal-final or editor-requested format: follow the editor's requested structure. If the user asks for 5 short paragraphs, use context, gap, approach, results, implications.

Hard checks:
- First sentence must not be generic boilerplate.
- Include the strongest 1-3 results, with numbers where possible.
- Explain implication in plain scientific language.
- Do not add citations unless the target journal explicitly allows them in the abstract.

## Display Items

Nature Articles normally have a small number of high-value display items. Treat every figure/table as a claim-bearing object.

Checklist:
- Does every display item support a main-text claim?
- Are panels ordered in the same logic as the Results section?
- Is each figure legend self-contained enough to interpret the figure without rereading the paragraph?
- Are statistical tests, sample sizes, error-bar meanings, and replicate definitions present in the legend or Methods?
- Are Extended Data items used for necessary support rather than dumping weak or decorative material?

Do not create decorative schematic-only figures unless they clarify the central advance.

## Methods, Reporting, and Availability

Nature Portfolio reporting standards emphasize transparency and reproducibility.

Require these when relevant:
- Data Availability statement: specify where the minimum dataset needed to interpret, verify, and extend the work can be accessed.
- Code Availability statement: required when new code is central to interpreting or replicating conclusions. Prefer DOI-minting repositories such as Zenodo or Code Ocean; a plain GitHub link alone is not enough for archival citation.
- Reporting summary: where relevant, manuscripts sent for review may need completed reporting summary documents.
- Methods subsections: use short bold headings. Include statistics, reagents, animal models, materials, protocols, or clinical-trial registration where applicable.
- Peer-review access: data/code needed for review must be available to editors and reviewers when requested.

## Nature Reviewer-Eyes Checklist

Flag as Major:
- The first paragraph does not state a broad scientific problem, concrete advance, and implication.
- The paper claims broad generality from narrow benchmarks or a single dataset.
- The main claim lacks a direct figure/table result.
- Figures are not interpretable without body text.
- Missing Data Availability for original research.
- Missing Code Availability when custom code is central.
- Missing sample size, replicate definition, statistical test, uncertainty, or inclusion/exclusion logic for empirical results.
- Availability restrictions are vague or would block peer review.

Flag as Minor:
- Title is too clever, too narrow, or method-name-only.
- Results read like a CS leaderboard without scientific mechanism or implication.
- Figure legends omit details that are present in Methods but needed for scanning.
- The prose overuses "Here we" or starts every paragraph with the same marker.

## Output Add-on

When using this reference, add a short "Nature-specific checks" section:

```
### Nature-specific checks
- Stage assumed: initial / revision / journal-final
- Display items: [count and role]
- Data Availability: present / missing / not applicable
- Code Availability: present / missing / not applicable
- Reporting summary risks: [statistics, materials, human subjects, clinical trial, none]
- Claims softened: [list]
```

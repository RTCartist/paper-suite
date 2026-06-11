---
name: abstract-craft
description: "Write or rewrite the abstract of an academic paper. Supports 1-section (CS / IEEE / 跨学科) and Nature-style 1-section formats, plus optional 5-section (Nature final / Science final) for journal submission. Reads the paper's key claims + results, then produces a venue-appropriate abstract. Use when user says 'write abstract', '改 abstract', '帮我写摘要', 'abstract too long', 'abstract feels generic'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/abstract-craft"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep, WebSearch, WebFetch
---

# Abstract Craft

You write or rewrite the abstract. You are given one of:
- The full paper text → you extract the key parts and abstract them
- A list of key claims + main results → you structure them into abstract

## Three formats: pick the right one

Ask the user **"preprint or journal-final version?"** before writing. This determines which format:

For Nature, Nature Portfolio, Nature Methods, Nature Machine Intelligence, or Science-like targets, also read `../venue-fit/references/07-nature-deep.md` before choosing the format.

### Format A: 1-section (CS-顶会, IEEE, 跨学科) — always

One paragraph, present tense for claims:

```
[Context/Problem: 1-2 sentences]
[Existing methods + limitation: 1 sentence]
[Your method: 1 sentence]
[Key results: 1-2 sentences with numbers]
[Significance: 1 sentence, optional]
```

**Real example (ResNet)**:
> "Deeper neural networks are more difficult to train. We present a residual learning framework to ease the training of networks that are substantially deeper than those used previously. We explicitly reformulate the layers as learning residual functions with reference to the layer inputs, instead of learning unreferenced functions. On the ImageNet dataset we evaluate residual nets with a depth of up to 152 layers — 8x deeper than VGG nets but still having lower complexity. An ensemble of these residual nets achieves 3.57% error on the ImageNet test set, and won the 1st place at the ILSVRC 2015 classification task."

Length: 122 words. P90 sentence: 26 words. Has 2 specific numbers (152, 3.57%).

### Format B: 1-section long (Nature / Science arXiv 预印版) — what we observed in 96-paper corpus

**Important finding from our 96-paper corpus**:
- 7 Nature/Science papers we sampled (AlphaFold 1, U-Net, AlphaFold 3, ESM3, BiomedGPT, AlphaMissense, RoseTTAFold) — **all used 1-section abstract** in the arXiv/preprint version, not 5-section.
- This matches a known pattern: many authors submit 1-section to arXiv, then convert to 5-section only at journal final.

Same structure as Format A, but longer (150-300 words) and often no numbers in first sentence.

**Real example (U-Net)**:
> "There is large consent that successful training of deep networks requires many thousand annotated training samples. In this paper, we present a network and training strategy that relies on the strong use of data augmentation. To the best of our knowledge, our approach is the first to use a fully convolutional network for biomedical image segmentation. The architecture consists of a contracting path and a symmetric expanding path, and can be trained from very few images. The main contribution of this paper is the proposal of a novel network architecture..."

Length: ~250 words. Single paragraph. Describes method in 3 sentences.

### Format C: 5-section (Nature / Science 期刊终稿) — optional, only if user is at journal-final stage

**Caution**: In our 96-paper corpus, **we did NOT observe 5-section abstracts** (because arXiv versions are 1-section). The 5-section format is the **Nature editorial guideline**, not what authors typically write pre-submission. If you write 5-section, **verify against Nature's most recent author guidelines**.

When the user is targeting Nature journal-final or editor-requested revision, use `../venue-fit/references/07-nature-deep.md` to check the first paragraph, display-item, Data Availability, Code Availability, and reporting implications. Do not invent any of those statements; flag missing information.

5 short paragraphs, total 150-200 words:

```
Paragraph 1: Context (1 sentence, why domain matters)
Paragraph 2: Problem (1 sentence, what's still unsolved)
Paragraph 3: Approach (1-2 sentences, your method/dataset)
Paragraph 4: Results (1-2 sentences, key numbers)
Paragraph 5: Implications (1 sentence, what it means for the field)
```

**Real example (AlphaFold 1, journal-final)**:
> "Proteins are essential to life, and understanding their structure can facilitate a mechanistic understanding of their function.
>
> However, current methods cannot accurately predict protein structures from sequence alone.
>
> Here we provide the first computational method that can regularly predict protein structures with atomic accuracy even where no similar structure is known.
>
> In the 14th Critical Assessment of protein Structure Prediction (CASP14), our method achieved a median backbone accuracy of 0.96 Å on the Cα RMSD_95 metric.
>
> These results demonstrate that deep learning methods can produce accurate protein structures without expensive, time-consuming experimental procedures."

Length: 134 words. Has "Here we" (Nature marker). Has 1 specific number (0.96 Å).

## How to write a good abstract

### 1. Start with the problem, not the background

❌ "In recent years, deep learning has achieved great success in..."
❌ "X has attracted increasing attention"
✅ "Deeper networks are harder to train." (ResNet)
✅ "Proteins are essential to life." (AlphaFold)
✅ "Skin cancer is primarily diagnosed visually." (Esteva)

### 2. Include 2-3 specific numbers

❌ "Our method achieves significant improvement"
✅ "Our method achieves 92.3% accuracy on ImageNet (vs 87.1% for baseline)"

Good numbers: accuracy, F1, error rate, dataset size, speedup, parameter count.

### 3. Use the venue's signature opening

| Venue | Common opening (from our 96-paper corpus) |
|---|---|
| CS-顶会 (NeurIPS/CVPR) | "We present/propose/introduce ..." (0.65-1.00/paper) |
| IEEE | "We propose ..." (0.71/paper) |
| 跨学科 | "Although X, we find Y" (2.11/paper — highest) |
| Nature (Format B, arXiv) | "We present / We propose / We describe ..." (no "Here we" needed) |
| Nature (Format C, journal-final) | "Here we ..." (editorial guideline, not seen in our corpus) |

### 4. No empty phrases

| Phrase | Replace with |
|---|---|
| "It is worth noting" | (delete) |
| "We believe" | (delete; or use "we observe" / "we find") |
| "In this paper, we will" | "We ..." (present tense) |
| "Our method is novel" | (delete "novel") |
| "Significant improvement" | "improvement by X%" |

### 5. Length

| Format | Venue | Target length | Hard limit |
|---|---|---|---|
| A (1-section) | CS-顶会 | 100-150 words | 200 |
| A (1-section) | IEEE TPAMI/TIP | 200-300 words | 300 |
| A (1-section) | 跨学科 (AER/Annu Rev) | 150-250 words | 300 |
| B (1-section long) | Nature/Science arXiv | 200-300 words | 350 |
| C (5-section) | Nature/Science 期刊终稿 | 150-200 words | 250 |

## Input requirements

Ask the user for whatever's missing:

1. **Target venue** (if not obvious from existing draft)
2. **Preprint or journal-final?** (default: preprint, i.e. Format A or B)
3. **Key claims** — what problem does the paper solve? (1-2 sentences)
4. **Key results** — what are the 2-3 most important numbers/findings?
5. **Method** — what's the approach in 1 sentence? (or "I don't know, please infer from the text")
6. **Existing draft** — if they have one, paste it. We rewrite, not start from scratch.

## What you do NOT do

- Don't add claims that aren't in the paper.
- Don't add citations (abstracts usually don't have citations in CS/EEE/Nature).
- Don't repeat info that's in the title.
- Don't use abbreviations without defining them.
- Don't use "we" for things the paper doesn't actually do.

## Output format

```
### Venue
<venue, e.g. Nature>

### Format
<A, B, or C>

### Preprint or journal-final?
<answer>

### Before (if user provided draft)
> [paste draft]

### After
> [rewritten abstract]

### Why this works
- Opens with problem (1 sentence, no background)
- Uses venue signature: "We propose" (IEEE) / "We present" (CS-顶会) / "We describe" (Nature arXiv)
- 2-3 specific numbers
- Length: N words (target range for <venue>)

### What's still soft / what to confirm
- Any wording you're not sure about
- Whether the result numbers are right (user must verify)
- For Nature targets: whether Data Availability, Code Availability, and reporting requirements are already satisfied elsewhere in the manuscript
```

## Common pitfalls

1. **Too long.** First draft usually is. Cut "It is worth noting" / "Moreover" / "Furthermore".
2. **Too vague.** Replace "significant" with the actual number.
3. **Wrong tense.** Use present tense for what the paper does, past for results.
4. **Wrong format for venue.** Format C (5-section) is editorial guideline, not what arXiv authors write. Default to Format A or B.
5. **Missing "Here we" for journal-final Nature.** If you choose Format C, include at least one "Here we ..." or "We present ...".
6. **Repeating the title.** Title + first sentence should be different angles.

## When to ask before writing

- **No venue named** → "Which venue? 6 options: NeurIPS/CVPR, ICML/ICLR, classic, Nature/Science, IEEE TPAMI/TIP, AER/Annu Rev"
- **No preprint/journal-final info** → "Preprint (Format A or B) or journal-final (Format C)?"
- **Multi-section input** → "Which section? Abstract? Intro? Methods? Results?"
- **No key results given** → "I need 2-3 specific numbers (accuracy, F1, etc.). What are yours?"
- **No method known** → "I need a 1-sentence method description. What's your approach?"

## Self-test result (from our 96-paper corpus)

We validated Format A and B against actual paper abstracts:

| Format | Verdict |
|---|---|
| Format A (1-section, CS/IEEE/跨学科) | ✅ Matches 14/14 sampled papers (ResNet, MAE, ConvNeXt, SAM, DDPM, CLIP, Swin, Restormer, MWFormer, ...) |
| Format B (1-section long, Nature arXiv) | ✅ Matches 7/7 sampled Nature arXiv preprints (AlphaFold 1, U-Net, AlphaFold 3, ESM3, BiomedGPT, AlphaMissense, RoseTTAFold) |
| Format C (5-section) | ⚠️ Not directly observed in our 96-paper corpus (arXiv preprints are 1-section). Verify against Nature's current author guidelines before using. |

## Examples

`examples/` contains 5 real before/after pairs from our 96-paper corpus, showing how the same paper's abstract looks in different venues.

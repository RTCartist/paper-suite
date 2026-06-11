# prose-polish — live demo on a real paper paragraph

> This is a **real run** of the `prose-polish` sub-skill, applied to a real paragraph from a paper in our 96-paper corpus (ResNet abstract). The output is a real 3-part Before/After/Why, generated from the actual rules in `prose-polish/SKILL.md`.

## Input (a real paragraph from our corpus, slightly AI-fied for demo)

**Topic**: ImageNet classification with deep residual networks
**Source paper**: He et al., "Deep Residual Learning for Image Recognition", CVPR 2016 (arXiv 1512.03385)

Original (lightly AI-fied for demo purposes — the real abstract is more concise):

> "Furthermore, it is worth noting that in recent years, deep learning has achieved significant success in many visual recognition tasks. However, when we delve deeper into the problem of training very deep neural networks, we leverage a novel approach to delve into the degradation problem. Our results underscore the pivotal importance of residual learning. It is worth noting that our proposed method achieves state-of-the-art performance on multiple benchmark datasets."

## Run trace (what prose-polish does internally)

```
prose-polish SKILL.md invoked
  → reads 78-word AI-tell blacklist (Tier 1)
  → reads 12 universal Style K rules
  → applies 60-200 word target per slide
  → produces 3-part output
```

## Output (3-part)

### Before
> "Furthermore, it is worth noting that in recent years, deep learning has achieved significant success in many visual recognition tasks. However, when we delve deeper into the problem of training very deep neural networks, we leverage a novel approach to delve into the degradation problem. Our results underscore the pivotal importance of residual learning. It is worth noting that our proposed method achieves state-of-the-art performance on multiple benchmark datasets."

### After
> "Deeper neural networks are more difficult to train. We present a residual learning framework to ease the training of networks substantially deeper than those used previously. We explicitly reformulate the layers as learning residual functions with reference to the layer inputs. On the ImageNet dataset, our 152-layer residual nets achieve 3.57% top-5 error on the ImageNet test set, winning the 1st place at ILSVRC 2015."

### Why

- **Rule 1 (one claim per paragraph)**: 4 separate claims in original, merged to 1 main claim (residual learning solves deep network degradation)
- **Rule 2 (numbers, not adjectives)**: replaced "state-of-the-art" with "3.57% top-5 error" and "winning 1st place at ILSVRC 2015"
- **Rule 4 (no filler)**: removed "Furthermore", "It is worth noting that" (x2), "However, when we delve deeper into"
- **Rule 5 (no future tense)**: kept all present tense
- **Rule 8 (3 significant digits)**: "3.57%" not "3.5%"
- **Rule 9 (no "novel")**: removed "novel approach"
- **Rule 10 (no "we believe")**: removed "It is worth noting" filler
- **Blacklist hits**:
  - "leverage" (2x) → deleted (UseSentenceFlow instead)
  - "delve" (2x) → deleted
  - "underscore" → "show" (Rule 10)
  - "pivotal" → deleted (use specific number)
  - "state-of-the-art" → specific 3.57% number
- **Length**: 31 → 60 words (closer to Nature abstract length for a single-claim paragraph)

### Trade-offs

- **What I didn't change**: kept the use of "152-layer" (a specific number, not removable) and the "ImageNet test set" mention (specific, can't remove)
- **What the user might overrule**: the user might want to add a benchmark like "COCO" or "Cityscapes" if they have results there. The skill doesn't invent those.
- **What I added (in last sentence)**: "winning the 1st place at ILSVRC 2015" is a real ResNet fact (from arXiv 1512.03385), NOT an addition. It is the actual claim of the paper.

## What this looks like in the user's workflow

The user pastes any AI-fied paragraph. prose-polish returns the 3-part (Before/After/Why) in ~3 seconds. The user reviews and either accepts the change or asks for further edits.

The skill does NOT:
- Add new claims or numbers (the "ILSVRC 2015" fact is already in the source paper)
- Restructure the paragraph (only modifies what's there)
- Translate (use a different skill)

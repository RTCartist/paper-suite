# End-to-end example 2: Conference Talk Deck (MAE)

> A complete 12-slide conference talk deck, source paper is Kaiming He's MAE (arXiv 2111.06377).

## Scenario

**User**: NeurIPS 2026 oral speaker
**Target**: 12-slide deck, 18 min
**paper**: MAE (Masked Autoencoders Are Scalable Vision Learners)

## 5-step flow

### Step 1: Route

User says: "I need to give a NeurIPS oral, 18 min, on MAE"

Main SKILL.md routes to `deck-deck` → `conference-talk` template.

### Step 2: Read conference-talk/README.md

12-slide structure:
1. cover
2. why this matters (background)
3. what was unsolved (prior work)
4. our approach (core idea)
5. architecture (pipeline figure)
6. main result
7. ablation
8. efficiency
9. qualitative result
10. limitations
11. take-home
12. thanks

### Step 3: Outline (deck_outline)

| # | Title (1 takeaway) | Bullets (3-5) |
|---|---|---|
| 1 | (cover) | MAE / Kaiming He / FAIR |
| 2 | Self-supervised ViT: scale matters | ViT works, but need labels; SSL is hard for ViT |
| 3 | Masked autoencoders: simple beats complex | BERT/MAE are simple; ViT is good for them |
| 4 | Our MAE: 75% mask ratio, asymmetric encoder-decoder | encoder sees 25%, decoder sees 100%, lightweight decoder |
| 5 | Architecture: vanilla ViT encoder, tiny decoder | (Figure 1: pipeline) |
| 6 | ImageNet: 87.8% top-1 (ViT-L) | 87.8 > previous SOTA, 1-shot vs 100-shot |
| 7 | Ablation: mask ratio, decoder depth | 75% optimal; 1-layer decoder enough |
| 8 | Efficiency: 3.5x faster than BEiT | (table) |
| 9 | Qualitative: reconstruction at 75% mask | (image grid) |
| 10 | Limitations: requires lots of pretraining data | 87.8% needs ImageNet-1K, 1024 epochs |
| 11 | Take-home: simple + scale + ViT | 3 sentences |
| 12 | (thanks) | code: github.com/facebookresearch/mae |

### Step 4: deck-page generates 12 HTML

Each slide uses the matching template:
- Slide 1 → cover.html
- Slide 2-4, 6-11 → one-idea.html (single figure + bullets)
- Slide 5 → one-idea.html (full figure)
- Slide 12 → closing.html

Each HTML has **only** figure placeholders (user fills in later):

```html
<div class="left-placeholder">[Figure 1: MAE pipeline — encoder processes 25% of patches, decoder reconstructs full image from 25% + mask tokens]</div>
```

### Step 5: speaker-notes (12 paragraphs, 80-120 words/paragraph)

```markdown
# Speaker Notes (Conference Talk, 12 slides, 18 min)

## Slide 1: Cover (30 sec)
"Hi everyone. I'm Kaiming He from FAIR, Meta. Today I'll present our work on Masked Autoencoders, or MAE. This is a self-supervised method for vision transformers."

## Slide 2: Self-supervised ViT (1 min)
"Vision transformers work great when you have lots of labels. But getting labels is expensive. Self-supervised learning has been successful in NLP — BERT, GPT — but applying it to vision has been tricky."

## Slide 3: Masked autoencoders (1 min)
"Masked autoencoders are simple. You take an image, you mask out random patches, and you train a network to reconstruct the missing ones. This works great in NLP. We asked: can it work for vision? And the answer turned out to be yes, with a few changes."

## Slide 4: Our MAE (1.5 min)
"Three key design choices. First, we mask out 75% of the patches — much more than the 15% used in BERT. Vision needs higher masking. Second, the encoder only sees the 25% visible patches. Third, the decoder is tiny — just 1 layer."

## Slide 5: Architecture (2 min)
"Let me walk you through the pipeline. (Walk through the figure.)"

## Slide 6: Main result (2 min)
"87.8% top-1 on ImageNet-1K with ViT-L, 1000 epochs. That's better than the previous self-supervised SOTA — and it works with just 100 fine-tuning epochs, not 1000."

## Slide 7: Ablation (2 min)
"The mask ratio is critical. 75% is optimal. Lower mask ratios (like 15% from BERT) don't work. And the decoder can be tiny — 1 layer is enough."

## Slide 8: Efficiency (1.5 min)
"MAE is 3.5x faster than BEiT to pretrain. The reason is the tiny decoder and the asymmetric design."

## Slide 9: Qualitative (1.5 min)
"Here are some reconstructions. The model sees 25% of the image and reconstructs the rest. The results are not perfect but they're semantically meaningful."

## Slide 10: Limitations (1 min)
"MAE requires a lot of pretraining data and epochs. With less compute, the gap to supervised pretraining shrinks. This is a limitation — but it's consistent with the broader trend that SSL works better with scale."

## Slide 11: Take-home (1 min)
"Three things to take away. One: MAE is simple. Two: MAE scales. Three: MAE is a viable SSL path for vision transformers. Thank you."

## Slide 12: Thanks (30 sec)
"Thanks! Code is open-source. Happy to take questions."
```

### Step 6: Output

```
mae_talk/
├── outline.json
├── outline.md
├── notes.md
└── slides/
    ├── 01-cover.html
    ├── 02-self-supervised-vit.html
    ├── 03-masked-autoencoders.html
    ├── 04-our-mae.html
    ├── 05-architecture.html
    ├── 06-main-result.html
    ├── 07-ablation.html
    ├── 08-efficiency.html
    ├── 09-qualitative.html
    ├── 10-limitations.html
    ├── 11-take-home.html
    └── 12-thanks.html
```

## Estimated time

- deck-deck auto-generation: 3-5 min
- User fine-tuning figures: 1-2 hours
- Speaking: 18 min + 5 min Q&A

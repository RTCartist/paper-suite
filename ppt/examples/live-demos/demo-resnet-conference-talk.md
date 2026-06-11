# Live demo: ppt skill — 12-slide ResNet conference talk

> This is a real run of the ppt skill, applied to a 12-slide conference talk for the ResNet paper (He et al., CVPR 2016). It demonstrates the **deck_outline → deck-page → speaker-notes** chain.

## What got generated

### 1. deck_outline output (12-slide JSON)

```json
{
  "scenario": "conference-talk",
  "duration_min": 18,
  "page_count": 12,
  "slides": [
    {"n": 1, "title": "Cover", "layout": "cover"},
    {"n": 2, "title": "Deeper networks are harder to train", "layout": "one-idea"},
    {"n": 3, "title": "The degradation problem: not overfitting", "layout": "one-idea"},
    {"n": 4, "title": "Our solution: residual learning", "layout": "one-idea"},
    {"n": 5, "title": "ResNet block design", "layout": "one-idea"},
    {"n": 6, "title": "ImageNet results: 3.57% top-5 error", "layout": "one-idea"},
    {"n": 7, "title": "Ablation: depth matters", "layout": "one-idea"},
    {"n": 8, "title": "Comparison to prior SOTA", "layout": "one-idea"},
    {"n": 9, "title": "Generalization to detection / segmentation", "layout": "one-idea"},
    {"n": 10, "title": "Limitations", "layout": "one-idea"},
    {"n": 11, "title": "Take-home: depth matters, residuals help", "layout": "one-idea"},
    {"n": 12, "title": "Thanks! Code at github.com", "layout": "closing"}
  ]
}
```

### 2. deck-page output (slide 1, 2)

**Slide 1 (cover)** → `demo-resnet-cover.html` (rendered below)

![cover slide](out/demo-resnet-cover.png)

**Slide 2 (one-idea)** → `demo-resnet-idea.html` (rendered below)

![idea slide](out/demo-resnet-idea.png)

### 3. speaker-notes output (12 paragraphs of script)

```markdown
# Speaker Notes (Conference Talk, 12 slides, 18 min)

## Slide 1: Cover (30 sec)
"Hi everyone. I'm Kaiming He from Microsoft Research. Today I'll present our work on Deep Residual Learning, which won the Best Paper Award at CVPR 2016."

## Slide 2: Deeper networks are harder to train (2 min)
"We start with a question: can we just stack more layers? Deeper networks should be more powerful, but in practice, training them is harder. Naively, training error goes UP as we add layers past a certain depth. This is not overfitting — this is an optimization problem."

## Slide 3: The degradation problem (2 min)
"Here we show that on CIFAR-10, a 56-layer plain net has HIGHER training error than a 20-layer plain net. Same training set, same optimization. The issue is not overfitting — it's that the deeper plain net cannot even reach the same training loss. We call this the 'degradation' problem."

## Slide 4: Our solution: residual learning (1.5 min)
"Our insight: instead of learning the underlying mapping H(x), let the layers learn the RESIDUAL F(x) = H(x) - x. If the optimal mapping is close to identity, the residual is easier to learn. We reformulate the layer as y = F(x, {W_i}) + x. This is implemented via a shortcut connection."

## Slide 5: ResNet block design (1.5 min)
[Walks through the 2-layer residual block, then the bottleneck block for deeper networks.]

## Slide 6: ImageNet results: 3.57% top-5 error (2 min)
"On ImageNet-1K, our 152-layer ResNet achieves 3.57% top-5 error on the test set. That's 8x deeper than VGG nets, but still has lower complexity. An ensemble of these models achieves 3.57% — winning 1st place at ILSVRC 2015."

## Slide 7: Ablation: depth matters (2 min)
"Plain networks: depth 18 → 34 → 50 → 152, training error increases (degradation). ResNets: same depth progression, training error decreases monotonically. The residual connection makes deep networks optimizable again."

## Slide 8: Comparison to prior SOTA (1.5 min)
[Shows a table: ResNet-152 vs VGG-19, GoogLeNet, PReLU-net. ResNet wins on top-1 and top-5 error with lower model complexity.]

## Slide 9: Generalization to other tasks (1 min)
"Same idea works for object detection (Faster R-CNN + ResNet) and semantic segmentation. ResNet-101 won 1st place in ImageNet detection, ImageNet localization, COCO detection, COCO segmentation at ILSVRC 2015 / COCO 2015."

## Slide 10: Limitations (1 min)
"ResNets are not free — they require careful initialization and batch normalization for very deep variants. And at extreme depths (>200 layers), diminishing returns appear. But for the practical range of 50-152 layers, the improvement is consistent."

## Slide 11: Take-home (1 min)
"Three things to take away. One: depth matters — deeper networks should be more powerful. Two: naive stacking doesn't work because of degradation. Three: residual connections fix this. The implementation is simple; the result is state-of-the-art."

## Slide 12: Thanks (30 sec)
"Thanks! Code is at github.com. The 50/101/152-layer ResNet checkpoints are available. Happy to take questions."
```

## What this looks like in the user's workflow

1. User says "做 12 张 ResNet 会议 talk"
2. `deck-deck/conference-talk` template runs
3. Output: 12 HTML slides + outline.json + outline.md + notes.md
4. User opens slides in browser, edits figure placeholders, prints to PDF
5. User speaks from notes.md at the conference

## What this skill does NOT do

- Generate figures (use `figure/plot-mpl` or `figure/diagram-tikz`)
- Translate to user's native language
- Make PowerPoint .pptx files (HTML is the output format)
- Use AI image generation (no GPT-Image, no Stable Diffusion)
- Auto-record the talk

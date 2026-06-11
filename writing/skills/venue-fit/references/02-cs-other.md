# Venue Rules: CS Top-tier Other (ICML / ICLR / NeurIPS RL/NLP/3D)

**Based on 20 CS other corpus papers (RL, NLP, 3D, diffusion, multimodal)**

## 0. Quantitative baseline (CS-Other)

| Metric | Mean |
|---|---|
| Page count | 36.5 |
| Abstract sentence mean | 23.4 words |
| Full-text sentence P90 | 40.4 words |
| Paragraph length | 491.6 words |
| Table count | 11.2 |
| Figure count | 9.1 |
| Opening word top | "In this work" 0.80, "We present" 0.50, "In this paper" 0.50 |

## 1. Differences by sub-area

### 1a. Reinforcement Learning (PPO, DQN, AlphaGo)
- Abstract must give "game/task name + score"
- Experiments section must include ablation on reward shaping
- Citing Sutton & Barto is basic etiquette
- Reference: PPO (0.80/paper uses "In this work")

### 1b. NLP (BERT, T5, Transformer)
- Classic opening "We propose a new ..." or "We introduce ..."
- Must include GLUE / SuperGLUE / SQuAD standard benchmarks
- Table must have 4-8 task横向 comparison
- Reference: BERT / T5 / Attention is All You Need

### 1c. 3D / Point Cloud (PointNet)
- Abstract must include "point cloud" or "unordered set" keywords
- Experiments must include ModelNet40 / ShapeNet / S3DIS
- Reference: PointNet

### 1d. Diffusion Models (DDPM, CLIP, DALL-E)
- Opening "in this work" or "here we present" (high 0.80)
- Must include FID / IS scores
- Figure 1 must include sample samples (8-16 grid)
- Reference: DDPM / CLIP

### 1e. Report-type (GPT-4, Gemini, Llama 3)
- **Structure differs from paper**, closer to blog post:
  - Section 1: Introduction (1 paragraph)
  - Section 2: Capabilities (table + cases)
  - Section 3: Limitations (admit)
  - 4: Safety / 5: Conclusion
- Reference: GPT-4 Tech Report / Gemini / Llama 3

## 2. Opening sentence library (20 papers stats, per paper)

- "In this work, we..." (0.80) ← most common
- "We present..." (0.50)
- "In this paper, we..." (0.50)
- "Although..." (0.20)
- "We introduce..." (0.35)
- "We propose..." (0.25)
- "This paper..." (0.25)
- "We demonstrate..." (0.15)

## 3. Real corpus (6 papers)

| Paper | Sub-area | Opening pattern |
|---|---|---|
| Attention (Vaswani 2017) | NLP | "The dominant sequence transduction models..." |
| DDPM (Ho 2020) | Diffusion | "We present high quality image synthesis..." |
| CLIP (Radford 2021) | Multimodal | "State-of-the-art computer vision systems..." |
| PPO (Schulman 2017) | RL | "We propose a new family of policy gradient..." |
| GCN (Kipf 2017) | Graph | "We present a scalable approach..." |
| PointNet (Qi 2017) | 3D | "Point cloud is an important type of geometric data..." |

---

*Generated*

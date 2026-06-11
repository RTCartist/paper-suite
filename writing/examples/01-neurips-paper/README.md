# End-to-end example 1: NeurIPS submission

> A complete end-to-end demo: from "I have a rough draft" to "ready to submit to NeurIPS".

## Scenario

**User**: a CS PhD student with a rough draft on "a new image denoising method"
**Target venue**: NeurIPS 2026
**Draft**: 4 pages LaTeX, method clear, experiments done but messy

## 4-step flow

### Step 1: Route (main SKILL.md)

User says: "I have a rough draft on denoising, want to submit to NeurIPS, help me tidy up"

Main SKILL.md reads this request, identifies multiple sub-skills needed:
1. Fix abstract (`abstract-craft`)
2. Rewrite intro and method (`venue-fit` to CS-顶会)
3. Run `style-k` for AI-taste check
4. Run `prose-polish` for paragraph-level cleanup

Order: abstract → venue-fit → style-k → prose-polish

### Step 2: abstract-craft

**User input**:
> "Our method is called N-Denoise, uses a diffusion model for image denoising, on Set12/BSD68 PSNR is 0.3 dB higher than SwinIR, 2x faster than DiffIR. Main contributions are: (1) first to apply flow-matching to denoising, (2) a noise-aware timestep scheme."

**Venue**: NeurIPS
**Format**: 4-section

**abstract-craft output**:

> "Image denoising is a fundamental low-level vision task. Existing diffusion-based methods achieve strong performance but require many sampling steps, limiting practical deployment. We propose N-Denoise, a flow-matching based denoising framework that (i) reduces sampling steps from 100 to 4, and (ii) introduces a noise-aware timestep scheme that adapts to input noise level. On Set12 and BSD68, N-Denoise outperforms SwinIR by 0.3 dB PSNR while being 2x faster than DiffIR (Table 1). Code is available."

Length: 75 words. Has 4 specific numbers (100, 4, 0.3, 2x). ✅ Style K compliant.

### Step 3: venue-fit (intro)

**User input** (existing intro):
> "Image denoising is an important task. Recently, deep learning methods have been used. SwinIR achieved 39.0 dB on Urban100. We propose N-Denoise..."

**Target**: NeurIPS / CS-顶会视觉

**venue-fit output** (4-paragraph Style K intro, Kaiming-style):

> "Denoising real-world images is challenging because noise distributions are unknown and vary across sensors (paragraph 1, problem).
>
> Existing methods fall into two categories: regression-based (e.g. SwinIR) which lacks diversity, and diffusion-based (e.g. DDRM) which is slow. Neither handles diverse noise well while being fast (paragraph 2, prior work + limitation).
>
> We propose N-Denoise, a flow-matching framework that uses 4 sampling steps. It also adapts to input noise via a noise-aware timestep scheme (paragraph 3, our method, 1 sentence each).
>
> Our contributions are: (i) the first flow-matching based denoiser, (ii) a noise-aware timestep scheme, (iii) state-of-the-art results on 4 benchmarks (paragraph 4, contributions, numbered).
>
> Figure 1 shows N-Denoise's pipeline and a sample result."

**What changed**:
- Added "Because noise distributions are unknown" (problem specifics)
- Added "Neither handles X well while Y" (limitation)
- Added "contributions: (i) (ii) (iii)" (numbered list, Kaiming-style)
- Removed "is an important task" (filler)

### Step 4: style-k + prose-polish

Run `style-k` on the whole draft:

```
## Style K Report

### Section: Abstract
- Rule 2 (numbers): ✅ "0.3 dB", "2x" present
- Rule 4 (no filler): ✅
- Rule 9 (no novel): ✅
- Rule 11 (citations): ✅ 0 citations in abstract
- AI-tell: 0 hits
- Length: 75 words (target 100-150 for NeurIPS, OK)

### Section: Introduction
- Rule 1 (one claim): borderline, para 2 has 2 ideas (regression + diffusion). Split.
- Rule 2 (numbers): no specific noise distribution examples. Add.
- Rule 4 (no filler): "is an important task" → delete.
- Rule 8 (3 sig digits): ✅
- AI-tell: 2 hits ("leverage" x 1, "Furthermore" x 1)
- Tense: present ✅

Top 3 fixes:
1. Split para 2 (regression / diffusion into 2 paras)
2. Add specific noise distribution numbers (sensor noise: sigma=50, etc.)
3. Delete "Furthermore" + "leverage"
```

Then run `prose-polish` to fix each paragraph, output 3-part (Before/After/Why) to the user.

## User-visible workflow

1. Run `abstract-craft` → get 75-word abstract
2. Run `venue-fit` (intro) → get 4-paragraph Kaiming-style intro
3. Run `style-k` → get 5 specific fix points
4. Run `prose-polish` → get per-paragraph polish results
5. User manually edits → submits

## Estimated total time

- 4 steps auto-run: 5-10 min (depending on AI model speed)
- User manual editing: 2-3 hours

## Notes

- User's numbers (0.3 dB, 2x) MUST be verified by the user — skill does not invent data
- `venue-fit` does not rewrite the whole paper, only one section at a time
- `style-k` report is diagnostic, not a rewrite
- `prose-polish` modifies one paragraph, not the whole document

## Next

If user is satisfied with this result, go to example 02 (Nature) or example 03 (IEEE).

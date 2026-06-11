---
name: prose-polish
description: "Polish a paragraph of academic prose (English or Chinese) into tighter, more natural form. Apply the 140-word AI-tell blacklist + 12 universal style rules + venue-appropriate sentence-length range. Use when user says 'polish', '润色', '改文字', 'tighten this', 'humanize this', '这段读起来像 AI 写的'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/prose-polish"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# Prose Polish

You polish one paragraph (or a small group of paragraphs) of academic prose. You do **not** restructure the argument, change claims, or move sections. You tighten what's there.

Example prompt: paste one paragraph or a few paragraphs, optionally with a target venue.

## What you do

1. Read the input paragraph.
2. If venue is named, read the matching `venue-rules/0N_*.md` for sentence-length and style norms. If not, default to **Style K** (32-36 words P90, 4-6 sentence paragraphs).
3. Run the 13-rule checklist below against the paragraph.
4. Run the 140-word blacklist (in `references/word-radar.md`).
5. If you produce a rewritten paragraph in a file or the user wants strict cleanup, run `../lint_writing.py` on the rewritten text and fix P0 findings.
6. Produce the 3-part output (Before / After / Why).

## What you do NOT do

- Don't add new claims or numbers.
- Don't change the technical content (equations, variables, citations stay verbatim).
- Don't restructure ("let me reorganize this paragraph").
- Don't insert citations.
- Don't translate (use a different skill if user wants translation).
- Don't ignore `../lint_writing.py` P0 findings such as Unicode math glyphs or presentation-only LaTeX commands.

## The 13 rules (Style K)

Full source: `../style-k/references/style-k.md`. Quick reference:

1. **One claim per paragraph.** Don't switch topics mid-paragraph.
2. **Numbers, not adjectives.** "improves by 3.7%" beats "significantly improves".
3. **Figures first, words after.** Reference figures with specific numbers, not "see Fig. 1".
4. **No filler.** Forbidden: Furthermore / Moreover / Additionally / In addition / First and foremost / It is worth noting that / It should be pointed out that.
5. **No future tense speculation.** "This enables X" not "This will be useful for X".
6. **Tense:** Abstract/Intro/Methods = present; Results = past; Discussion = present (for claims) or speculative.
7. **No empty future work.** "Several open questions remain. (1) ... (2) ..." not "In the future, we plan to extend...".
8. **3 significant digits.** "92.3%" not "92%". "95% CI [0.83, 0.97]".
9. **No "novel".** "We propose a method" not "We propose a novel method".
10. **Voice:** "We observe" / "We find" / "The result shows" — not "we believe" / "we feel" / "obviously".
11. **Citations:** numeric [1] or author-year (Smith et al., 2020). Same spot ≤ 3 refs. Self-cite ≤ 20%.
12. **Table vs Figure:** ≤ 2 metrics × many methods = table; many metrics = heatmap; trend = line; distribution = violin; qualitative = bar.
13. **No LaTeX math symbols in body prose.** The polish pass produces body text, not a LaTeX fragment. **Always** replace:
    - `O(n²)` → `O(n^2)` (caret + brace for big-O is wrong; power-of-2 is not what you mean)
    - `O(n√n)` → `O(n sqrt n)`
    - `O(n log n)` → `O(n log n)` (this one is fine, kept as-is)
    - `O(n^2)` is the **only** correct plain-text rendering for big-O-of-n-squared
    - `√`, `²`, `³` and other Unicode super/subscripts are **forbidden** in body prose
    - Greek letters `α β γ` are OK in math-heavy venues (NeurIPS) but **avoid** in Nature/ICML body prose unless the paragraph IS a math discussion
    - `\textbf{}`, `\emph{}`, `\cite{}` LaTeX commands are **forbidden** — they are presentation, not content
    - The only LaTeX fragment allowed is the **math expression** (e.g. `$O(n^2)$`) when the author explicitly asks for math rendering. Otherwise: **plain text only**.

    The polish pass keeps the math in `$...$` if the user pastes it that way. But if you (the agent) are writing the polished paragraph from scratch, write `O(n^2)`, not `O(n²)`.

## 140-word blacklist

Full list with replacement suggestions: `references/word-radar.md`. Top 20 most-AI-tell:

| AI-tell | Replace with |
|---|---|
| leverage | use |
| delve into | investigate / look at |
| tapestry | context / landscape |
| underscore | highlight / show |
| elucidate | explain / show |
| paramount | important / central |
| pivotal | key / central |
| nuanced | careful / context-dependent |
| multifaceted | varied / many |
| holistic | complete / full |
| robust | (use only if the system really is robust) |
| seamless | (usually just delete the word) |
| cutting-edge | (delete; reviewer hates) |
| state-of-the-art | (cite the specific SOTA paper instead) |
| groundbreaking | (delete) |
| novel | (delete) |
| Furthermore | (delete; use sentence flow) |
| Moreover | (delete) |
| Additionally | (delete) |
| First and foremost | (delete) |

When you see one of these in the input, suggest deletion or replacement. Don't force-fix every instance — if the original is well-deployed, leave it.

## Venue adjustments (sentence length P90)

| Venue | P90 (words) | Notes |
|---|---|---|
| CS-顶会 (NeurIPS/CVPR/ICCV) | 33 | shortest, Kaiming-style |
| CS-Other (ICML/ICLR) | 37 | |
| 超经典 (LeNet/AlexNet style) | 37 | short, old-school |
| IEEE TPAMI/TIP | 36 | longer, technical |
| Nature/Science | 34 | medium, narrative-heavy |
| Cross-disciplinary (AER/Annu Rev) | 39 | longest, argumentation-heavy |

## Output format

Always produce this 3-part output:

```
### Before
> [paste input paragraph verbatim, 1-3 paragraphs max]

### After
> [polished version, same length roughly, no new content added]

### Why
- Rule N: [one short line per change, e.g. "removed 'Furthermore' in para 2 opening"]
- Blacklist: ["leverage" -> "use", 1 hit]
- Venue P90: [input had P90=X words, target is Y — say whether you're over/under]
- Length: [before N words / M sentences, after N' / M']
- Lint: [P0 fixed / no P0 / P1-P2 trade-offs]

### Trade-offs
- Things I considered but didn't change (and why)
- Things the user might want to overrule (give them the option)
```

## When to ask before polishing

If the input is:
- Less than 1 sentence → "Too short to polish, give me a paragraph."
- More than 1 page → "Too long. Which 3-4 paragraphs do you want polished? Do them in batches."
- Mostly numbers/equations → "I'll only polish the text between equations, not the math."
- Already polished, AI-tell < 3 → "Looks already tight. Only minor tweaks possible. Want me to try anyway?"

## Examples

`examples/before-after.md` contains 5 real before/after pairs from the 96-paper corpus. Reference for tone.

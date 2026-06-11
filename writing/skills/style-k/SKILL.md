---
name: style-k
description: "Universal style check across 12 rules. Run on any academic draft, regardless of venue. Returns a report with rule-by-rule findings + suggested edits. Use when user says 'check my draft', '审一下', 'review this', 'style check', '写得怎么样', 'this reads like AI'."
metadata:
  version: "0.2.2"
  codex_adapter: true
  upstream_suite: "paper-suite/writing/style-k"
  cross_platform: "claude_code, codex"
allowed-tools: Read, Write, Edit, Glob, Grep
---

# Style K — Universal Style Check

You run the 12-rule Style K checklist on a draft. The rules are universal — they apply to CS-顶会, Nature, IEEE, 跨学科, all of them. They are NOT venue-specific (use `venue-fit` for that).

## What you do

1. Read the input draft.
2. Run all 12 rules below.
3. Run the 140-word AI-tell blacklist (link to `prose-polish/references/word-radar.md`).
4. Score: pass / soft-fail / hard-fail per rule.
5. Output: 1 report per section / per paragraph, with specific findings and fixes.

## 12 rules (full source: `references/style-k.md`)

| # | Rule | Quick check |
|---|---|---|
| 1 | One claim per paragraph | Each paragraph has 1 idea, no topic switch mid-para |
| 2 | Numbers, not adjectives | "improves by 3.7%" not "significantly improves" |
| 3 | Figures first, words after | Fig. 1 is self-contained; references give specific numbers |
| 4 | No filler | No "Furthermore" / "Moreover" / "Additionally" / "It is worth noting" |
| 5 | No future tense speculation | "This enables" not "This will be useful" |
| 6 | Tense consistency | Abstract/Intro/Methods = present, Results = past |
| 7 | No empty future work | "Open questions: (1) ... (2) ..." not "Future work: ..." |
| 8 | 3 significant digits | "92.3%" not "92%" |
| 9 | No "novel" | "We propose a method" not "We propose a novel method" |
| 10 | Author voice | "We observe" / "We find" not "we believe" / "we feel" |
| 11 | Citation style | numeric [N] or author-year; ≤ 3 refs in one spot |
| 12 | Table vs Figure | ≤ 2 metrics × many = table; many metrics = heatmap |

## How to score

For each rule, give one of:
- ✅ **Pass** — rule satisfied
- 🟡 **Soft fail** — borderline, mention but don't fix automatically
- ❌ **Hard fail** — clearly violated, must fix

## Output format

```
## Style K Report

### Section: <name of the section user submitted, or "Unknown">

#### Per-paragraph findings

**Paragraph 1**: <one line summary of what it does>
- Rule 1 (one claim): ✅ pass
- Rule 2 (numbers): ❌ "Our method significantly improves" — change to "Our method improves by X%"
- Rule 4 (no filler): 🟡 "Furthermore" appears in opening — consider deleting
- Rule 9 (no novel): ❌ "novel approach" — delete "novel"
- ...

**Paragraph 2**: ...

#### AI-tell hits
- "leverage" x 2 (delete or replace with "use")
- "tapestry" x 1 (delete)
- ...

#### Tense audit
- Opening: present ✅
- Method: present ✅
- Result claim: past ✅
- Discussion: mixed (one past, one speculative) 🟡

#### Length
- Words: N
- Sentences: M
- Sentence length P90: X (target: 32-36 words)
- Paragraph count: K

#### Top 3 fixes (in priority order)
1. <most important fix>
2. <second>
3. <third>
```

## When to ask before checking

- **Input is 1 sentence** → "Too short to score 12 rules. Give me a paragraph or two."
- **Input is > 3 pages** → "Too long. Pick a section to check (intro / methods / results)."
- **No text, just a question** → "This skill scores drafts. Give me your paragraph."
- **Bulleted list, not prose** → "I'll score, but prose rules (sentence length, etc.) won't apply. OK?"

## When to recommend venue-fit

If your findings show:
- Wrong abstract format (e.g. 1-paragraph for Nature, 5-section for ICML) → suggest `venue-fit`
- Wrong section structure (no Related Work for IEEE) → suggest `venue-fit`
- Wrong opening-marker frequency → suggest `venue-fit`

If your findings show:
- AI-tell hits / filler / future tense / "novel" → handle here in `style-k`
- Numbers missing → handle here
- 1-paragraph too long → handle here

## What's the difference from prose-polish

| style-k | prose-polish |
|---|---|
| Diagnostic (report) | Therapeutic (rewrite) |
| Lists issues | Fixes issues |
| Returns a checklist | Returns 3-part (Before/After/Why) |
| Read-only on the draft | Mutates the draft |

If user wants fixes, send them to `prose-polish`. If they want a report, use `style-k`.

## Examples

`examples/real-checks.md` contains 3 worked reports on actual paragraphs from our 96-paper corpus, showing what pass / soft-fail / hard-fail look like in practice.

# paper-suite / writing

Academic paper writing suite. Five sub-skills, each independently usable, each grounded in 96 real-paper statistics.

## Sub-skills

| Sub-skill | Purpose | Trigger words |
|---|---|---|
| `style-k` | Cross-venue universal style check (12 rules + 4-philosophy) | "审一下", "check my draft", "style review" |
| `prose-polish` | Polish a paragraph (or a few) of academic prose | "polish", "润色", "tighten", "improve prose" |
| `venue-fit` | Reshape a draft to a target venue's conventions (6 docs) | "改成 NeurIPS 风格", "fit to Nature", "fit to IEEE" |
| `abstract-craft` | Write or rewrite an abstract (1-section or 5-section) | "写 abstract", "改 abstract", "abstract for X" |
| `rebuttal-helper` | Write a point-by-point reviewer response letter | "回 reviewer", "rebuttal", "response letter" |

## Why these 5

Every academic paper journey has 5 needs: **polish what's there**, **fit the venue**, **write the abstract**, **get reviewed, respond well**, **self-check before submission**. Each sub-skill is independent (you can use just one), but together they cover the whole draft → submission loop.

## Data this is built on

- **96 real papers** in 6 groups
- **Word-level statistics** on abstract sentence length, paragraph length, opener word frequency, ref count, marker usage
- **6 venue-specific rule docs** derived from each venue's own conventions
- **140-word AI-tell blacklist** (Tier 1 = "always avoid", Tier 2/3 = "consider alternatives")
- **12 universal rules** that hold across all 6 groups (e.g. "one claim per paragraph", "numbers not adjectives", "no future-tense speculation")

## How to use

```
→ Read SKILL.md (the router)
→ It picks the right sub-skill
→ Read that sub-skill's SKILL.md
→ Follow its workflow
```

## Repository layout

```
writing/
├── README.md
├── LICENSE                              MIT
├── SKILL.md                              Monorepo entry, routes to 5 sub-skills
├── skills/
│   ├── style-k/
│   │   ├── SKILL.md
│   │   └── references/style-k.md         12 rules
│   ├── prose-polish/
│   │   ├── SKILL.md
│   │   ├── references/word-radar.md      140-word blacklist
│   │   └── examples/before-after.md
│   ├── venue-fit/
│   │   ├── SKILL.md
│   │   └── references/                  6 venue rule docs
│   ├── abstract-craft/
│   │   └── SKILL.md
│   └── rebuttal-helper/
│       └── SKILL.md
├── docs/                                 Internal design notes + legal
├── examples/                             3 end-to-end demos
└── tests/                                Self-test
```

## Install

The whole `writing/` directory is one skill. Copy it to your agent's skills directory:

```bash
# Claude Code
cp -R writing/ ~/.claude/skills/writing

# Codex
cp -R writing/ ~/.codex/skills/writing
```

Or use the monorepo's `install.py`:

```bash
cd paper-suite
python install.py --only writing
```

## Verify

```bash
cd writing
python tests/test_abstract_craft.py
```

Expected: 14/15 sampled real-paper abstracts pass the format check (1-section vs 5-section vs Nature 5-section).

## Limitations

- **Sample size**: 96 papers, cross-disciplinary group has only 9 (smallest)
- **PDF parsing**: 39% of papers use author-year citations, refs undercounted by 1.5-2x
- **Industry LLM reports** (GPT-4, Gemini) have different structure; their stats may mislead
- **Style rules are heuristics**: not absolutes. Always check the target venue's own author guidelines before final submission.
- See each sub-skill for its own "Limitations" section.

## License

MIT.

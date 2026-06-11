# Word Radar — AI-Tell Word Blacklist

> A 140-word soft-flag blacklist of phrases that AI-generated academic prose over-uses. We hand-curated this from:
> 1. The author's 96-paper calibration corpus (distilled into this packaged reference; no external corpus checkout is required at runtime)
> 2. Wikipedia "Signs of AI writing" (common-knowledge reference)
> 3. Public editor interviews from Nature/Science (publicly available statements about rejection patterns)

## Usage

- **See it → flag it → replace or delete**
- Each entry has: **trigger reason** + **replacement suggestion** + **exception** (when it's actually correct)
- This is **NOT a hard block** (don't force-rewrite every instance). It's a **soft flag** (highlight risk).
- If the original use is well-deployed (e.g. "leverage" in a finance paper, where the term is correct), leave it.

---

## Tier 1: Almost always delete (Top 20 most AI-tell)

| Word | Trigger reason | Replace with | Exception |
|---|---|---|---|
| leverage | AI 50% rate, humans < 5% | use | Only in finance / mechanics |
| delve into | AI 30% rate | investigate / look at | Very rare; usually delete |
| tapestry | empty metaphor | context / situation | Almost never |
| underscore | empty metaphor | highlight / show | Only in finance tables |
| elucidate | Latin-derived | explain / show | Delete |
| paramount | empty adjective | important / central | Delete |
| pivotal | empty adjective | key / central | Delete |
| nuanced | empty adjective | careful / context-dependent | Delete |
| multifaceted | empty adjective | varied / many | Delete |
| holistic | empty adjective | complete / full | Delete |
| robust | 80% of papers use it wrong (claim "robust" with 1 seed) | delete, or cite specific result | Only when actually robust |
| seamless | empty adjective | (just delete the word) | Delete |
| cutting-edge | marketing word | (delete; reviewer hates) | Delete |
| state-of-the-art | marketing word | cite specific SOTA paper | Delete |
| groundbreaking | marketing word | (delete) | Delete |
| novel | Nature editor suggested delete, but CS-顶会 NeurIPS/CVPR/ICCV also use it commonly | use sparingly, change to "We propose a method" | OK in contribution list |
| Furthermore | filler word | delete, use sentence flow | Delete |
| Moreover | filler word | delete | Delete |
| Additionally | filler word | delete | Delete |
| First and foremost | empty phrase | delete | Delete |

---

## Tier 2: Frequently AI-tell (21-50)

| Word | Replace with |
|---|---|
| accentuate | emphasize / show |
| amass | collect / gather |
| ameliorate | improve |
| amplify | increase / grow |
| alleviate | reduce / ease |
| ascertain | find / determine |
| advocate | argue for |
| articulate | state / explain |
| bear (metaphorical) | carry / have |
| bolster | support / strengthen |
| bustling | active / busy |
| cherish | (usually wrong) |
| conceptualize | frame / define |
| conjecture | guess / hypothesize |
| consolidate | combine / merge |
| convey | show / tell |
| culminate | end / result in |
| decipher | decode / read |
| demonstrate | show |
| depict | show |
| devise | design / create |
| delineate | describe / outline |
| delve | look at / examine |
| diverge | differ / separate |
| disseminate | spread / share |
| endeavor | try / attempt |
| engage (passive) | involve / use |
| enumerate | list / count |
| envision | imagine / plan |
| enduring | lasting / long-term |
| exacerbate | worsen / make worse |
| expedite | speed up / accelerate |
| foster | encourage / support |
| galvanize | motivate / trigger |
| harmonize | align / match |
| hone | sharpen / refine |
| innovate | (usually wrong) |
| inscription | text / label |
| integrate | combine / add |
| interpolate | estimate / fill in |
| intricate | complex / detailed |
| lasting | long-term / permanent |
| manifest | show / appear |
| mediate | (usually wrong) |
| nurture | grow / support |
| nuance | difference / detail |
| obscure | unclear / hidden |
| opt | choose |
| originates | comes from / starts |
| perceive | see / notice |
| perpetuate | continue / sustain |
| permeate | spread through |
| ponder | think about |
| prescribe | recommend / suggest |
| prevailing | current / dominant |
| profound | deep / important |
| recapitulate | summarize |
| reconcile | resolve / settle |
| rectify | fix / correct |
| rekindle | (rarely right) |
| reimagine | redesign |
| scrutinize | examine / study |
| substantiate | support / prove |
| tailor | design / adapt |
| testament | (usually wrong) |
| transcend | go beyond |
| traverse | cross / move through |
| vibrant | active / lively |

---

## Tier 3: Occasionally AI-tell (51-78)

| Word | Replace with |
|---|---|
| encompass | include / cover |
| endeavor (verb) | try |
| intricacy | complexity |
| harness | use / apply |
| leverage (as noun) | (usually wrong) |
| multifaceted | many-sided |
| remain (passive) | stay |
| shed light on | explain |
| pivotal moment | key point |
| overarching | main / broad |
| ever-evolving | (delete) |
| realm | field / area |
| paradigm (often) | method / approach |
| synergy | (delete) |
| dynamic | changing / active |
| comprehensive | complete / full |
| vital | important / key |
| indispensable | necessary |
| instrumental | (often wrong) |
| pivotal (overused) | key |
| enduring (overused) | lasting |
| fast-paced | (delete) |
| world-class | (delete) |
| renowned | well-known |
| noteworthy | notable / important |
| insightful | (delete) |
| thought-provoking | (delete) |
| cutting-edge | (delete) |

---

## Phrase-level AI-tell (bonus)

| Phrase | Replace with |
|---|---|
| "It is worth noting that" | (delete) |
| "It should be pointed out that" | (delete) |
| "It is important to note that" | (delete) |
| "It is interesting to note that" | (delete) |
| "It is widely recognized that" | (delete) |
| "It is generally accepted that" | (delete) |
| "In the realm of" | "In" |
| "In the context of" | (often delete) |
| "In the landscape of" | (delete) |
| "In the world of" | (delete) |
| "In today's fast-paced world" | (delete) |
| "In an ever-evolving landscape" | (delete) |
| "When it comes to" | (delete) |
| "At the end of the day" | (delete) |
| "Last but not least" | (delete) |
| "First and foremost" | (delete) |
| "Needless to say" | (delete) |
| "As a matter of fact" | (delete) |
| "In light of the fact that" | "because" |
| "Due to the fact that" | "because" |
| "Owing to the fact that" | "because" |
| "Despite the fact that" | "although" |
| "In spite of the fact that" | "although" |
| "A large number of" | "many" |
| "The majority of" | "most" |
| "In close proximity to" | "near" |
| "At this point in time" | "now" |
| "In the event that" | "if" |

---

## Chinese version (37 words, for Chinese-speaking authors)

| Chinese | Replace with |
|---|---|
| 深入探讨 | 探讨 / 研究 |
| 深入剖析 | 剖析 / 分析 |
| 层层递进 | (delete) |
| 环环相扣 | (delete) |
| 相辅相成 | 互补 |
| 不可或缺 | 必要 |
| 至关重要 | 重要 |
| 举足轻重 | 重要 |
| 与时俱进 | (delete) |
| 方兴未艾 | (delete) |
| 引人入胜 | (delete) |
| 细致入微 | 详细 |
| 鞭辟入里 | (delete) |
| 抽丝剥茧 | 分析 |
| 由表及里 | (delete) |
| 由浅入深 | (delete) |
| 由此可见 | 因此 / 所以 |
| 不言而喻 | (delete) |
| 毋庸置疑 | (delete) |
| 众所周知 | (delete) |
| 不可否认 | (delete) |
| 值得关注的是 | (delete) |
| 需要指出的是 | (delete) |
| 值得一提的是 | (delete) |
| 总的来说 | 总之 / 综上 |
| 综合来看 | 综上 |
| 总体而言 | 总体 |
| 在一定程度上 | 部分 |
| 在某种程度上 | 部分 |
| 在某种意义上 | (delete) |
| 具有重要意义 | 重要 |
| 具有显著优势 | 优势明显 |
| 具有广阔前景 | (delete) |
| 发挥重要作用 | 重要 |
| 提供有力支撑 | 支持 |
| 推动相关研究 | (delete) |
| 助力行业发展 | (delete) |

---

## Usage example

**Bad**:
> "Furthermore, our proposed method leverages a novel approach to delve into the problem. It is worth noting that our results underscore the pivotal importance of X."

**Good**:
> "Our method addresses X. Results in Section 4 show Y improves by 3.7% over the strongest baseline (Table 1)."

6 AI words removed, all replaced with concrete content.

---

## Statistics

- Tier 1: 20 words (must delete)
- Tier 2: 30 words (usually delete)
- Tier 3: 28 words (can delete)
- Phrases: 25
- Chinese: 37 words
- **Total: 140 marked items**

---

## Limitations

- Soft flag, not hard block
- Doesn't always apply across languages
- Domain has exceptions ("robust" is necessary in control theory)

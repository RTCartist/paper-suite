# Venue Rules: Cross-disciplinary (Economics / Statistics / Sociology)

**Based on 9 cross-disciplinary corpus papers: Card & Krueger (AER 1994) / Athey & Imbens (Annu Rev Econ 2019) / Rudin (Nat MI 2019) / DQN (Nature 2015) / ChemFM / OOD Survey / Prediction-Powered Inference / GPT-4 / Causal ML / Gemini**

## 0. Quantitative baseline (Cross-disciplinary)

| Metric | Mean |
|---|---|
| Page count (main text) | 49.1 |
| Abstract sentence mean | 23.0 words |
| Full-text sentence P90 | 42.9 words |
| Paragraph length | 413.5 words |
| Table count | 6.8 |
| Figure count | 5.9 |
| Opening word top | "Although" 0.78, "In this paper" 0.33, "This paper" 0.33 |

## 1. 3 schools of cross-disciplinary writing

### 1a. Economics school (AER, QJE, JPE)
- **Highly argumentative**, opening more "Although ... but ..."
- Must have **Institutional Background** section (institutional context)
- Reference 50+ papers,大量经典 literature
- Data display values "robustness": multi specification
- Corpus: Card & Krueger 1994

### 1b. Statistics school (Annu. Rev. Stat., JASA)
- Must have Theorem / Proposition block
- Simulation experiment + real data application
- Formula rigorous, numbered throughout
- Corpus: Athey & Imbens 2019

### 1c. ML + Social Science (Nat Mach Intell, PNAS, Nature Hum. Beh.)
- "Stop doing X" position-type article can also get in (Rudin 2019)
- Corpus: Rudin 2019

## 2. Economics school key paradigm

**Abstract 4-section** (≈ 150-250 words):
1. **Question**: "We ask whether ..."
2. **Context**: "The debate over X has been dominated by ..."
3. **Data + Method**: "Using the Y dataset, we exploit ..."
4. **Findings**: "We find that ..."

**"We find" economics marker**:
- "We find a positive effect of X on Y" (not "X improves Y")
- "We find no evidence that ..." (emphasize "no evidence" not "we didn't find")

**Identification Strategy** standalone section:
- "We exploit the variation in ..."
- "Our identification strategy relies on ..."
- "We address endogeneity concerns by ..."

## 3. Statistics school key paradigm

**Theorem / Lemma block required**:
- Theorem 1. Under assumptions (A1)-(A3), the estimator beta-hat is consistent...
- Proof. By the law of large numbers and assumption (A1)...

**Simulation Section**:
- Must have Monte Carlo simulation (truth known, observe estimator performance)
- Must have real data application
- Table must include standard error, t-stat, p-value

## 4. ML + Social Science (Rudin school)

**Position-type article**:
- Paragraph 1: "Machine learning models have been deployed in high-stakes decisions..."
- Paragraph 2: "Most work in X has focused on ..."
- Paragraph 3: "We argue that this is the wrong approach because ..."
- After: 3-4 example domains论证

## 5. Opening sentence library (9 papers stats, per paper)

- "Although ..." (0.78) ← economics/statistics school signature transition
- "In this paper, we ..." (0.33)
- "This paper ..." (0.33)
- "We propose ..." (0.22)
- "We present ..." (0.22)
- "In this work, we ..." (0.22)
- "Here we show ..." (0.00) ← same as Nature 0.08, rare
- "Here we present ..." (0.00)

**Comparison with CS / Nature schools**:

| Opening | CS | IEEE | Nature | Cross-disciplinary |
|---|---|---|---|---|
| "Although" | 0.65 | 0.50 | 0.15 | **0.78** ← highest |
| "We propose" | 0.20-0.50 | 0.71 | 0.31 | 0.22 |
| "We present" | 0.50-1.00 | 0.21 | 0.54 | 0.22 |

**Key finding**: Cross-disciplinary派 uses "Although" much higher than other groups, this is the "transition argumentation" tradition of economics/statistics.

## 6. Real corpus opening

| Paper | Opening |
|---|---|
| Card & Krueger 1994 | "On April 1, 1992, New Jersey's minimum wage rose from $4.25 to $5.05 per hour..." |
| Athey & Imbens 2019 | "We discuss the relevance of the recent machine learning (ML) literature for economics and econometrics..." |
| Rudin 2019 | "In the past decade, machine learning (ML) has rapidly moved from the academic realm into the mainstream..." |
| Prediction-Powered Inference | "Over the past decade, there has been rapid progress in the development of large-scale machine learning (ML) systems..." |
| Causal ML (Nat Med) | "Causal machine learning (ML) offers flexible, data-driven methods for predicting treatment outcomes..." |
| ChemFM | "Foundation models, first introduced in 2021, refer to large-scale pretrained models..." |

## 7. Cross-disciplinary pre-submission checklist

- [ ] Abstract is 1段 (not Nature's 5-section), 150-250 words
- [ ] Opening含 "Although ..." transition (economics school)
- [ ] "Institutional Background" section (economics school)
- [ ] "Identification Strategy" section (economics school)
- [ ] Theorem block (statistics school)
- [ ] Simulation + Real Data dual display (statistics school)
- [ ] Robustness / Placebo Tests standalone section
- [ ] 50+ References
- [ ] Don't write "we believe" (write "we find", "we estimate", "we show")

---

*Generated*

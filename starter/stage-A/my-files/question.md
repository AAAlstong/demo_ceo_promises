# Research question

Broad question (notes/idea.md): Do markets, and analysts in particular,
penalize CEOs who break promises, and does the penalty make CEOs promise less
and take fewer risks afterwards?

Scope (user): "penalty" = analysts, investors, and board dismissal.
"Fewer risks" = R&D and capital spending. Every version covers the whole chain:
broken promise → penalty → later promises and risk.

## Chosen version (user, 2026-12-20): Explanatory

Are CEOs who break specific promises penalized more than CEOs who keep them,
and do penalized CEOs then make fewer, vaguer promises and spend less on R&D
and capital?

## Three versions

| Type | Question |
|---|---|
| Descriptive | After a CEO breaks a specific promise, what happens to analyst forecasts, the stock price, the CEO's job, the CEO's later promises, and R&D and capital spending? |
| Explanatory | Are CEOs who break specific promises penalized more than CEOs who keep them, and do penalized CEOs then make fewer, vaguer promises and spend less on R&D and capital? |
| Causal | Does breaking a specific promise cause analysts, investors and boards to penalize the CEO, and does that penalty cause fewer, vaguer promises and less risk-taking? |

## Data each link needs

| Link | Measure | Source | Free? | How we know |
|---|---|---|---|---|
| Promise made | count, specificity 1–5, horizon, 2010–2022 | authors' database | free (MIT) | data/raw/; columns in logs/00_setup.log |
| Promise text | the words of the promise | not in the authors' database; they used Capital IQ call transcripts on WRDS | paid | logs/00_setup.log; paper p. 2028 |
| | free alternative: CEO quotes in earnings releases | SEC EDGAR filings | free | [CHECK coverage, stage E] |
| Promise broken | delivered / late / not delivered / unmeasurable | own coding of later filings | free | paper used GPT-5 web search, p. 2016 |
| Analyst penalty | forecast revisions, coverage | I/B/E/S | paid | paper p. 1994 |
| Investor penalty | stock return around the deadline | CRSP; no free source confirmed | paid | [CHECK free option] |
| Board penalty | involuntary dismissal, S&P 1500, 2000–2018 | Gentry et al. (2021), Zenodo | free | Zenodo record; [CHECK years after 2018] |
| Risk-taking | R&D / assets, capex / assets | SEC XBRL company facts API | free | SEC API page |
| Firm link | gvkey (authors) → CIK (SEC) | name match; Compustat link is paid | free | logs/00_setup.log: no CIK column |

| Version | Paid data needed | Runnable with free data only |
|---|---|---|
| Descriptive | I/B/E/S, CRSP for the analyst and price links | partly: broken promises, dismissal, later promises, R&D and capex |
| Explanatory | same | partly: same links, plus broken vs. kept comparison |
| Causal | same, plus a reason promises break that the CEO does not control | no |

## Rival explanations

Each predicts something the others in its half do not. Papers come later (stage B).

**Penalty: are broken promises penalized?**

| Explanation | Mechanism | Unique prediction |
|---|---|---|
| P1 Credibility | A broken promise shows the CEO cannot forecast or deliver | The penalty grows with the specificity of the broken promise |
| P2 Attribution | Audiences punish only failures they blame on the CEO | No penalty when industry peers also missed (shared shock) |
| P3 Already priced in | Analysts see the miss coming from earlier results | Forecasts fall before the deadline; no reaction at the deadline |

**Response: what does the CEO do next?**

| Explanation | Mechanism | Unique prediction |
|---|---|---|
| R1 Deterrence | The penalty teaches caution | Fewer, vaguer promises and lower R&D and capex, in proportion to the penalty; no change if unpenalized |
| R2 Repair | A shortfall prompts new promises to reset expectations (logic of the paper's H3, p. 1991) | **More** promises after a broken one |
| R3 Hedging | The CEO keeps the plans but words them loosely | Vaguer promises, same number, same R&D and capex, whether penalized or not |

Design threat for stage D: after a dismissal the new CEO makes the promises,
so changes may reflect turnover, not response.

## From the seed paper (journal page numbers)
- Specificity 1: 86% of promises unmeasurable; specificity 3–5: about 15% late, 6% not delivered (p. 2016).
- Each extra broken promise raises the odds of dismissal by about 22%, in a 20% subsample of CEOs (p. 2017).
- The paper models the CEO's choice, not how audiences receive promises (p. 2020).

# Research design (stage D)

Scope (user): the pilot that can be run now, with free data. No exogenous-shock
design for now, because it would change the topic. No analysis run in this stage.

## Chosen (user, 2026-12-20)
- **Main design: option 3 (paid extension)**: code broken promises in earnings-call
  transcripts (the authors' source), test the analyst and investor penalty as a
  mediator. Needs WRDS: Capital IQ transcripts, I/B/E/S, CRSP, Execucomp.
- **Pilot now: option 1 (all own coding, free)**: 10–15 firms, 8-K releases. It
  checks whether promise extraction and delivery coding work, and fills Panel A
  of Table 1. It does not test H1–H4.

## 1. Hypotheses (from theory.md)

| | After a CEO breaks a specific promise, within 3 years... | Main theory | Rivals |
|---|---|---|---|
| H1 | the CEO makes more promises | + | signaling unclear; career concerns + possible |
| H2 | the later promises are more specific (supplement: clearer horizons) | + | both + |
| H3 | H1 and H2 are larger when the broken promise was more specific | + | career concerns: larger shift to safe promises |
| H4 | the later promises are not delivered more often | 0 | both + |

Moderator that separates the rivals: CEO tenure (career concerns: stronger early).
Mediator, design-only: analyst and investor penalty (paid data).

## 2. Key constraint

The authors' database has no promise text, so its promises cannot be checked
for delivery. Broken promises and delivery (H4) must come from our own coding
of text. The free text is the SEC 8-K earnings release (exhibit 99.1), which
quotes the CEO. The authors' promises come from earnings calls, a different
channel.

## 3. Measures

| Concept | Variable | Source | Free? |
|---|---|---|---|
| Promise | CEO statement committing to a future outcome; quote, date, deadline | own coding of 8-K ex. 99.1, adapting the authors' prompt (data/raw/authors_repo) | free |
| Broken promise | status after the deadline: delivered / late / not delivered / unmeasurable, with an evidence quote | own coding of later 8-K releases | free |
| Specificity (H3 moderator) | 1–5, authors' scale | own coding; authors' database for the call channel | free |
| A count | promises per CEO-year | own coding (option 1) or authors' database (option 2) | free |
| B specificity | mean specificity; share rated 4–5 | same | free |
| C horizon clarity | share with unclear horizon; mean horizon in months | same | free |
| D delivery | share of later promises delivered by their deadline | own coding | free |
| Departure, dismissal | CEO left office; involuntary dismissal (codes 3–4) | Gentry et al. open database, 1992–2023, CC BY 4.0, joins on gvkey (logs/04_dismissal_data.log) | free |
| Tenure (moderator) | years as CEO | not in the dismissal data (it records departures); proxy: years since the previous CEO left, or first year in the authors' database (cut at 2010) | free, partial |
| Earnings miss (control) | actual vs. analyst consensus | I/B/E/S | paid |
| | free proxy: EPS below the same quarter last year | SEC XBRL company facts | free [CHECK fit] |
| Prior performance (matching) | ROA, sales growth | SEC XBRL company facts | free |
| | stock return | CRSP; no free source confirmed | paid [CHECK] |
| Overconfidence (control) | options-based (Hribar & Yang, 2015) | Execucomp | paid |
| | free alternative: CEO's own stock trades, Form 4 | SEC EDGAR | free [CHECK feasibility] |
| Firm guidance practice | release includes earnings guidance (yes/no) | own coding of 8-K | free |
| Breach visibility | a later release acknowledges the missed promise | own coding of 8-K | free |
| Penalty (mediator) | analyst forecast revisions; abnormal return at the deadline | I/B/E/S; CRSP | paid |
| Firm link | gvkey → CIK | name match with SEC company list; the dismissal data's 8-K links carry the CIK for firms with a turnover | free |

## 4. Design options (the choice is the user's)

| | Option 1 · All own coding | Option 2 · Hybrid | Option 3 · Paid extension |
|---|---|---|---|
| Idea | Extract every CEO promise from 8-K releases; code status; build A–D from the same coded data | Broken promises and D from own coding of 8-Ks; A–C from the authors' database (calls) | Code broken promises in call transcripts (the authors' source); add the penalty mediator |
| Comparison | same CEO before vs. after the first broken promise; CEOs whose promises of equal specificity were delivered | same | same, plus analyst and price reaction at the deadline |
| Data | 8-K (free); dismissal data (free) | 8-K, authors' database, dismissal data (free); gvkey → CIK match | Capital IQ transcripts, I/B/E/S, CRSP, Execucomp (paid) |
| Claim it supports | pilot: **descriptive**; at scale: **correlational** | **correlational** | **correlational**, with a tested mediator; not causal without exogenous variation |
| Strength | one channel for cause and outcome | A–C for all CEOs at scale | closest to the full question |
| Weakness | releases may hold few promises [CHECK in stage E]; heavy coding | cause (releases) and outcome (calls) come from different channels | needs WRDS |

## 5. Empirical model (added 2026-12-21; design only, nothing estimated)

Unit: CEO-year (user). Estimator: stacked event study (user); no other
estimator, because this is a demo.

**Event.** A CEO's promise with specificity ≥ 3 reaches its deadline and is
broken (delivered late or not delivered). Event year t = 0 is the fiscal year
of the deadline. A CEO enters at most once per event; later breaches inside
the window are flagged and dropped in a robustness check.

**Stacks.** For each event e: the treated CEO, plus control CEOs who in the
same year had a promise of the **same specificity** reach its deadline and
**delivered** it. Window t = −3 … +3. Each stack keeps only these CEOs, so a
CEO who already broke a promise never serves as a control.

**Equations** (i = CEO, y = year, e = stack):

- H1 count: `E[Promises_iye] = exp(β1·Treated_ie × Post_ye + X_iy'γ + α_ie + δ_ye)`,
  estimated by Poisson pseudo-maximum likelihood. Expected β1 > 0.
- H2 specificity: `Spec_iye = β2·Treated_ie × Post_ye + X_iy'γ + α_ie + δ_ye + ε`
  (mean specificity; share rated 4–5 as an alternative; share with unclear
  horizon as the supplement). Expected β2 > 0.
- H3 moderator: add `β3·Treated_ie × Post_ye × SpecBroken_e` (specificity of
  the broken promise, 3–5). Expected β3 > 0 for both H1 and H2.
- H4 delivery, promise level (j = promise made by CEO i in year y):
  `Delivered_jiye = β4·Treated_ie × Post_ye + X_iy'γ + α_ie + δ_ye + ε`
  (linear probability). Expected: β4 inside ±5 percentage points, shown by
  two one-sided tests (TOST) at 5%. The bound is provisional [CHECK with a
  power analysis]; ±5 pp is about one more delivered promise in twenty.

**Event-time plot.** Replace `Post` with dummies for t = −3, −2, 0, 1, 2, 3
(t = −1 omitted) to show pre-trends and the year-by-year path; this also
answers critique S6 (dip then rebound).

**Terms.** α_ie = CEO × stack fixed effects; δ_ye = year × stack fixed effects;
X_iy = earnings miss (I/B/E/S), ROA, sales growth, log assets, CEO tenure,
number of open promises. Standard errors clustered by firm.

**Selection step.** Logit: departure within 3 years on Treated_ie with the
same controls. Main results reported for all CEOs and for CEOs who stay
through t = +3.

| Hypothesis | Coefficient | Expected | Refuted if |
|---|---|---|---|
| H1 more promises | β1 | > 0 | β1 ≤ 0 |
| H2 more specific | β2 | > 0 | β2 ≤ 0 |
| H3 larger for specific breaches | β3 | > 0 | β3 ≤ 0 |
| H4 delivery does not rise | β4 | within ±5 pp | β4 above +5 pp (TOST fails on the upper side) |

Data: option 3 (paid) for the full model. The pilot cannot estimate it
(promises coded only from 2015–2019; 19 broken promises).

## 6. Threats and fixes (critiques marked "stage D" in theory.md)

| Critique | Fix in this design | Status |
|---|---|---|
| S3, C2 · Only CEOs who stay are observed | Departure within 3 years as a first outcome (dismissal data); report H1–H4 with and without leavers | fixed |
| S5, C3 · CEO type (overconfidence) or routine replacement of expired promises | CEO fixed effects; the CEO's own trend before the breach; compare with delivered promises of the same specificity; control for open promises; overconfidence proxy | fixed; proxy [CHECK] |
| C4 · The setback, not the breach, drives the change | Match on ROA and sales growth before the deadline; compare broken vs. delivered at equal performance; earnings-miss control | fixed; free miss proxy [CHECK] |
| S4, C5 · CEO's or firm's credibility? | Attribute promises to the CEO as speaker; control for firm guidance practice; check successors after a CEO change | fixed; analyst coverage needs paid data |
| S6 · Mechanism unobserved; 3-year total hides the time path | Year 1, 2, 3 separately; time paths stated in advance (impression management: rise from year 1; reporting reputation: dip then rebound); "consistent with", not "shown"; breach visibility coded | partly open (penalty needs paid data) |
| C6 · No moderator for career concerns; nulls uninformative | Tenure moderator (partial proxy); H4 tested with an equivalence test and a stated minimum effect | fixed; tenure proxy is partial |

## 7. Sample and timing

- Window: promise deadlines by 2019-12-31, follow-up to 2022-12-31 (end of the
  authors' database).
- Authors' database (call channel), counted by `code/05_count_candidates.py`
  (logs/05_candidate_counts.log): 19,866 promises with specificity ≥ 3, a
  numeric horizon and a deadline by 2019, from 2,355 CEOs. At the seed paper's
  rates for specificity 3–5 (about 15% late, 6% not delivered, p. 2016), about
  **4,200 broken promises** could exist. They cannot be coded without the
  call text (paid).
- Pilot (8-K channel): 10–15 firms chosen from the authors' database for many
  specificity 4–5 promises; their earnings releases 2015–2022 (promises made
  2015–2019, follow-up to 2022). The number of promises per release is
  unknown [CHECK in stage E], so the pilot can describe, not test.
- H4 timing: later promises need their own deadlines by 2022 to be checked.

## 8. Table 1

Pilot result (stage F): Panel A filled in `output/tables/table1.csv`; Panel B
left empty, reason in `logs/11_promises.log`. Below is the template.

**Panel A · Promise status by specificity (pilot, 8-K channel)**

| Specificity | Promises | Delivered | Late | Not delivered | Unmeasurable | Broken share |
|---|---|---|---|---|---|---|
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| All | | | | | | |

**Panel B · CEO outcomes before and after (3 years)**

| Group | CEOs | A count (before → after) | B specificity | C unclear horizon share | D delivery |
|---|---|---|---|---|---|
| Broke a specific promise | | | | | |
| Kept promises of equal specificity | | | | | |

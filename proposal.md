# What do CEOs do after they break a promise? A working-paper plan

Working title [CHECK: title wording is the user's open question in writing_plan.md §1 — keep the penalty and R&D wording of question.md, or the narrower wording of theory.md?]

Draft written by an AI agent from the project files, for review (Exercise 4).
Sources follow each number in square brackets. Literature is cited only from
lit/papers.md and the seed paper. [CHECK] marks a question the author has not
yet answered or a fact still to verify.

---

## 1. Question

We start from a broad question: do markets, and securities analysts in
particular, penalize CEOs who break their promises, and does that penalty
make CEOs promise less and take fewer risks afterwards [notes/idea.md]. The
question builds on Majzoubi et al. (2026), who show that CEO promises are
strategic communication tools: promises shape audiences' expectations but cost
the CEO flexibility. That study models the CEO's choice to promise and, by its
own account, says little about how audiences receive promises (Majzoubi et al.,
2026, p. 2020).

We narrow the question to its explanatory form: are CEOs who break specific
promises different, in what they promise next, from CEOs whose equally specific
promises were kept? Two parts of the original question are set aside. First,
the penalty by analysts and investors is part of our argument, but we cannot
observe it with free data; it enters the plan as a mediator to be tested when
paid data become available. <!-- W1 --> Second, the "fewer risks" half (R&D and
capital spending) is left for a later extension, because the theory we develop
makes predictions about promises, not about investment. <!-- W2 -->

Why this matters for strategy research, beyond accounting: [CHECK: one sentence
the author still has to write, writing_plan.md §1.]

## 2. Literature and gap

**Promises.** Research on executive communication shows that how executives
speak shapes how audiences react. Concrete language goes with more positive
investor reactions (Pan et al., 2017), simple and unscripted speech brings
investors' opinions closer (Guo et al., 2020), and incumbents turn vague when
entry threats rise (Guo et al., 2017). Investors reward CEO strategy
presentations rather than treating them as cheap talk (Whittington et al.,
2016). CEO traits shape forecasts: overconfident CEOs forecast more often and
more precisely (Hribar & Yang, 2015), while career-concerned CEOs guide more
conservatively (Pae et al., 2015). What this work rarely follows is whether a
statement later comes true. The one study we found that tracks delivery does so
for sustainability commitments, through interviews (Crilly et al., 2015).

**Reactions.** A record of accurate forecasts makes investors and analysts
respond more to new forecasts (Hutton & Stocken, 2021; Kala et al., 2024), and
analysts revise more on tone when the CEO has a record of fulfilling
commitments (So et al., 2026). When expectations are violated, evaluations turn
harsher, for example after a firm had claimed virtue (Zachary et al., 2021), and
investors shift which signals they rely on (Gomulya & Mishina, 2016). Boards
dismiss CEOs after poor results, even results outside the CEO's control (Jenter
& Kanaan, 2015), and when analysts blame the CEO's strategy (Park et al., 2021).
The seed paper links broken promises to dismissal in a 20% subsample of CEOs
(Majzoubi et al., 2026, p. 2016) [logs/01_question_check.log]. For promises
beyond earnings, evidence is thin: missed emissions targets drew no significant
market or media reaction (Jiang et al., 2025).

**Afterwards.** After missing expectations, firms abandon or withdraw earnings
guidance (Park & Patterson, 2021; Marshall & Skinner, 2022). Yet leaders give
more precise forecasts after material setbacks (Hayward & Fitza, 2016), and the
seed paper finds more promises after missed analysts' earnings expectations
(Majzoubi et al., 2026, p. 1991).

**Gap.** These studies point in different directions, and none follows the same
CEO from a broken promise to the promises that come next. We do not know
whether CEOs then promise less, promise more vaguely, or promise more to repair
their image (our main gap), and whether the response is larger when the broken
promise was specific (our moderator). Whether analysts and investors penalize
broken non-earnings promises, and whether a penalty reduces R&D and capital
spending, are kept as extensions.

Three papers argue against what we expect: Jiang et al. (2025) find no penalty
for missed targets; Hayward & Fitza (2016) find more precision, not vagueness,
after setbacks; Marshall & Skinner (2022) find that an open retreat from
guidance costs credibility at first but restores it later.

How we place our study against the closest three papers (Hayward & Fitza, 2016;
Marshall & Skinner, 2022; Park & Patterson, 2021): [CHECK: one paragraph the
author still has to write, writing_plan.md §2.] All citations come from a
list of 28 papers found through OpenAlex and checked by script
[logs/02_lit_check.log]; whether that list is broad enough for peer readers is
open [CHECK].

## 3. Theory and hypotheses

**Background tension.** The seed paper names two motives behind promises. The
expectations motive pushes a CEO to promise in order to shape what audiences
expect; the flexibility motive pushes the CEO to promise less, or more vaguely,
to keep room to change course (Majzoubi et al., 2026). A broken promise
strengthens both at once. Which one wins is the question our theory addresses.

**Main theory: impression management.** A broken promise damages the
impression that the CEO is competent and in control. We argue that CEOs repair
that impression with what they can shape fastest, their words: new and more
precise commitments. This follows the finding that leaders give more precise
forecasts after setbacks (Hayward & Fitza, 2016), and the view that CEO
presentations work as impression management rather than cheap talk
(Whittington et al., 2016).

**Rival theories.** Under career concerns, a CEO whose ability is in doubt
rebuilds a record by making safe, easy-to-keep promises, as career-concerned
CEOs guide conservatively (Pae et al., 2015); the count of promises may rise,
but their ambition falls. Under signaling and screening, an able CEO separates
from a less able one by making costlier, more precise promises and then
delivering them, while a less able CEO turns vague (Gomulya & Mishina, 2016,
describe the receiving side of this logic).

**Hypotheses.** We compare the same CEO before and after a broken promise with
CEOs whose comparable promises were delivered, over three years after the
deadline, the window used in the seed paper [theory.md].

- **H1.** CEOs who broke a specific promise make more promises in the following
  three years.
- **H2.** Their later promises are more specific (supplement: clearer horizons).
- **H3.** The rise in H1 and H2 is larger when the broken promise was more
  specific, because a specific breach is more visible.
- **H4.** Their later promises are not delivered more often than before the
  breach.

H4 is what separates impression management from both rivals: if the new
precision were a costlier commitment, delivery should rise. [CHECK: the
argument for why image repair yields precision without better delivery, beyond
"for show", is the author's open question, writing_plan.md §3.]

**Only the main theory predicts this combination.**

| Theory | Promise count | Specificity | Delivery | Stronger early in tenure? |
|---|---|---|---|---|
| Impression management | + | + | no rise | no |
| Signaling | unclear | + (able CEOs) | + | no |
| Career concerns | + possible | + but safe | + | yes |
| Cheap talk (null) | 0 | 0 | 0 | no |

CEO tenure separates the two rivals. [CHECK: whether tenure becomes a fifth
hypothesis or stays a test that separates rivals, writing_plan.md §3.]

**Scope.** The argument covers CEOs who stay in office after the breach; a
dismissed CEO cannot respond. The sample is the authors' database of S&P 1500
firms, 2010–2022 [theory.md]. [CHECK: whether scope belongs here or in Data,
writing_plan.md §3.]

## 4. Data

The seed paper's authors released their promise database under the MIT
licence: 74,017 promises by 3,307 CEOs at 1,661 firms, with a specificity score
from 1 to 5 and a horizon for each promise [logs/05_candidate_counts.log]. It
holds no promise text and no SEC identifier [logs/00_setup.log]. Without the
text, a promise cannot be checked for delivery, so broken promises must come
from our own coding of text.

| Need | Source | Access |
|---|---|---|
| Promises (call channel), specificity, horizon | Authors' database | free |
| Promise text, call channel | Capital IQ transcripts (WRDS) | paid |
| Promise text, release channel | SEC 8-K earnings releases (exhibit 99.1) [plan.md] | free |
| Analyst penalty, earnings miss | I/B/E/S | paid |
| Investor penalty, stock return | CRSP | paid |
| Overconfidence, tenure | Execucomp | paid |
| Departure and dismissal | Open CEO dismissal database (Zenodo 17725939, CC BY 4.0) [logs/04_dismissal_data.log] | free |
| Firm identifiers | gvkey to CIK by name match and dismissal filings | free |

The dismissal database has 9,038 rows and covers 1992–2023
[logs/04_dismissal_data.log]; an earlier project file gives 2000–2018, which
we treat as an error to fix. <!-- W10 --> Matching the authors' firms to SEC
identifiers by two independent methods gives 705 certain matches, 801
uncertain and 155 with none [logs/06_cik_match.log].

**Size of the main sample.** In the call channel, 19,866 promises have
specificity of at least 3, a numeric horizon and a deadline by 2019, from 2,355
CEOs [logs/05_candidate_counts.log]. Applying the seed paper's rates of 15%
late and 6% not delivered for specific promises (Majzoubi et al., 2026, p.
2016) [logs/01_question_check.log], we estimate about 4,172 broken promises
[logs/05_candidate_counts.log]. This is an estimate from published rates, not
a count; the broken promises cannot be identified without the call text.
<!-- W11 --> [CHECK: wording of the estimate, writing_plan.md §4.]

The full design needs paid data for the transcripts and for the controls from
I/B/E/S, CRSP and Execucomp. Free proxies exist for some of them (an earnings
decline against the same quarter last year, the CEO's own stock trades in Form
4 filings), but none has been checked yet. <!-- W8 --> [CHECK: list of free
proxies, writing_plan.md §4.]

## 5. Method

**Event.** A promise with specificity of at least 3 reaches its deadline and is
broken: delivered late or not delivered. Year t = 0 is the fiscal year of the
deadline [plan.md].

**Stacks.** For each event we build a stack: the treated CEO, plus control CEOs
who in the same year had a promise of the same specificity reach its deadline
and delivered it. Each stack spans t = −3 to +3. A CEO who has already broken a
promise never serves as a control. The unit is the CEO-year. [CHECK: why a
stacked event study rather than a two-way fixed-effects model, in two
sentences, writing_plan.md §5.]

**Equations** (i = CEO, y = year, e = stack):

- H1: `E[Promises_iye] = exp(β1·Treated_ie × Post_ye + X_iy'γ + α_ie + δ_ye)`,
  estimated by Poisson pseudo-maximum likelihood; expected β1 > 0.
- H2: `Spec_iye = β2·Treated_ie × Post_ye + X_iy'γ + α_ie + δ_ye + ε`, with mean
  specificity (alternatives: share rated 4–5; share with an unclear horizon);
  expected β2 > 0.
- H3: add `β3·Treated_ie × Post_ye × SpecBroken_e`, the specificity of the broken
  promise; expected β3 > 0.
- H4, at the promise level: `Delivered_jiye = β4·Treated_ie × Post_ye + X_iy'γ +
  α_ie + δ_ye + ε` (linear probability). H4 is supported only if β4 lies within
  ±5 percentage points, shown by two one-sided tests [plan.md]. A
  non-significant estimate alone would not support it. <!-- W7 --> [CHECK: what
  justifies ±5 percentage points before a power analysis, writing_plan.md §5.]

α_ie are CEO-by-stack fixed effects and δ_ye year-by-stack fixed effects.
Controls X_iy are an earnings miss, ROA, sales growth, log assets, CEO tenure
and the number of open promises. Standard errors are clustered by firm.
[CHECK: what to say if only the free earnings-miss proxy is available,
writing_plan.md §5.]

**Event-time plot.** Replacing Post with dummies for each year from t = −3 to
+3 (t = −1 omitted) shows pre-trends and the year-by-year path. This matters
because a three-year total could hide a dip followed by a rebound, the pattern
reported for forecast withdrawals (Marshall & Skinner, 2022).

**Threats.** We list each threat and the planned answer.

- *Selection.* Only CEOs who stay can respond. A logit for departure within
  three years comes first, and H1–H4 are reported with and without leavers.
- *CEO type.* Overconfidence (Hribar & Yang, 2015) could produce more and more
  precise promises without any repair motive. CEO fixed effects, the CEO's own
  pre-breach trend, comparison with delivered promises of equal specificity and
  a control for open promises address this; an overconfidence measure needs
  Execucomp.
- *Setback, not breach.* Breaches follow poor results. Matching on ROA and
  sales growth before the deadline and controlling for earnings misses separate
  the breach from the setback.
- *CEO or firm.* Promises pass through firm disclosure policy (Park &
  Patterson, 2021). We attribute promises to the CEO as speaker, control for the
  firm's guidance practice and check successors after a CEO change.
- *Tenure as the rival test.* Without Execucomp, tenure is only a partial proxy
  (years since the previous CEO left, or the first year in the authors'
  database), so the test that separates signaling from career concerns is weak
  until tenure data are available. <!-- W9 -->

**What the design can claim.** There is no exogenous variation in which
promises break. Results will therefore be read as associations: CEOs who broke
a promise were followed by more, or fewer, promises, in a pattern consistent
with one theory or another. The mechanism is argued, not shown. <!-- W12 -->

## 6. Pilot result

The pilot asks a narrower question: can promises and their delivery be coded
from free text? It does not test any hypothesis.

We chose 15 firms from the authors' database with many highly specific
promises, at most two per industry [logs/07_select_firms.log], and downloaded
their 8-K earnings releases from 2015 to 2022: 489 releases, of which 439 (90%)
quote the CEO [logs/08_edgar_download.log]. Promises are coded from releases
made in 2015–2019 and checked for delivery in all later releases to 2022.

AI coders, using an adapted version of the authors' promise definition and
specificity scale, flagged 248 candidate statements, of which 179 are promises,
49 of them financial guidance [logs/11_promises.log]. Every quoted promise and
every evidence quote was found word for word in the source release by script
(248/248) [logs/11_promises.log].

**Table 1, Panel A. Promise status by specificity (pilot, 8-K channel)**

| Specificity | Promises | Delivered on time | Late | Not delivered | Delivered, no deadline | No evidence | Unmeasurable | Broken share |
|---|---|---|---|---|---|---|---|---|
| 1–2 | 61 | 0 | 0 | 0 | 12 | 1 | 48 | — |
| 3 | 68 | 31 | 0 | 9 | 14 | 11 | 3 | 22% |
| 4 | 33 | 16 | 2 | 3 | 1 | 11 | 0 | 24% |
| 5 | 17 | 9 | 0 | 5 | 0 | 3 | 0 | 36% |
| All | 179 | 56 | 2 | 17 | 27 | 26 | 51 | 25% |

Source: [output/tables/table1.csv]. Broken share = (late + not delivered) /
(delivered on time + late + not delivered); promises delivered without a
deadline and promises with no evidence are left out of the denominator.
[CHECK: whether the author keeps this note in the final table,
writing_plan.md §6.]

The broken share rises with specificity in this small sample. The pilot's
channel (press releases) differs from the seed paper's (earnings calls), and
the denominators differ, so these shares cannot be set against the seed
paper's rates without a caveat. <!-- W6 --> [CHECK: whether to compare with
the seed paper at all, writing_plan.md §6.]

**What the pilot cannot show.** Panel B of Table 1, which would compare CEOs
before and after a breach, is empty: promises were coded only from 2015–2019
releases, and with 19 broken promises across 15 firms a comparison by CEO would
not be meaningful [logs/11_promises.log]. The pilot fills Panel A only and
tests no hypothesis. <!-- W3 -->

Two limits on the coding itself remain. The author's hand check of a random
sample of ten coded promises has not yet been done, so the accuracy of the AI
coding is unknown. <!-- W4 --> And coders disagreed across runs on the same
statement: a Starbucks promise to return U.S. comparable sales growth to 5% or
more was coded as not delivered in one run and delivered in the next
[decisions.md]; LLM coding is not fully replicable. <!-- W5 --> [CHECK: what
"the coding works" can mean before the hand check, writing_plan.md §6.]

## 7. Plan and timeline

The main design depends on paid data, so access comes first. Months are
suggested and still to be confirmed [CHECK].

| Milestone | What it unlocks | Month |
|---|---|---|
| M1 WRDS access (Capital IQ transcripts, I/B/E/S, CRSP, Execucomp) | the main design and its controls | 1–2 |
| M2 Finish the pilot: hand check, agreement rate, revised coding prompt | a validated coding procedure | 1 |
| M3 Power analysis for the H4 bound | a justified equivalence bound | 2 |
| M4 Code broken promises in call transcripts at scale | the event sample | 3–5 |
| M5 Build the CEO-year panel; estimate H1–H4 and the event-time plot | results | 6–7 |
| M6 Working paper draft | — | 8 |

Open: whether WRDS access is realistic through the author's institution and
how long it takes [CHECK]; whether LLM coding of up to 19,866 call promises
[logs/05_candidate_counts.log] is affordable, and who hand-checks a sample [CHECK].

## 8. Risks

| Risk | Fallback |
|---|---|
| No WRDS access | Code 8-K releases at a larger scale, or combine our coding of breaches with the authors' call-based counts, stating the channel mismatch |
| Too few broken promises per CEO | Pool across firms; report power |
| LLM coding not replicable | Fixed prompt, repeated runs, a hand-checked sample and an agreement rate |
| Only CEOs who stay can respond | Departure step; results with and without leavers |
| A null H4 is uninformative | Equivalence test with a stated bound |

Which of these would change the question rather than the design is open
[CHECK].

## 9. AI-use disclosure

An AI agent (Claude Code) did much of the search, coding and checking under
the author's direction; the author made every decision, and the decision log
records who decided each item [decisions.md].

- **Literature.** AI sub-agents searched OpenAlex. A script confirmed that
  every DOI exists and its title matches (28/28) [logs/02_lit_check.log].
  Summaries were written from abstracts only.
- **Theory and question.** Theory names were found in their key papers by
  script (19/19) [logs/03_theory_check.log]; facts cited from the seed paper
  were found on the stated pages (9/9) [logs/01_question_check.log].
- **Measurement.** AI sub-agents extracted promises and coded their status
  with an adapted version of the authors' prompt; every quote was verified word
  for word by script [logs/11_promises.log].
- **Errors caught.** The log lists AI errors found and fixed, among them rival
  predictions first written as straw men, quotes cut at line breaks, failed
  name matches, and a missing empirical model that the author noticed
  [decisions.md].
- **This draft.** Written by the AI agent from the project files for the
  author's review; the author will write the final text.

[CHECK: how much of the error list belongs in the paper rather than an
appendix; whether the target outlet has an AI-use policy, writing_plan.md §9.]

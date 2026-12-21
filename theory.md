# Theory (stage C)

## Open items from lit/gap.md, settled
1. **The penalty link stays** as a mediator: broken promise → penalty by
   analysts and investors → CEO's later promises and risk. It needs paid data
   (I/B/E/S, CRSP) and is design-only for now; the free-data test is the
   direct path, broken promise → response. (user)
2. **Difference from the seed paper's H3**: H3's trigger is missing analysts'
   earnings expectations; ours is breaking the CEO's own promise. Earnings
   misses become a control in stage D. (user approved)

Closest papers (user confirmed): Hayward & Fitza (2016), Marshall & Skinner
(2022), Park & Patterson (2021).

## Candidate theories

Every theory name is found in its key paper by script
(`code/03_check_theory_sources.py`, 19/19, `logs/03_theory_check.log`).
Predictions are our reading, to be argued in part 2.

| Theory | Home field | Level | Key paper | Fit with units (CEO, firm) | After a broken promise, the CEO's promises are... | Role of a specific broken promise (G2) |
|---|---|---|---|---|---|---|
| Expectations vs. flexibility | Strategy | CEO | Seed paper | fits | two forces: fewer and vaguer to keep flexibility, or more to rebuild expectations | flexibility motive stronger → vaguer |
| Impression management | Org. theory, strategy | CEO, firm | Hayward & Fitza 2016; Whittington et al. 2016 | fits | **more** and **more precise** (repair the image) | stronger repair |
| Expectancy violations | Communication, used in management | the audience's perception | Zachary et al. 2021; Zyung 2025 | **mismatch**: explains the audience, not the CEO's choice; needs a link "CEO anticipates the reaction" | fewer, vaguer (lower expectations) | larger violation → larger retreat |
| Signaling and screening | Economics, used in strategy | firm (sender), audience | Gomulya & Mishina 2016 | partial: firm level | fewer (promises lose value as signals) | audiences reweight more |
| Career concerns | Accounting, finance | CEO | Pae et al. 2015; Baginski et al. 2017 | fits | fewer, vaguer, more conservative (protect how ability is judged) | stronger for career-concerned CEOs |
| Reporting reputation | Accounting | firm, manager | Marshall & Skinner 2022; Hutton & Stocken 2021 | partial: firm's record | fewer now, back later (open retreat rebuilds credibility) | — |
| Threat rigidity | Org. theory | organization | Shi et al. 2017 | partial: firm level | fewer; lower R&D and capex | — |
| Behavioral theory of the firm | Org. theory | firm | Ref et al. 2024; Xu et al. 2018 | partial: firm level; a broken promise read as a shortfall | R&D and capex **up** (search), possibly inverted U | — |
| Cheap talk (null) | Economics | firm | Whittington et al. 2016 (argues against it) | — | no change (promises carry no cost) | none |

Better as moderators than as the main theory:
- Upper echelons (Gamache & McNamara 2018): CEO traits change the response.
- Resource dependence (Park & Patterson 2021): dependence on analyst coverage changes it.
- Attribution (Park et al. 2021): blame placed on the CEO changes the penalty.

## Choices (user, 2026-12-20)
- Background: expectations vs. flexibility (seed paper).
- Main theory: impression management.
- Rival theories: signaling and screening; career concerns.
- Time window: 3 years after the broken promise (matches the seed paper's 3-year window).
- Outcomes: A promise count, B promise specificity (main); C horizon clarity
  (supplement); D delivery of the later promises (added after review, to
  separate the theories). R&D and capex dropped from the hypotheses. (user)

## Causal chain

```
CEO breaks a          image of competence     [penalty by analysts   CEO's later promises
specific promise  →   and control damaged  →   and investors]     →  in the next 3 years:
(own coding)                                   design-only, paid     count (A), specificity (B),
                                                                     horizon clarity (C)
                         ↑ larger when the broken promise was more specific (G2)
```

Background tension (seed paper): a broken promise raises both motives the
seed paper names. The **expectations motive** pushes the CEO to promise more
to rebuild expectations; the **flexibility motive** pushes the CEO to promise
less and more vaguely. Impression management says the first wins; career
concerns and signaling say the second wins.

Mechanism (impression management): a broken promise damages the impression
that the CEO is competent and in control. CEOs repair it with what they can
shape fastest, their words: new and more precise commitments, as leaders give
more precise forecasts after setbacks (Hayward & Fitza, 2016). Rivals (revised after review):
career-concerned CEOs rebuild a record by making safe, easy-to-keep promises,
as they guide conservatively (Pae et al., 2015), so count may rise but ambition
falls; under signaling, a CEO who is truly able separates by making costlier,
more precise promises and then delivers them, while a less able CEO turns vague.
Gomulya & Mishina (2016) describe the audience side and belong to the penalty link.

## Hypotheses

Comparison: the same CEO before vs. after a broken promise, against CEOs whose
comparable promises were delivered. Window: 3 years after the deadline.

| | Hypothesis | Sign | Refuted if | Rival prediction |
|---|---|---|---|---|
| H1 | CEOs who broke a specific promise make **more** promises in the next 3 years, because new commitments repair the damaged image. | + | count falls or does not change | signaling: unclear; career concerns: + possible (more, safer promises) — revised after review |
| H2 | Their later promises are **more specific** (and, as a supplement, have clearer horizons), because precision signals renewed control. | + | specificity falls or does not change | signaling: + for high-type CEOs; career concerns: + but less ambitious — revised after review |
| H3 | The rise in H1 and H2 is **larger when the broken promise was more specific**, because a specific breach is more visible and damages the image more. | + (interaction) | no difference, or smaller for specific breaches | career concerns: larger shift to safe promises — revised after review |

| H4 | The later promises are **not delivered more often** than the CEO's promises before the breach, because the new precision is for show, not a costlier commitment. | 0 (no rise) | the delivery rate rises (supports signaling or career concerns) | signaling, career concerns: + |

H4 predicts no change, so stage D needs an equivalence test with a minimum
effect size; a non-significant result alone is not support.

Design-only (paid data): the analyst and investor penalty mediates H1–H4.

## Prediction pattern: only the main theory predicts this combination

| Theory | A count | B specificity | D delivery | Stronger early in tenure? |
|---|---|---|---|---|
| **Impression management** | **+** | **+** | **no rise** | no |
| Signaling | unclear | + (able CEOs) | + | no |
| Career concerns | + possible | + but safe | + | **yes** |
| Cheap talk (null) | 0 | 0 | 0 | no |

Delivery (D) separates impression management from both rivals; the tenure
moderator separates signaling from career concerns.

## Contribution
1. Moves the seed paper's question from making promises to what follows a
   broken one, for the same CEO.
2. Tests which of the seed paper's two motives wins after a breach, with
   rival theories that predict opposite signs.
3. Adds promise specificity as the condition under which broken promises matter.

Scope conditions: CEOs who stay in office after the breach (a dismissed CEO
cannot respond); S&P 1500 firms, 2010–2022, as in the authors' database.

## Critiques and answers

Two sub-agent reviewers, one from each rival camp; neither saw the other's
critique. S = signaling reviewer, C = career-concerns reviewer.

| # | Critique | Answer | Status |
|---|---|---|---|
| S1, C1 | Our rival predictions were straw men. Gomulya & Mishina (2016) study receivers, not senders; Pae et al. (2015) find conservative guidance, not less guidance. | Accepted; AI error. Rival predictions restated above: signaling → more precise promises from able CEOs; career concerns → more but safer promises. | answered |
| S2, C1 | After the fix, count (A) and specificity (B) no longer separate the theories: all three can predict "more" or "more precise". | Accepted. Separating them needs a third outcome: whether the new promises are **delivered** (impression management: precision without delivery; signaling: both) or how **ambitious** they are (career concerns: safe). Both need our own text coding. Note: the reviewer said the authors' database codes delivery; it does not (9 columns, logs/00_setup.log). | answered: user added D, delivery (H4) |
| S3, C2 | Keeping only CEOs who stay in office selects able or entrenched CEOs; results may come from selection, not repair. | Accepted. Stage D: departure within 3 years as a first-stage outcome; report results with and without leavers. Dismissal data: Gentry et al. (2021), free, to 2018 [CHECK later years]. | answered (stage D) |
| S5, C3 | CEO type (e.g., overconfidence, Hribar & Yang, 2015) can produce H1–H3 without any repair motive; expired promises may simply be replaced. | Accepted. Stage D: CEO fixed effects, the CEO's own trend before the breach, comparison with delivered promises of the same specificity, control for open promises. Overconfidence proxy [CHECK a free source]. | answered (stage D) |
| C4 | Breaches follow setbacks; the setback, not the breach, may drive the change (Hayward & Fitza tie precision to setbacks). | Accepted. Stage D: match on performance before the deadline; compare broken vs. delivered promises at equal performance; earnings misses as a control. | answered (stage D) |
| S4, C5 | Level: is the damaged credibility the CEO's or the firm's? Promises go through firm disclosure policy (Park & Patterson, 2021). | Accepted. The claim is about the CEO's own record. Stage D: control for firm guidance practice and analyst coverage; check successors after CEO turnover. | answered (stage D) |
| S6 | The "because" is not observed with free data; a 3-year total can hide a dip-then-rebound (Marshall & Skinner, 2022). | Accepted. Split the window by year and state in advance which time path counts against each theory. Conclusions will read "pattern consistent with", not "mechanism shown", until penalty data exist. A visibility proxy for the breach is open [CHECK a free source]. | partly open |
| C6 | No moderator favors career concerns; a null result cannot tell theories apart. | Accepted. Candidate moderator: CEO tenure (career concerns: stronger effect early in tenure; impression management: no such pattern). Stage D: minimum effect size or equivalence test for nulls. | answered (stage D) |

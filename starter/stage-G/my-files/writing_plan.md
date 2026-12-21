# Writing plan (stage G, step 1)

A plan, not prose. The proposal is mine to write. Readers: peers and
researchers; the target is a plan for a working paper (user). About 10 pages.

Each section has a purpose, 3–5 points with the file that holds the evidence,
and questions I must answer before writing. Weak links are listed at the end.

| # | Section | Pages |
|---|---|---|
| 1 | Question | 0.75 |
| 2 | Literature and gap | 1.5 |
| 3 | Theory and hypotheses | 2 |
| 4 | Data | 1 |
| 5 | Method (empirical model) | 2 |
| 6 | Pilot result | 1 |
| 7 | Plan and timeline | 0.75 |
| 8 | Risks | 0.5 |
| 9 | AI-use disclosure | 0.5 |

## Causal-language guide

| Claim | Allowed words | Why |
|---|---|---|
| Main model (stacked event study, paid data) | "associated with", "followed by", "pattern consistent with" | No exogenous variation; plan.md §4 says correlational, not causal |
| Mechanism (image repair) | "we argue", "consistent with" | The penalty mediator is not observed with free data (theory.md, critique S6) |
| Pilot | "we observe", "in 15 firms" | Descriptive only; fills Panel A, tests no hypothesis (plan.md §8, logs/11_promises.log) |
| Avoid | "causes", "leads to", "effect of", "drives" | Except when stating the theory's prediction, marked as such |

---

## 1. Question

**Purpose.** State the question and why a peer should care, in one page.

Points
1. Start from the broad question: are CEOs penalized for broken promises, and does that make them promise less? — notes/idea.md
2. Narrow it to the explanatory version: CEOs who break specific promises vs. those who keep them — question.md ("Chosen version")
3. The seed paper studies the choice to promise, not what follows a broken one — question.md ("From the seed paper", p. 2020)
4. State that the analyst and investor penalty is a mediator we design for but do not observe with free data — theory.md ("Open items", 1)
5. The "fewer risks" half (R&D, capex) moves to future extensions — decisions.md (Stage C, outcomes)

Questions I must answer
- The question in question.md still names the penalty and R&D/capex; theory.md narrowed it to the CEO's response. Which wording do I put in the title and first paragraph?
- One sentence on why it matters for strategy research, not only for accounting.

## 2. Literature and gap

**Purpose.** Show what is known on each link and that no study follows the same CEO from a broken promise to later promises.

Points
1. Link 1 (promises): wording and CEO traits shape what executives say; delivery is rarely tracked — lit/gap.md (table, row 1); lit/papers.md
2. Link 2 (reactions): track records build trust in forecasts; violated expectations draw harsher evaluations; one market test of missed targets finds no reaction (Jiang et al., 2025) — lit/gap.md (row 2); lit/papers.md
3. Link 3 (afterwards): guidance is dropped after misses, yet leaders give more precise forecasts after setbacks — lit/gap.md (row 3); lit/papers.md
4. Gap G3 (main) and G2 (specificity, moderator); G1 and G4 kept as extensions — lit/gap.md ("Chosen")
5. Papers that argue against our expectations: Jiang et al. 2025; Hayward & Fitza 2016; Marshall & Skinner 2022 — lit/gap.md (last section)

Questions I must answer
- Cite only the 28 papers in lit/papers.md (OpenAlex-verified, logs/02_lit_check.log). Is that enough for peers, or do I flag a later search?
- How do I place the closest three papers (theory.md: Hayward & Fitza; Marshall & Skinner; Park & Patterson) against my gap in one paragraph?

## 3. Theory and hypotheses

**Purpose.** Derive H1–H4 from impression management and show the outcome pattern only it predicts.

Points
1. Background tension from the seed paper: expectations motive vs. flexibility motive after a breach — theory.md ("Causal chain")
2. Main theory, impression management: repair the damaged image with new, more precise commitments — theory.md ("Mechanism"); lit/papers.md (Hayward & Fitza 2016)
3. Rivals: signaling (able CEOs make costlier promises and deliver) and career concerns (more but safer promises) — theory.md ("Mechanism", "Critiques" S1/C1)
4. H1 more promises, H2 more specific, H3 larger after a specific breach, H4 delivery does not rise — theory.md ("Hypotheses")
5. Prediction pattern table: delivery (D) separates the main theory from both rivals; tenure separates the rivals — theory.md ("Prediction pattern")

Questions I must answer
- H4 predicts "no change". Can I argue why image repair yields precision without better delivery, beyond "for show"?
- Is the tenure moderator a hypothesis (H5) or only a test that separates rivals?
- Scope: CEOs who stay in office; S&P 1500, 2010–2022 — say this here or in Data? (theory.md, "Scope conditions")

## 4. Data

**Purpose.** Show where each variable comes from, what is free, and what needs WRDS.

Points
1. Authors' promise database: 74,017 promises, specificity and horizon, no promise text, no CIK — data/DATA_SOURCES.md; logs/00_setup.log
2. Main design needs call transcripts and I/B/E/S, CRSP, Execucomp (paid) — plan.md (§4, option 3; §3 measures)
3. Free sources: SEC 8-K earnings releases; Gentry et al. dismissal data (CC BY 4.0, 9,038 rows) — data/DATA_SOURCES.md; logs/04_dismissal_data.log; logs/08_edgar_download.log
4. Size of the call channel: 19,866 promises with specificity ≥ 3 due by 2019, 2,355 CEOs, about 4,200 broken at the seed paper's rates — plan.md (§7); logs/05_candidate_counts.log
5. Firm link gvkey → CIK by two methods; certain only when both agree (705 certain) — logs/06_cik_match.log

Questions I must answer
- The figure of ~4,200 broken promises is an estimate from the seed paper's rates, not a count. How do I word it?
- Which free proxies stay [CHECK] (earnings miss, Form 4 overconfidence, stock return), and do I list them in a table? — plan.md (§3)

## 5. Method (empirical model)

**Purpose.** Turn each hypothesis into one coefficient and a rule for refuting it.

Points
1. Event: a promise with specificity ≥ 3 broken at its deadline; t = 0 is the deadline year — plan.md (§5)
2. Stacks: treated CEO plus same-year CEOs whose equally specific promise was delivered; window −3…+3; CEO × stack and year × stack fixed effects; SE clustered by firm — plan.md (§5)
3. H1 by PPML (β1), H2 by OLS (β2), H3 by triple interaction (β3), H4 by promise-level LPM with TOST at ±5 pp (β4) — plan.md (§5 and table)
4. Event-time plot for pre-trends and the year-by-year path (answers critique S6) — plan.md (§5); theory.md ("Critiques", S6)
5. Threats and fixes: selection by departure (logit step), CEO type, setbacks, CEO vs. firm credibility — plan.md (§6)

Questions I must answer
- Why stacked event study over a simple two-way fixed-effects model, in two sentences for peers? (decisions.md, Stage D addendum)
- What justifies ±5 pp before a power analysis? (plan.md §5 [CHECK])
- Controls include earnings miss from I/B/E/S (paid). What do I say if only the free proxy is available?

## 6. Pilot result

**Purpose.** Show that promise extraction and delivery coding work on free data, and what they cannot yet show.

Points
1. Pilot: 15 firms, 489 releases, 439 (90%) quote the CEO — logs/08_edgar_download.log; logs/07_select_firms.log
2. 248 candidates, 179 promises (49 financial guidance); every quote found word for word (248/248) — logs/11_promises.log
3. Table 1 Panel A: broken share 22% (spec 3), 24% (spec 4), 36% (spec 5), 25% overall — output/tables/table1.csv
4. Panel B empty: promises coded only 2015–2019; 19 broken promises across 15 firms — logs/11_promises.log
5. Coders disagreed across runs on the same promise (Starbucks comps); LLM coding is not fully replicable — decisions.md (Stage F)

Questions I must answer
- The broken share uses delivered + late + not delivered as the denominator (spec 3: 9 of 40), leaving out delivered_no_deadline and no_evidence. Do I state that in the table note? — output/tables/table1.csv
- Do I compare with the seed paper's rates (about 15% late, 6% not delivered, question.md)? The channel (8-K vs. calls) and denominators differ.
- What does "it works" mean before my 10-row hand check is done? — data/derived/hand_check_10.md

## 7. Plan and timeline

**Purpose.** Show the reader the order of work and what each milestone unlocks.

Milestones (order from plan.md and STATE.md; months are my suggestion, [CHECK] with the user)
- M1 · WRDS access (Capital IQ transcripts, I/B/E/S, CRSP, Execucomp) — unlocks the main design; month 1–2 — plan.md (§4, option 3)
- M2 · Finish the pilot: hand check of 10 rows; agreement rate; fix the coding prompt — month 1 — STATE.md (open items); data/derived/hand_check_10.md
- M3 · Power analysis for the ±5 pp bound in H4 — month 2 — plan.md (§5 [CHECK])
- M4 · Code broken promises in call transcripts at scale (from 19,866 candidates) — months 3–5 — plan.md (§7)
- M5 · Build CEO-year panel; estimate H1–H4 and the event-time plot — months 6–7 — plan.md (§5)
- M6 · Working paper draft, from this plan (stage G step 2 writes the proposal) — month 8 — writing_plan.md

Questions I must answer
- Is WRDS access realistic through my institution, and how long does it take?
- Is LLM coding of ~20,000 call promises affordable, and who hand-checks a sample?

## 8. Risks

**Purpose.** Name what could stop the project and the fallback for each.

Points
1. No WRDS access → fall back to option 1 (8-K coding) at larger scale, or option 2 (hybrid), with the channel mismatch stated — plan.md (§4)
2. Too few broken promises per CEO for a CEO-year panel → pool across firms; report power — logs/11_promises.log; plan.md (§7)
3. LLM coding not replicable → fixed prompt, repeated runs, hand-checked sample, agreement rate — decisions.md (Stage F); code/prompts/promise_coding.md
4. Selection: CEOs who leave cannot respond → logit departure step; results with and without leavers — plan.md (§5, §6)
5. Null H4 uninformative → TOST with a stated bound — plan.md (§5); theory.md ("Hypotheses" note)

Questions I must answer
- Which risk would make me change the question rather than the design?

## 9. AI-use disclosure

**Purpose.** Tell the reader what AI did and how each output was checked.

Points
1. Literature found with OpenAlex by AI sub-agents; 28/28 DOIs and titles checked by script — logs/02_lit_check.log; decisions.md (Stage B)
2. Theory names checked in their key papers by script (19/19); quotes from the seed paper checked (9/9) — logs/03_theory_check.log; logs/01_question_check.log
3. Promise extraction and status coding by AI sub-agents with an adapted version of the authors' prompt; every quote verified word for word — code/prompts/promise_coding.md; logs/11_promises.log
4. AI errors caught and fixed, listed in the decision log (straw-man rivals, quote cuts, name matching, missing empirical model) — decisions.md
5. Decisions were mine; the decision log marks who decided each item — decisions.md

Questions I must answer
- How much of the error list goes in the paper vs. an appendix?
- Does the target outlet have an AI-use policy I must follow? [CHECK]

---

## Weak links

| # | Weak link | Where | What I must do |
|---|---|---|---|
| W1 | The penalty (analysts, investors) is in the title question but not observed; the free test is broken promise → response only | theory.md ("Open items", 1); plan.md (§6, S6) | Frame the penalty as an unobserved mediator; no claim about penalty |
| W2 | The question still names R&D and capex; theory dropped them | question.md; decisions.md (Stage C) | Rewrite the question; R&D/capex as future extension |
| W3 | The pilot fills Panel A only and tests no hypothesis; Panel B is empty | logs/11_promises.log; output/tables/table1.csv | Present the pilot as a feasibility check |
| W4 | Hand check of 10 rows not done; pilot accuracy unknown | STATE.md; data/derived/hand_check_10.md | Do the hand check before calling the coding valid |
| W5 | LLM coders disagreed across runs on the same promise | decisions.md (Stage F) | Report agreement; repeat runs in the main study |
| W6 | Cause (8-K releases) vs. the authors' promises (calls) come from different channels | plan.md (§2, §4) | Do not mix pilot rates with the seed paper's rates without a caveat |
| W7 | H4 bound ±5 pp has no power analysis | plan.md (§5) | Milestone M3 |
| W8 | The main model needs paid data; all controls from I/B/E/S, CRSP, Execucomp are unavailable now; free proxies are [CHECK] | plan.md (§3, §5) | Milestone M1; list proxies as provisional |
| W9 | Tenure proxy is partial, yet tenure separates the two rivals | plan.md (§3, §6 C6) | Say the rival test is weak until Execucomp tenure is available |
| W10 | Dismissal data coverage is stated as 2000–2018 in question.md but 1992–2023 in logs/04_dismissal_data.log | question.md; logs/04_dismissal_data.log | Use the log; fix question.md |
| W11 | About 4,200 broken promises is an estimate from the seed paper's rates, not a count | plan.md (§7) | Word it as an estimate |
| W12 | No exogenous variation; the design supports correlational claims only | plan.md (§4) | Follow the causal-language guide |

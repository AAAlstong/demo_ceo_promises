# Decisions

## Step 0 · Setup (2026-12-20)
- Paper copied unmodified to lit/seed/; licence CC BY-NC-ND allows this. (user approved)
- Authors' database and prompts downloaded together from pinned commit e337e78; MIT licence kept alongside. (user)
- notes/idea.md holds the starting question; the user may rewrite it. (user)
- data/raw/edgar/ will be kept out of git (large, re-downloadable). (AI proposed, user approved)

## Cleanup · Start from zero (2026-12-20)
- The first stage A run relied on assumptions from an earlier planning memo
  (data limits, WRDS, the paper's limits), not from this run. Removed them from
  CLAUDE.md and deleted question.md; stage A will be redone. (user)
- Kept: the question, the field and units, the step 0 rules. (AI proposed, user approved)
- User answers from the first stage A run, to reconfirm in the redo: penalty
  includes board dismissal; risk = R&D and capital spending; every version covers
  the whole chain. For stage B: journal and conference papers only; one gap draft
  per candidate gap.

## Stage A · Question, redo (2026-12-20)
- Brief cleaned: the WRDS limit removed; each data source found and marked free or paid. (user)
- Earlier answers kept: penalty includes dismissal; risk = R&D and capex; every version covers the whole chain. (user)
- Rival explanations for both halves: penalty (credibility, attribution, priced in) and response (deterrence, repair, hedging). (user chose scope; AI drafted)
- Data sources taken from the paper (pp. 1994, 2016, 2028), the authors' files, the SEC API page and the Zenodo record; unconfirmed items marked [CHECK]. (AI)
- Chosen: the explanatory version. (user)

## Sync (2026-12-20)
- Project pushed to a private GitHub repository (origin/main); push after each step's commit. (user)

## Stage B · Literature (2026-12-20)
- Brief cleaned: search topics follow the three links in question.md, not a preset list. (user)
- Journal and conference papers only, 2015 or later; seed paper's references and citing works used as starting points, all via OpenAlex. (user)
- 3 sub-agents returned 36 records, 30 unique; 2 dropped for having no abstract in OpenAlex, so they cannot be summarized without memory; 28 kept. (AI)
- Summaries written from OpenAlex abstracts only; abstracts not stored in the repo (publisher copyright). (AI)
- Script check: 28/28 DOIs exist, titles match, 2015+, article type (logs/02_lit_check.log). (AI)
- AI error caught: gap.md first used paper numbers that did not match papers.md; switched to author-year and checked every citation by script. (AI)
- Gap chosen: G3 (how CEOs respond after a broken promise) as the main gap, G2 (specificity) as moderator; G1 and G4 kept as extensions. (AI recommended, user approved)
- Open: free data cannot measure the penalty link; rephrase the question or keep the penalty as an extension (stage C).

## Stage C · Theory (2026-12-20)
- Open items settled: penalty kept as a design-only mediator (paid data); earnings misses as a control to separate us from the seed paper's H3. (user)
- Closest papers: Hayward & Fitza 2016; Marshall & Skinner 2022; Park & Patterson 2021. (AI proposed, user confirmed)
- Theories from our field plus accounting and finance; names checked in key papers by script, 19/19. (user set scope)
- Background: seed paper's expectations vs. flexibility; main: impression management; rivals: signaling and screening, career concerns. (user)
- Outcomes: promise count and specificity (main), horizon clarity (supplement). R&D and capex dropped, so the "fewer risks" half of the stage A scope leaves the hypotheses. (user)
- Window: 3 years, as in the seed paper. (user)
- Reviewers (signaling, career concerns) found the rival predictions were straw men; AI error, restated. Count and specificity alone no longer separate the theories. (AI)
- Reviewer error caught: claimed the authors' database codes delivery; it does not. (AI)
- Added outcome D, delivery of the later promises (H4), to separate impression management from both rivals; tenure as the moderator that separates signaling from career concerns. (user chose delivery over ambition)

## Stage D · Design (2026-12-20)
- Brief cleaned: designs derived from H1–H4, not preset. (user)
- Scope: the pilot that can be run now; no exogenous-shock design (would change the topic). (user)
- Dismissal data downloaded: Gentry et al., Zenodo 17725939, 1992–2023, CC BY 4.0; joins on gvkey; no tenure start dates. (user allowed download)
- Sample count (authors' database): 19,866 qualifying promises, 2,355 CEOs, ~4,200 broken at the seed paper's rates; not codable without call text. (AI)
- Three options written. Chosen: option 3 (paid) as the main design; option 1 (all own coding, free) as today's pilot, to check extraction and delivery coding, not to test H1–H4. (user; AI flagged that option 3 cannot run without WRDS)
- Technical note: Python's HTTPS client hung on Zenodo; the download script uses curl. (AI)

## Stage E · Data (2026-12-20)
- Brief cleaned: years, selection and matching method from plan.md, approved before download. (user)
- .env created by AI at the user's request with the user's own value; never printed. (user)
- CIK match: dismissal 8-K links + SEC name match; certain only when both agree; pilot uses certain only. 705 certain, 801 uncertain, 155 none. (user approved method)
- AI error caught: names with apostrophes or state suffixes (Kohl's, /MO/) failed to match; fixed, which changed the sample (Kohl's and Charter in, FMC and MGM out).
- Selection: top by specificity 4–5 promises made 2015–2019 and due by 2019; at most 2 per SIC2; 15 firms. (user approved rule)
- Disney changed CIK in 2019; old CIK 1001039 added by hand for 2015–2019 releases; checked and confirmed by the user.
- AI error caught: exhibits typed EX-99.01 (OGE) or EX-99 (General Mills) were missed at first; fixed.
- Result: 489 releases, 439 (90%) quote the CEO; 4 Item 2.02 filings had no press-release exhibit; rerun gives identical files (checksums). (AI)
- The 489 releases (217 MB) are kept in git, so the repository holds the exact source texts. (user)

## Stage F · Measurement (2026-12-21)
- Scope: all 15 firms; promises from 2015–2019 releases; delivery checked to 2022. (user)
- Statuses: five as in the seed paper, plus delivered_no_deadline (added after coders met undated promises that were delivered) and not_yet_due; broken = late + not delivered. (user approved five; AI added two)
- Financial guidance kept and flagged. (user)
- Coding by 5 sub-agents with the authors' definition and specificity scale, adapted (code/prompts/promise_coding.md). (AI)
- AI errors caught, all before final coding: (1) quotes split by HTML line breaks were cut off; (2) printed-line layouts cut sentences (Ulta, General Mills, JAKKS, Molson Coors, Mercer); (3) the quote check keyed on old paragraph numbers after reflow. Fixed; affected firms recoded. Williams-Sonoma and Vera Bradley gained ~5% and ~2% text after reflow and were not recoded.
- Coders disagreed across runs: Starbucks "return U.S. comps to 5%+" was not_delivered in run 1 and delivered_on_time in run 2; rules on "confident we will..." differed by coder until a common rule was added. LLM coding is not fully replicable.
- Result: 248 candidates, 179 promises (49 financial guidance); quote check 248/248; broken share among promises with a found outcome: 22% (spec 3), 24% (spec 4), 36% (spec 5). Panel B left empty (reason in logs/11).
- Hand check of 10 rows deferred by the user; the slides will show how to hand-check one promise and where human and AI differ. (user)

## Stage D addendum · Empirical model (2026-12-21)
- Gap found by the user: no stage had specified the empirical model; the stage D brief and the deck outline also lack it (noted for the slides). (user)
- Unit: CEO-year. Estimator: stacked event study only (demo), controls = same-year CEOs whose equally specific promise was delivered; window −3…+3; CEO×stack and year×stack fixed effects; SE clustered by firm. (user)
- H4 equivalence bound ±5 pp, provisional until a power analysis. (user)
- Demo run ends after stage G (writing plan, proposal + review); no stage H. (user)

## Stage G step 1 · Writing plan (2026-12-21)
- Readers: peers and researchers; the plan is for a working paper. (user)
- WRDS access is the first milestone (M1) in the timeline; milestone months are AI suggestions, marked [CHECK]. (user approved; AI proposed)
- The dropped "fewer risks" half (R&D, capex) is written as a future extension. (user)
- writing_plan.md: 9 sections, purpose, points with source files, questions; causal-language guide; 12 weak links. Script check: 58 points, all name an existing file (logs/12_writing_plan_check.log). (AI)
- Inconsistency found: question.md gives the dismissal data as 2000–2018, logs/04 shows 1992–2023; listed as W10, not fixed here. (AI)

## Stage G step 2 · Exercise 4, proposal and review form (2026-12-21)
- Kept after discussion: G2 is the review exercise (AI drafts, the author reviews and scores), distinct from G1 where the author writes; it also serves as the writing gate (every number traced) and a check for drift from the original question. (user)
- Seed-paper numbers allowed with a page number; they are checked against logs/01_question_check.log. (user)
- Sources follow each number as an inline [file] tag; "we" voice. (user)
- proposal.md: 9 sections, 3,242 words (about 7 pages); every open question from writing_plan.md left as [CHECK] (21 marks); W1–W12 each stated in the text and marked in a hidden comment. (AI)
- Script check (logs/13_proposal_check.log): 18 citations all in lit/papers.md; 52 numbers all found in their tagged file; 12/12 weak links; 0 causal words. A planted wrong number and a wrong year were both caught. (AI)
- review.md: empty form with the 5 questions and score from the brief, plus a per-weak-link table, a "did the AI add anything" field and a "what I will change" field. (AI added the last three)
- Not run: hand check of 10 rows; the reviewer's own score. (open)
- review.md removed: the user reviews proposal.md directly; the proposal will be shown at the end of the workshop after the whole project is presented. (user, 2026-12-21)
- Attribution of the starting question removed from all project files; it is now "the starting question, built on the reference paper". (user, 2026-12-21)

## After stage G (2026-12-21)
- Hand check: the user dropped the 10-row check; one promise (P048, lululemon) was hand-checked by a sub-agent briefed as a Japanese doctoral student, with every step traced to a file. Verdict: promise, specificity 5, deadline and status agree with the AI; commitment level differs (moderate, not strong); the evidence sentence needs its period heading. Three codebook rules proposed. All quotes re-verified by script. (user asked; AI ran)
- Starter pack added (starter/): reference paper, authors' database with its licence, a CLAUDE.md template, and for each stage A–G a preset-free brief, the gate and my files as a fallback. Root README added. (user asked)

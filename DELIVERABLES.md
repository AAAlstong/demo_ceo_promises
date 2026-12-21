# Deliverables by stage

What each stage of the research workflow produced, where it is, and how it was
checked. The two main results are **proposal.md** (a working-paper plan) and
**output/tables/table1.csv** (the pilot result); both are for human review.

| Stage (workflow step) | What it answers | Files produced | Check (gate) |
|---|---|---|---|
| 0 Setup | Where does the project live, and what are its rules? | CLAUDE.md, STATE.md, decisions.md, notes/idea.md, lit/seed/, data/raw/authors_repo/ | Download log with checksums (logs/00_setup.log) |
| A Question | Which version of the question do we ask, and what data does each link need? | question.md | Seed-paper facts found on the stated page, 9/9 (logs/01_question_check.log) |
| B Literature | What is known, and where is the gap? | lit/papers.md, lit/papers.json, lit/gap.md | DOIs and titles verified, 28/28 (logs/02_lit_check.log) |
| C Theory | Which theory, which hypotheses, and what pattern only it predicts? | theory.md | Theory names found in key papers, 19/19 (logs/03_theory_check.log); two rival reviewer agents |
| D Design | How would we test H1–H4, and what can the design claim? | plan.md (design options, measures, empirical model, threats, Table 1 template) | Sample count (logs/05_candidate_counts.log); dismissal data (logs/04_dismissal_data.log) |
| E Data | Can we get real text for a pilot? | data/derived/cik_match.csv, sample_firms.csv, data/raw/edgar/ (489 releases), data/DATA_SOURCES.md | Match and download logs (logs/06–09); rerun gives identical files |
| F Measurement | Can AI code promises and their delivery from text? | data/derived/promises.csv, output/tables/table1.csv, code/prompts/promise_coding.md, data/derived/hand_check_10.md | Every quote found word for word, 248/248 (logs/11_promises.log); hand check of 10 rows **not yet done** |
| G Writing | What will the paper say, and does the draft hold up? | writing_plan.md, **proposal.md** | Every point names a file (logs/12); every citation and number traced, every weak link stated (logs/13_proposal_check.log) |

## Folder map

```
demo_ceo_promises/
├── CLAUDE.md            rules and question for every session
├── STATE.md             stage table and open items
├── decisions.md         who decided what, and AI errors caught
├── DELIVERABLES.md      this file
├── notes/idea.md        the starting question
├── question.md          stage A
├── lit/                 stage B: papers.md, papers.json, gap.md, seed/ (the seed paper)
├── theory.md            stage C
├── plan.md              stage D (incl. empirical model)
├── data/
│   ├── raw/             read-only: authors' database, dismissal data, SEC files, 8-K releases
│   ├── derived/         stage E–F: matches, sample, CEO quotes, coded promises, hand check
│   └── DATA_SOURCES.md  source, licence and join key of every dataset
├── code/                numbered scripts 00–13, prompts/promise_coding.md
├── logs/                one log per script, with counts and check results
├── output/tables/       table1.csv (pilot, Panel A)
├── writing_plan.md      stage G step 1
└── proposal.md          stage G step 2: the working-paper plan
```

Not in git: .env (the SEC contact string).

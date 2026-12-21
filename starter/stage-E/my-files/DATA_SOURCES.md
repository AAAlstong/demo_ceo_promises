# Data sources

| Source | Variables | Coverage | Access | Licence | How it joins |
|---|---|---|---|---|---|
| Authors' CEO promise database (Majzoubi et al.), `data/raw/authors_repo/` | gvkey, date, company, CEO name, transcript id, promise id, horizon (months or "unclear"), specificity 1–5, topic; **no promise text, no CIK** | 74,017 promises, 1,661 firms, 3,307 CEOs, 2010–2022, S&P 1500 earnings calls | free; GitHub, pinned commit e337e78 (`code/00_get_authors_data.py`) | MIT | gvkey; CEO name |
| Authors' GPT prompts, same folder | promise system and user messages | — | free, same commit | MIT | used to adapt our promise coding |
| Open CEO dismissal database (Gentry et al.), `data/raw/gentry_dismissal/` | gvkey, fiscal year, CEO name, departure code, dismissal dummy, departure dates, 8-K links | 9,038 rows, 1987–2023, S&P 1500 | free; Zenodo record 17725939 (`code/04_get_dismissal_data.py`) | CC BY 4.0 | gvkey; CIK from the 8-K links |
| SEC company list, `data/raw/sec/company_tickers.json` | CIK, ticker, current name | firms with current tickers only | free; sec.gov (`code/06_match_cik.py`) | U.S. government data | name match to the authors' company names |
| SEC submissions data, `data/raw/sec/submissions/` | name, former names, SIC, list of filings with items | one file per CIK in the pilot | free; data.sec.gov (`code/07_select_firms.py`, `code/08_download_releases.py`) | U.S. government data | CIK |
| 8-K earnings releases, exhibit 99.1, `data/raw/edgar/<CIK>/` | release text with CEO quotes | pilot firms, 8-K Item 2.02 filings 2015–2022 | free; sec.gov Archives (`code/08_download_releases.py`), User-Agent from .env | U.S. government filings; release text belongs to the companies | CIK; filing date |

Derived files:
- `data/derived/cik_match.csv` — gvkey → CIK with status certain / uncertain / none and the reason.
- `data/derived/cik_overrides.csv` — extra CIKs entered by hand, each with a reason, for the user to check.
- `data/derived/sample_firms.csv` — the 15 pilot firms and why each was picked.

Not used yet (paid, for the main design in plan.md): Capital IQ transcripts,
I/B/E/S, CRSP, Execucomp (all via WRDS).

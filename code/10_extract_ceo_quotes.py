"""Stage F step 1: plain text of every release, and the CEO's quoted paragraphs.

The CEO for a release is the executive in the authors' database whose promise
dates for that firm come closest to the release date. A paragraph is kept when
it names the CEO's surname and has "said", "stated", "commented", "added",
"noted" or a quotation mark. Following paragraphs (up to six) are added while
the quotation is still open or the next paragraph opens a new quotation.
Writes data/derived/release_text/<CIK>/<file>.txt,
data/derived/ceo_quotes.jsonl and logs/10_ceo_quotes.log.
Run from the project root:  PYTHONPATH=code python code/10_extract_ceo_quotes.py
"""
import json
import re
from pathlib import Path

import pandas as pd

from textutil import release_text

OUT_TXT = Path("data/derived/release_text")
OUT = Path("data/derived/ceo_quotes.jsonl")
def open_quote(s: str) -> bool:
    return s.count("“") > s.count("”") or s.count('"') % 2 == 1


ATTR = re.compile(r'\b(said|says|stated|commented|added|noted)\b|["“”]')

firms = pd.read_csv("data/derived/sample_firms.csv")
over = pd.read_csv("data/derived/cik_overrides.csv")
a = pd.read_csv("data/raw/authors_repo/data/CEO_promises_database_2025.csv")
a["date"] = pd.to_datetime(a.mostimportantdateutc)
spans = a.groupby(["gvkey", "exec_fullname"]).date.agg(["min", "max"]).reset_index()


def ceo_for(gvkey: int, date: pd.Timestamp) -> str:
    s = spans[spans.gvkey == gvkey].copy()
    s["gap"] = s.apply(lambda r: 0 if r["min"] <= date <= r["max"]
                       else min(abs((date - r["min"]).days), abs((date - r["max"]).days)), axis=1)
    return s.sort_values("gap").iloc[0].exec_fullname


rows, lines = [], []
for f in firms.itertuples(index=False):
    ciks = [int(f.cik)] + over[over.gvkey == f.gvkey].extra_cik.astype(int).tolist()
    n_rel = n_q = 0
    for cik in ciks:
        for path in sorted(Path(f"data/raw/edgar/{cik}").glob("*")):
            date = pd.Timestamp(path.name[:10])
            text = release_text(path)
            txt = OUT_TXT / str(cik) / (path.stem + ".txt")
            txt.parent.mkdir(parents=True, exist_ok=True)
            txt.write_text(text, encoding="utf-8")
            ceo = ceo_for(f.gvkey, date)
            surname = ceo.split(",")[0].split()[-1]
            paras = text.split("\n")
            keep = []
            for i, p in enumerate(paras):
                if surname in p and ATTR.search(p):
                    keep.append(i)
                    # follow the quotation until it closes: HTML line breaks can split a
                    # sentence, and multi-paragraph quotes reopen without closing
                    j, block = i + 1, p
                    while j < len(paras) and j <= i + 6 and (open_quote(block) or paras[j][:1] in '"“'):
                        keep.append(j)
                        block += " " + paras[j]
                        j += 1
            n_rel += 1
            for i in sorted(set(keep)):
                rows.append(dict(gvkey=int(f.gvkey), firm=f.sec_name, cik=cik, date=path.name[:10],
                                 ceo=ceo, source=str(path), text_file=str(txt), para=i, text=paras[i]))
                n_q += 1
    lines.append(f"{f.sec_name[:30]:30} releases {n_rel:>3}  CEO paragraphs {n_q:>4}")
with OUT.open("w", encoding="utf-8") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
words = sum(len(r["text"].split()) for r in rows)
lines.append(f"TOTAL CEO paragraphs {len(rows):,}; words {words:,}")
Path("logs/10_ceo_quotes.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

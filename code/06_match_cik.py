"""Stage E: link the authors' gvkey firms to SEC CIKs.

Source 1: CIKs inside the 8-K links of the open dismissal database (by gvkey).
Source 2: name match against SEC's company list (company_tickers.json).
Certain = both sources give the same CIK. Everything else is uncertain and is
listed for the user. Writes data/derived/cik_match.csv and logs/06_cik_match.log.
Run from the project root:  python code/06_match_cik.py
"""
import json
import re
from pathlib import Path

import pandas as pd

from edgar import get, writable

SEC_DIR = Path("data/raw/sec")
TICKERS = SEC_DIR / "company_tickers.json"


def norm(name: str) -> str:
    s = re.sub(r"/[a-z]{2,3}/?$", "", str(name).lower().strip())   # state suffix, e.g. /MO/
    s = s.replace("'", "").replace("’", "").replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    drop = {"inc", "corp", "corporation", "co", "company", "ltd", "plc", "the", "llc",
            "holdings", "holding", "group", "lp", "sa", "nv", "ag", "de", "new"}
    return " ".join(w for w in s.split() if w not in drop)


if not TICKERS.exists():
    with writable(SEC_DIR):
        TICKERS.write_bytes(get("https://www.sec.gov/files/company_tickers.json"))
tick = pd.DataFrame(json.loads(TICKERS.read_text()).values())
tick["key"] = tick.title.map(norm)
by_name = tick.groupby("key").cik_str.agg(lambda s: sorted(set(s)))

a = pd.read_csv("data/raw/authors_repo/data/CEO_promises_database_2025.csv")
firms = a.groupby("gvkey").companyname.agg(lambda s: s.mode().iloc[0]).reset_index()

g = pd.read_excel("data/raw/gentry_dismissal/CEO Dismissal Database Posted to Web 10Oct24.xlsx")
g["cik"] = g.eight_ks.astype(str).str.extract(r"edgar/data/(\d+)/")[0]
links = g.dropna(subset=["cik"]).groupby("gvkey").cik.agg(lambda s: sorted(set(int(x) for x in s)))

rows = []
for gv, name in firms.itertuples(index=False):
    c1 = links.get(gv, [])
    c2 = by_name.get(norm(name), [])
    agree = sorted(set(c1) & set(c2))
    if len(agree) == 1 and len(c1) == 1:
        status, cik, why = "certain", agree[0], "dismissal link and name match agree"
    elif len(agree) == 1:
        status, cik, why = "uncertain", agree[0], f"agree, but dismissal links list {len(c1)} CIKs"
    elif c1 and c2:
        status, cik, why = "uncertain", c1[0], "sources disagree"
    elif c1:
        status, cik, why = "uncertain", c1[0], "dismissal link only (no current SEC name match)"
    elif c2:
        status, cik, why = "uncertain", c2[0], "name match only"
    else:
        status, cik, why = "none", None, "no CIK found"
    rows.append(dict(gvkey=gv, companyname=name, cik=cik, status=status, reason=why,
                     cik_from_links=";".join(map(str, c1)), cik_from_names=";".join(map(str, c2))))
out = pd.DataFrame(rows)
Path("data/derived").mkdir(exist_ok=True)
out.to_csv("data/derived/cik_match.csv", index=False)
lines = [f"firms in authors' database: {len(out):,}"]
lines += [f"  {k:10} {v:,}" for k, v in out.status.value_counts().items()]
lines += ["uncertain by reason:"] + [f"  {k}: {v:,}" for k, v in out[out.status == "uncertain"].reason.value_counts().items()]
Path("logs/06_cik_match.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

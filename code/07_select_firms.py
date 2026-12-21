"""Stage E: pick 15 pilot firms (rule approved by the user).

Rank firms with a certain CIK by the number of promises with specificity 4-5,
a numeric horizon, made 2015-2019 and due by 2019-12-31. Take firms in rank
order, at most 2 per industry (first two digits of SIC, from EDGAR's
submissions data), until 15. Writes data/derived/sample_firms.csv and
logs/07_select_firms.log.
Run from the project root:  PYTHONPATH=code python code/07_select_firms.py
"""
import json
from pathlib import Path

import pandas as pd

from edgar import get, writable

N_FIRMS, PER_SIC2 = 15, 2
SUB_DIR = Path("data/raw/sec/submissions")

a = pd.read_csv("data/raw/authors_repo/data/CEO_promises_database_2025.csv")
a["date"] = pd.to_datetime(a.mostimportantdateutc)
a["h"] = pd.to_numeric(a["promise-horizon-v2"], errors="coerce")
a["deadline"] = a.date + pd.to_timedelta(a.h * 30.44, unit="D")
q = a[a.specificity_score.isin([4, 5]) & a.h.notna()
      & a.date.between("2015-01-01", "2019-12-31") & (a.deadline <= "2019-12-31")]
rank = (q.groupby("gvkey").agg(n_promises=("promise_id", "size"), n_ceos=("exec_fullname", "nunique"),
                                ceos=("exec_fullname", lambda s: "; ".join(sorted(set(s)))))
        .sort_values("n_promises", ascending=False).reset_index())

m = pd.read_csv("data/derived/cik_match.csv")
rank = rank.merge(m[m.status == "certain"][["gvkey", "companyname", "cik"]], on="gvkey")


def submissions(cik: int) -> dict:
    f = SUB_DIR / f"CIK{cik:010d}.json"
    if not f.exists():
        with writable(Path("data/raw/sec"), SUB_DIR):
            f.write_bytes(get(f"https://data.sec.gov/submissions/CIK{cik:010d}.json"))
    return json.loads(f.read_text())


picked, per = [], {}
for r in rank.itertuples(index=False):
    s = submissions(int(r.cik))
    sic = str(s.get("sic") or "")
    sic2 = sic[:2] or "??"
    if per.get(sic2, 0) >= PER_SIC2:
        continue
    per[sic2] = per.get(sic2, 0) + 1
    picked.append(dict(gvkey=r.gvkey, cik=int(r.cik), companyname=r.companyname,
                       sec_name=s.get("name"), sic=sic, sic_description=s.get("sicDescription"),
                       n_specific_promises_2015_19=r.n_promises, ceos=r.ceos,
                       reason=f"rank {len(picked) + 1} by specific promises; SIC {sic2} slot {per[sic2]}"))
    if len(picked) == N_FIRMS:
        break
out = pd.DataFrame(picked)
out.to_csv("data/derived/sample_firms.csv", index=False)
lines = [f"firms with certain CIK and >=1 qualifying promise: {len(rank):,}",
         f"picked {len(out)} firms (max {PER_SIC2} per SIC2):"]
lines += [f"  {r.sec_name[:34]:34} SIC {r.sic} {r.n_specific_promises_2015_19:>3} promises" for r in out.itertuples()]
Path("logs/07_select_firms.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

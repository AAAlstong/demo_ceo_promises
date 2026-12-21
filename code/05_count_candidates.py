"""Stage D: how many promises could yield a broken promise with a full 3-year
follow-up? Counting only; no hypothesis test.

A promise qualifies if its specificity is >= 3 and its horizon is a number of
months, so a deadline (date + horizon) can be computed, and the deadline falls
by 2019-12-31, leaving 3 years of follow-up inside the database (ends 2022).
The expected number broken uses the seed paper's rates for specificity 3-5:
about 15% late and 6% not delivered (p. 2016).
Run from the project root:  python code/05_count_candidates.py
"""
from pathlib import Path

import pandas as pd

DB = "data/raw/authors_repo/data/CEO_promises_database_2025.csv"
LOG = Path("logs/05_candidate_counts.log")
BROKEN_RATE = 0.15 + 0.06

d = pd.read_csv(DB)
d["date"] = pd.to_datetime(d["mostimportantdateutc"])
d["horizon_m"] = pd.to_numeric(d["promise-horizon-v2"], errors="coerce")
d["deadline"] = d["date"] + pd.to_timedelta(d["horizon_m"] * 30.44, unit="D")

lines = [f"all promises: {len(d):,}; firms {d.gvkey.nunique():,}; CEOs {d.exec_fullname.nunique():,}",
         f"date range: {d.date.min():%Y-%m} to {d.date.max():%Y-%m}",
         f"horizon numeric: {d.horizon_m.notna().sum():,} ({d.horizon_m.notna().mean():.0%})"]
steps = [("specificity >= 3", d.specificity_score >= 3),
         ("+ numeric horizon", d.horizon_m.notna()),
         ("+ deadline by 2019-12-31", d.deadline <= "2019-12-31")]
mask = pd.Series(True, index=d.index)
for name, m in steps:
    mask &= m
    lines.append(f"{name:28} {mask.sum():>7,} promises  {d[mask].exec_fullname.nunique():>5,} CEOs")
q = d[mask]
lines.append(f"expected broken (x {BROKEN_RATE:.0%}): ~{len(q) * BROKEN_RATE:,.0f} promises")
for s in (3, 4, 5):
    n = (q.specificity_score == s).sum()
    lines.append(f"  specificity {s}: {n:,} qualifying, ~{n * BROKEN_RATE:,.0f} broken")
LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

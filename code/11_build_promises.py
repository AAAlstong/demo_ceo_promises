"""Stage F: combine the coded files, check every quote word for word, build
Table 1 Panel A, and draw 10 rows for the user's hand check.

Quote check: after normalizing whitespace, quotation marks, apostrophes and
dashes (textutil.norm), each promise quote must appear inside a CEO quote
block of its release and in the release text file, and each evidence quote must appear in its evidence
file. Rows that fail are kept but flagged; the log lists them.

Broken share = (delivered_late + not_delivered) / (delivered_on_time +
delivered_late + not_delivered), i.e. among promises whose outcome was found,
as in the seed paper (late or not delivered = broken).
Writes data/derived/promises.csv, output/tables/table1.csv,
data/derived/hand_check_10.csv and logs/11_promises.log.
Run from the project root:  PYTHONPATH=code python code/11_build_promises.py
"""
import json
from pathlib import Path

import pandas as pd

from textutil import norm

STATUSES = ["delivered_on_time", "delivered_late", "not_delivered", "delivered_no_deadline",
            "no_evidence", "unmeasurable", "not_yet_due"]

rows = []
for f in sorted(Path("data/derived/coding").glob("coded_*.json")):
    rows += json.loads(f.read_text(encoding="utf-8"))
c = pd.DataFrame(rows)
blocks = {}  # all CEO quote blocks of a release, joined
for f in Path("data/derived/coding").glob("input_*.json"):
    for r in json.loads(f.read_text(encoding="utf-8")):
        blocks[r["text_file"]] = blocks.get(r["text_file"], "") + " || " + r["text"]


def found(q: str, path: str) -> bool:
    return bool(q) and Path(path).exists() and norm(q) in norm(Path(path).read_text(encoding="utf-8"))


c["quote_in_para"] = [bool(q) and norm(q) in norm(blocks.get(t, "")) for q, t in zip(c.quote, c.text_file)]
c["quote_in_file"] = [found(q, t) for q, t in zip(c.quote, c.text_file)]
need_ev = c.status.isin(["delivered_on_time", "delivered_late", "not_delivered", "delivered_no_deadline"])
c["evidence_ok"] = [(not n) or found(q, f) for n, q, f in zip(need_ev, c.evidence_quote, c.evidence_file)]
c["evidence_after_promise"] = [(not n) or (Path(f).name[:10] > d)
                               for n, f, d in zip(need_ev, c.evidence_file, c.release_date)]
c["checks_pass"] = c.quote_in_para & c.quote_in_file & c.evidence_ok & c.evidence_after_promise

p = c[c.is_promise == "yes"].copy()
p.insert(0, "promise_id", [f"P{i:03d}" for i in range(1, len(p) + 1)])
Path("data/derived/promises.csv").write_text(p.to_csv(index=False), encoding="utf-8")

p["spec"] = pd.to_numeric(p.specificity, errors="coerce")
tab = (p.assign(row=p.spec.map(lambda s: "1-2" if s <= 2 else str(int(s))))
       .pivot_table(index="row", columns="status", values="promise_id", aggfunc="count", fill_value=0)
       .reindex(columns=STATUSES, fill_value=0))
tab.loc["All"] = tab.sum()
found_outcome = tab.delivered_on_time + tab.delivered_late + tab.not_delivered
tab.insert(0, "promises", tab.sum(axis=1))
tab["broken_share"] = ((tab.delivered_late + tab.not_delivered) / found_outcome.where(found_outcome > 0)).round(2)
tab.index.name = "specificity"
Path("output/tables").mkdir(parents=True, exist_ok=True)
tab.to_csv("output/tables/table1.csv")

# 10 rows for the hand check: fixed seed, spread over statuses
sample = (p.groupby("status", group_keys=False)
          .apply(lambda g: g.sample(min(len(g), 3), random_state=20261221), include_groups=True)
          .sample(frac=1, random_state=20261221).head(10))
cols = ["promise_id", "firm", "release_date", "quote", "deadline", "specificity",
        "financial_guidance", "status", "status_reason", "evidence_quote", "evidence_file"]
sample[cols].assign(user_agrees="", user_note="").to_csv("data/derived/hand_check_10.csv", index=False)

lines = [f"candidates coded: {len(c)}; promises (is_promise = yes): {len(p)}; "
         f"uncertain: {(c.is_promise == 'uncertain').sum()}; no: {(c.is_promise == 'no').sum()}",
         f"financial guidance among promises: {(p.financial_guidance == 'yes').sum()}",
         f"quote check: {int(c.checks_pass.sum())}/{len(c)} candidate rows pass; "
         f"promises {int(p.checks_pass.sum())}/{len(p)}",
         "promises by firm: " + ", ".join(f"{k[:12]} {v}" for k, v in p.firm.value_counts().items()),
         "", "Table 1 Panel A:", tab.to_string()]
bad = c[~c.checks_pass]
if len(bad):
    lines += ["", "FAILED quote checks:"] + [
        f"  {r.firm[:14]} {r.release_date} para {r.para}: in_para={r.quote_in_para} in_file={r.quote_in_file} "
        f"evidence={r.evidence_ok} after={r.evidence_after_promise}" for r in bad.itertuples()]
Path("logs/11_promises.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

"""Stage E: download 8-K earnings releases (exhibit 99.1) for the pilot firms.

For each firm in data/derived/sample_firms.csv (plus extra CIKs in
data/derived/cik_overrides.csv), list 8-K filings with Item 2.02 filed
2015-01-01 to 2022-12-31 from EDGAR's submissions data, open each filing's
index page, and save the press-release exhibit (EX-99.1, EX-99.01,
or a lone EX-99) to
data/raw/edgar/<CIK>/<filing date>_<accession>_ex991.<ext>.
Existing files are skipped, so a rerun gives the same files.
Writes logs/08_edgar_download.log, including how many releases quote the CEO.
Run from the project root:  PYTHONPATH=code python code/08_download_releases.py
"""
import html
import json
import re
from pathlib import Path

import pandas as pd

from edgar import get, writable

START, END = "2015-01-01", "2022-12-31"
EDGAR = Path("data/raw/edgar")
SUB = Path("data/raw/sec/submissions")
LOG = Path("logs/08_edgar_download.log")


def submissions(cik: int, page: str | None = None) -> dict:
    name = page or f"CIK{cik:010d}.json"
    f = SUB / name
    if not f.exists():
        with writable(Path("data/raw/sec"), SUB):
            f.write_bytes(get(f"https://data.sec.gov/submissions/{name}"))
    return json.loads(f.read_text())


def earnings_filings(cik: int) -> list[tuple[str, str]]:
    d = submissions(cik)
    blocks = [d["filings"]["recent"]] + [submissions(cik, p["name"]) for p in d["filings"].get("files", [])]
    out = set()
    for b in blocks:
        for date, form, items, acc in zip(b["filingDate"], b["form"], b["items"], b["accessionNumber"]):
            if form == "8-K" and "2.02" in items and START <= date <= END:
                out.add((date, acc))
    return sorted(out)


def ex991_url(cik: int, acc: str) -> str | None:
    """The press-release exhibit: type EX-99.1 or EX-99.01; else a lone EX-99."""
    folder = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}"
    page = get(f"{folder}/{acc}-index.htm").decode("utf-8", "replace")
    found = {}
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S | re.I):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S | re.I)
        if len(cells) < 4:
            continue
        typ = re.sub(r"<[^>]+>", "", cells[3]).strip().upper()
        href = re.search(r'href="([^"]+)"', cells[2])
        if href and re.fullmatch(r"EX-99(\.0?1)?", typ):
            found.setdefault(typ, []).append("https://www.sec.gov" + href.group(1).replace("/ix?doc=", ""))
    for typ in ("EX-99.1", "EX-99.01"):
        if typ in found:
            return found[typ][0]
    if len(found.get("EX-99", [])) == 1:
        return found["EX-99"][0]
    return None


def visible_text(raw: bytes) -> str:
    t = raw.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


def quotes_ceo(text: str, surnames: list[str]) -> bool:
    for s in surnames:
        for m in re.finditer(re.escape(s), text):
            window = text[max(0, m.start() - 300): m.end() + 300]
            if re.search(r'\bsaid\b|\bstated\b|\bcommented\b|["“”]', window):
                return True
    return False


firms = pd.read_csv("data/derived/sample_firms.csv")
extra = pd.read_csv("data/derived/cik_overrides.csv")
lines, total, total_ceo, missing = [], 0, 0, []
for f in firms.itertuples(index=False):
    ciks = [int(f.cik)] + extra[extra.gvkey == f.gvkey].extra_cik.astype(int).tolist()
    surnames = sorted({n.split(",")[0].split()[-1] for n in str(f.ceos).split("; ")})  # drop credentials
    n_files = n_ceo = 0
    for cik in ciks:
        out_dir = EDGAR / str(cik)
        for date, acc in earnings_filings(cik):
            done = list(out_dir.glob(f"{date}_{acc}_ex991.*")) if out_dir.exists() else []
            if done:
                path = done[0]
            else:
                url = ex991_url(cik, acc)
                if url is None:
                    missing.append(f"{cik} {date} {acc}")
                    continue
                path = out_dir / f"{date}_{acc}_ex991{Path(url).suffix or '.htm'}"
                with writable(EDGAR, out_dir):
                    path.write_bytes(get(url))
            n_files += 1
            n_ceo += quotes_ceo(visible_text(path.read_bytes()), surnames)
    total += n_files
    total_ceo += n_ceo
    lines.append(f"{f.sec_name[:30]:30} CIK {'+'.join(map(str, ciks)):17} releases {n_files:>3}  quote CEO {n_ceo:>3}")
lines.append(f"TOTAL releases {total}; quote the CEO {total_ceo} ({total_ceo / max(total, 1):.0%})")
lines.append(f"8-K Item 2.02 filings without an EX-99.1 document: {len(missing)}")
lines += [f"  {m}" for m in missing]
LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

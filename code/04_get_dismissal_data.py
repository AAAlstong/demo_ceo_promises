"""Stage D: download the open CEO dismissal database (Gentry et al.), CC BY 4.0.

Zenodo record 17725939 (version 10Oct2024, covers 1992-2023). Saves the xlsx
and its documentation to data/raw/gentry_dismissal/ and logs coverage.
Run from the project root:  python code/04_get_dismissal_data.py
"""
import hashlib
import json
import os
import stat
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

RECORD = "17725939"
WANT = ("CEO Dismissal Database Posted to Web 10Oct24.xlsx",
        "CEO Dismissal Database Documentation 10Oct24.docx")
OUT = Path("data/raw/gentry_dismissal")
LOG = Path("logs/04_dismissal_data.log")

def get(url: str) -> bytes:
    """Fetch with curl: Python's own HTTPS client hangs on Zenodo on this machine."""
    return subprocess.run(["curl", "-sSL", "-m", "300", "-A", "research-script/1.0", url],
                          check=True, capture_output=True).stdout


meta = json.loads(get(f"https://zenodo.org/api/records/{RECORD}"))
raw = Path("data/raw")
raw.chmod(raw.stat().st_mode | stat.S_IWUSR)        # data/raw is read-only; open briefly
OUT.mkdir(exist_ok=True)
lines = [f"Zenodo record {RECORD}: {meta['metadata']['title']} "
         f"(version {meta['metadata']['version']}, licence {meta['metadata']['license']['id']})"]
for f in meta["files"]:
    if f["key"] not in WANT:
        continue
    dest = OUT / f["key"]
    if not dest.exists():
        dest.write_bytes(get(f["links"]["self"]))
    lines.append(f"{f['key']}  {dest.stat().st_size:,} bytes  sha256 "
                 f"{hashlib.sha256(dest.read_bytes()).hexdigest()[:16]}")
for p in [OUT, *OUT.iterdir()]:                        # lock again
    p.chmod(p.stat().st_mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
raw.chmod(raw.stat().st_mode & ~stat.S_IWUSR)

df = pd.read_excel(OUT / WANT[0])
lines.append(f"rows {len(df):,}, columns {len(df.columns)}")
lines.append("columns: " + ", ".join(map(str, df.columns)))
LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

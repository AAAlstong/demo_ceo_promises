"""Stage B: check every paper in lit/papers.json against the OpenAlex API.

For each DOI: the work must exist in OpenAlex, its title must match ours
(after lower-casing and removing punctuation), the year must be 2015 or later,
and the type must be article or conference-paper. Writes logs/02_lit_check.log.
Run from the project root:  python code/02_verify_lit.py
"""
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

PAPERS = Path("lit/papers.json")
LOG = Path("logs/02_lit_check.log")


def norm(s: str) -> str:
    s = re.sub(r"<[^>]+>", "", s or "")          # drop HTML tags such as <i>
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def fetch(doi: str) -> dict | None:
    url = "https://api.openalex.org/works/doi:" + urllib.parse.quote(doi.lower())
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except Exception:
        return None


def main() -> None:
    papers = json.loads(PAPERS.read_text(encoding="utf-8"))
    lines, n_ok = [], 0
    for p in papers:
        w = fetch(p["doi"])
        time.sleep(0.2)
        if w is None:
            status = "FAIL doi not found"
        elif norm(w.get("title")) != norm(p["title"]):
            status = f"FAIL title differs: {w.get('title')!r}"
        elif (w.get("publication_year") or 0) < 2015:
            status = f"FAIL year {w.get('publication_year')}"
        elif w.get("type") not in ("article", "conference-paper"):
            status = f"FAIL type {w.get('type')}"
        else:
            status, n_ok = "OK", n_ok + 1
        lines.append(f"{status:4}  {p['doi']}  {p['title'][:60]}")
    lines.append(f"{n_ok}/{len(papers)} papers pass (DOI exists, title matches, 2015+, article/conference)")
    LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

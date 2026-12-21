"""Stage C: check that each candidate theory is named in its key paper.

For papers from lit/papers.md the term must appear in the OpenAlex abstract;
for the seed paper it must appear in the PDF text. Writes logs/03_theory_check.log.
Run from the project root:  python code/03_check_theory_sources.py
"""
import json
import time
import urllib.request
from pathlib import Path

import fitz  # PyMuPDF

CHECKS = [  # (theory, key paper, DOI or "seed", exact term)
    ("Impression management", "Hayward & Fitza 2016", "10.5465/amj.2014.0304", "impression management"),
    ("Impression management", "Whittington et al. 2016", "10.1002/smj.2482", "impression management"),
    ("Cheap talk", "Whittington et al. 2016", "10.1002/smj.2482", "cheap talk"),
    ("Expectancy violations theory", "Zachary et al. 2021", "10.1177/01492063211002622", "expectancy violations theory"),
    ("Expectancy violations theory", "Zyung 2025", "10.1287/orsc.2022.17114", "expectancy violations theory"),
    ("Signaling and screening", "Gomulya & Mishina 2016", "10.5465/amj.2014.1041", "signaling and screening theory"),
    ("Behavioral theory of the firm", "Ref et al. 2024", "10.1287/orsc.2020.13953", "behavioral theory of the firm"),
    ("Behavioral theory of the firm", "Xu et al. 2018", "10.5465/amj.2016.0749", "behavioral theory of the firm"),
    ("Threat rigidity", "Shi et al. 2017", "10.5465/amj.2016.1010", "threat rigidity"),
    ("Upper echelons", "Gamache & McNamara 2018", "10.5465/amj.2017.0526", "upper echelons theory"),
    ("Resource dependence", "Park & Patterson 2021", "10.1287/orsc.2020.1401", "resource dependence"),
    ("Attribution", "Park et al. 2021", "10.1002/smj.3312", "internal attributions"),
    ("Career concerns", "Pae et al. 2015", "10.1111/1911-3846.12182", "career concerns"),
    ("Career concerns", "Baginski et al. 2017", "10.2308/accr-51848", "career concerns"),
    ("Reporting reputation", "Marshall & Skinner 2022", "10.2308/tar-2020-0303", "reporting reputation"),
    ("Reporting reputation", "Hutton & Stocken 2021", "10.2308/jfr-2020-005", "forecasting reputation"),
    ("Legitimacy (expectations)", "Majzoubi et al. 2026 (seed)", "seed", "legitimacy"),
    ("Strategic flexibility", "Majzoubi et al. 2026 (seed)", "seed", "strategic flexibility"),
    ("Strategic ambiguity", "Majzoubi et al. 2026 (seed)", "seed", "strategic ambiguity"),
]


def abstract(doi: str) -> str:
    with urllib.request.urlopen("https://api.openalex.org/works/doi:" + doi, timeout=30) as r:
        inv = json.load(r).get("abstract_inverted_index") or {}
    words = sorted((i, w) for w, idx in inv.items() for i in idx)
    return " ".join(w for _, w in words)


seed = " ".join(p.get_text() for p in fitz.open("lit/seed/Majzoubi_Murray_Mayew_2026_SMJ.pdf"))
seed = seed.replace("-\n", "").replace("\n", " ")
lines, ok = [], 0
for theory, paper, doi, term in CHECKS:
    text = seed if doi == "seed" else abstract(doi)
    time.sleep(0.15)
    hit = term.lower() in text.lower()
    ok += hit
    lines.append(f"{'OK  ' if hit else 'MISS'}  {theory:30} {paper:28} \"{term}\"")
lines.append(f"{ok}/{len(CHECKS)} theory names found in the key paper")
Path("logs/03_theory_check.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

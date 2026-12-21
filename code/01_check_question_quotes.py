"""Stage A: check that facts cited from the seed paper in question.md appear
word for word on the stated journal page. Writes logs/01_question_check.log.
Run from the project root:  python code/01_check_question_quotes.py
"""
from pathlib import Path
import fitz  # PyMuPDF

PDF = "lit/seed/Majzoubi_Murray_Mayew_2026_SMJ.pdf"
FIRST_PAGE = 1980  # journal page of PDF page 1
CHECKS = [
    (2016, "86 percent unmeasurable"),
    (2016, "15 percent were delivered late and 6 percent were not delivered"),
    (2016, "20 percent subsample"),
    (2016, "GPT-5 with web search"),
    (2017, "roughly 22 percent"),
    (1991, "missing analysts' earnings expectations and the number of promises"),
    (2020, "under-theorizes audience reception"),
    (1994, "Institutional Brokers' Estimate System"),
    (2028, "Capital IQ Transcripts on"),
]

doc = fitz.open(PDF)
text = {FIRST_PAGE + i: p.get_text().replace("-\n", "").replace("\n", " ") for i, p in enumerate(doc)}
lines = [("OK  " if q in text.get(pg, "") else "MISS") + f" p.{pg}  {q}" for pg, q in CHECKS]
n_ok = sum(l.startswith("OK") for l in lines)
lines.append(f"{n_ok}/{len(CHECKS)} found")
Path("logs/01_question_check.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))

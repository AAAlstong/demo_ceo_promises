"""Stage E: write a checksum list of the downloaded releases, so a rerun can be
compared file by file. Writes logs/09_edgar_manifest.txt.
Run from the project root:  python code/09_manifest.py
"""
import hashlib
from pathlib import Path

files = sorted(Path("data/raw/edgar").rglob("*.*"))
lines = [f"{hashlib.sha256(f.read_bytes()).hexdigest()[:16]}  {f.relative_to('data/raw/edgar')}" for f in files]
lines.append(f"{len(files)} files")
Path("logs/09_edgar_manifest.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[-1])

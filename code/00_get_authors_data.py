"""Step 0: download the authors' public database and prompts (MIT licence).

Source: github.com/Majid-Majzoubi/CEO-promises-SMJ, pinned to one commit so a
rerun gives the same files. Writes into data/raw/authors_repo/ and a log in
logs/00_setup.log (checksums, row and column counts). Skips files that exist.
Run from the project root:  python code/00_get_authors_data.py
"""
import csv
import hashlib
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

COMMIT = "e337e78559e4519a8ec5182c518a3aebf92a2835"
BASE = f"https://raw.githubusercontent.com/Majid-Majzoubi/CEO-promises-SMJ/{COMMIT}/"
FILES = [
    "LICENSE",
    "README.md",
    "data/CEO_promises_database_2025.csv",
    "data/gpt_prompts/promise_system_message.txt",
    "data/gpt_prompts/promise_user_message.txt",
]
OUT = Path("data/raw/authors_repo")
LOG = Path("logs/00_setup.log")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    lines = [f"# Step 0 download log  {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC",
             f"source commit: {COMMIT}"]
    for rel in FILES:
        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists():
            urllib.request.urlretrieve(BASE + rel.replace(" ", "%20"), dest)
        lines.append(f"{rel}  {dest.stat().st_size:,} bytes  sha256 {sha256(dest)[:16]}")

    db = OUT / "data/CEO_promises_database_2025.csv"
    with db.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        n = sum(1 for _ in reader)
    lines.append(f"database: {n:,} rows, {len(header)} columns")
    lines.append("columns: " + ", ".join(header))

    LOG.parent.mkdir(exist_ok=True)
    LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

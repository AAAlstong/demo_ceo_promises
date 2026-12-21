"""Shared helpers for SEC EDGAR access.

The User-Agent comes from .env (SEC_USER_AGENT) and is never printed or logged.
Requests go through curl (Python's own HTTPS client hung on some hosts here)
and are spaced to stay well under SEC's limit of 10 requests per second.
"""
import os
import stat
import subprocess
import time
from contextlib import contextmanager
from pathlib import Path

_LAST = [0.0]
MIN_GAP = 0.2  # seconds between requests (at most 5 per second)


def user_agent() -> str:
    for line in Path(".env").read_text(encoding="utf-8").splitlines():
        if line.startswith("SEC_USER_AGENT="):
            return line.split("=", 1)[1].strip().strip('"')
    raise SystemExit("SEC_USER_AGENT missing from .env")


def get(url: str) -> bytes:
    wait = MIN_GAP - (time.time() - _LAST[0])
    if wait > 0:
        time.sleep(wait)
    _LAST[0] = time.time()
    r = subprocess.run(["curl", "-sSL", "--fail", "-m", "60", "-A", user_agent(),
                        "-H", "Accept-Encoding: gzip, deflate", "--compressed", url],
                       capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"download failed ({r.returncode}): {url}")
    return r.stdout


@contextmanager
def writable(*dirs: Path):
    """Open data/raw (and given subfolders) for writing, then lock them again."""
    raw = Path("data/raw")
    paths = [raw, *dirs]
    for p in paths:
        p.mkdir(parents=True, exist_ok=True)
        p.chmod(p.stat().st_mode | stat.S_IWUSR)
    try:
        yield
    finally:
        for p in reversed(paths):
            for q in [*p.rglob("*")] if p != raw else []:
                q.chmod(q.stat().st_mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
            p.chmod(p.stat().st_mode & ~(stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))

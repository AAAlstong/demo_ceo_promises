"""Shared text helpers: turn a release file into plain text with paragraphs,
and normalize text for word-for-word quote checks."""
import html
import re
from pathlib import Path

BLOCK = r"(?i)</?(p|div|br|tr|li|h[1-6]|table|ul|ol)[^>]*>"


def release_text(path: Path) -> str:
    t = path.read_bytes().decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
    t = re.sub(BLOCK, "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t)).replace("\xa0", " ")
    paras = [re.sub(r"[ \t\r\f\v]+", " ", p).strip() for p in t.split("\n")]
    paras = [p for p in paras if p]
    # Reflow: some releases put each printed line in its own block, which cuts
    # sentences. Join a line to the next when it does not end a sentence and
    # the next line starts in lower case.
    out = []
    for p in paras:
        if out and not re.search(r'[.!?:;"”’)]$', out[-1]) and p[:1].islower():
            out[-1] += " " + p
        else:
            out.append(p)
    return "\n".join(out)


def norm(s: str) -> str:
    s = s.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    s = s.replace("–", "-").replace("—", "-").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()

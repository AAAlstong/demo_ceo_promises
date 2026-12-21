"""Stage G step 2: check proposal.md.
1. Every author-year citation is in lit/papers.md (or is the seed paper).
2. Every number (>= 10, or any percentage/decimal; years 1990-2030 and code spans
   skipped) is followed in its block by a [source] tag, and the number appears
   in one of the tagged files.
3. Weak links W1-W12 from writing_plan.md each appear as <!-- Wn -->.
4. Lists causal words for the reviewer, and counts [CHECK] marks.
Writes logs/13_proposal_check.log.
"""
import re, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
text = (root / "proposal.md").read_text()
out, fails = [], 0

# 1. citations
papers = set()
for m in re.finditer(r"^\*\*\d+\. (.+?) \((\d{4})\)\*\*", (root / "lit/papers.md").read_text(), re.M):
    papers.add((m.group(1).replace(" et al.", "").split(" & ")[0].strip(), m.group(2)))
papers.add(("Majzoubi", "2026"))
cite = re.compile(r"([A-Z][A-Za-z'-]+)(?: et al\.|\s+&\s+[A-Z][A-Za-z'-]+)?(?:,|\s\()\s?(\d{4})")
cites = sorted({(a, y) for a, y in cite.findall(text) if 1990 <= int(y) <= 2030})
bad = [c for c in cites if c not in papers]
out.append(f"citations found: {len(cites)}; not in lit/papers.md: {len(bad)}")
out += [f"  MISSING {a} {y}" for a, y in bad]
fails += len(bad)

# 2. numbers
body = re.sub(r"`[^`]*`", " ", re.sub(r"<!--.*?-->", " ", text))
blocks, cur = [], []
for line in body.splitlines():
    if not line.strip():
        if cur: blocks.append("\n".join(cur)); cur = []
    else:
        cur.append(line)
if cur: blocks.append("\n".join(cur))
num = re.compile(r"(?<![\w.§/-])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)(%| percent)?(?![\w])")
tag = re.compile(r"\[((?:[\w./-]+\.(?:md|log|csv|json))(?:;\s*[\w./-]+\.(?:md|log|csv|json))*)\]")
def variants(n, pct):
    v = {n, n.replace(",", "")}
    if pct:
        v |= {f"{n}%", f"{n} percent", f"0.{int(n):02d}" if n.isdigit() and int(n) < 100 else n}
    return v
checked = 0
for i, b in enumerate(blocks):
    tags = [(m.start(), m.group(1)) for m in tag.finditer(b)]
    nxt = blocks[i + 1] if i + 1 < len(blocks) else ""
    for m in num.finditer(b):
        n, pct = m.group(1), m.group(2)
        val = float(n.replace(",", ""))
        if not pct and (val < 10 or (1990 <= val <= 2030 and "," not in n)):
            continue
        if re.search(r"(p\.\s*|\bW|\bM|§)$", b[:m.start()]):
            continue
        checked += 1
        after = [t for pos, t in tags if pos > m.start()]
        if not after and nxt.startswith("Source:"):
            after = [t.group(1) for t in tag.finditer(nxt)]
        if not after:
            out.append(f"  NO SOURCE  {n}{pct or ''}  in: {b[max(0,m.start()-40):m.start()+20]!r}"); fails += 1; continue
        files = [f.strip() for f in after[0].split(";")]
        hay = " ".join((root / f).read_text(errors="ignore") for f in files if (root / f).exists())
        if not any(v in hay for v in variants(n, pct)):
            out.append(f"  NOT IN SOURCE  {n}{pct or ''}  -> {after[0]}"); fails += 1
out.insert(1, f"numbers checked: {checked}")

# 3. weak links
wl = sorted(set(re.findall(r"\| (W\d+) ", (root / "writing_plan.md").read_text())), key=lambda w: int(w[1:]))
missing = [w for w in wl if f"<!-- {w} -->" not in text]
out.append(f"weak links in writing_plan.md: {len(wl)}; missing in proposal: {len(missing)} {missing}")
fails += len(missing)

# 4. causal words and CHECK marks
causal = re.findall(r"[^.\n]*\b(causes?|caused|leads? to|effect of|drives?)\b[^.\n]*", text, re.I)
out.append(f"causal words found (for the reviewer): {len(causal)}")
out.append(f"[CHECK] marks: {text.count('[CHECK')}")
words = len(re.sub(r"<!--.*?-->", "", text).split())
out.append(f"words: {words:,} (about {words/450:.1f} pages at 450 words a page)")
out.append("PASS" if not fails else f"FAIL ({fails})")
(root / "logs/13_proposal_check.log").write_text("\n".join(out) + "\n")
print("\n".join(out)); sys.exit(1 if fails else 0)

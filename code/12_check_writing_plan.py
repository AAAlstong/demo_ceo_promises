"""Check writing_plan.md: every numbered point, milestone and weak link names a file that exists."""
import re, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
text = (root / "writing_plan.md").read_text()
pat = re.compile(r"(?:[\w.-]+/)*[\w.-]+\.(?:md|py|csv|log|json)")
lines = [l for l in text.splitlines()
         if re.match(r"^\d+\. ", l) or l.startswith("- M") or re.match(r"^\| W\d+", l)]
bad, missing = [], set()
for l in lines:
    files = pat.findall(l)
    if not files:
        bad.append(l[:70])
    for f in files:
        if not (root / f).exists():
            missing.add(f)
out = [f"points checked: {len(lines)}",
       f"points without a source file: {len(bad)}", *bad,
       f"named files missing: {len(missing)}", *sorted(missing)]
(root / "logs/12_writing_plan_check.log").write_text("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(1 if bad or missing else 0)

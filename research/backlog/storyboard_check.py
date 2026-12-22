#!/usr/bin/env python3
"""storyboard_check.py <film_dir> — gate for storyboard.md, run after check_script.py.

Shot rows are `| line_id | set | size | picture | fx / sound |` (one row = one shot, story order; a line may have several).
FAIL: a script line without a shot, an unknown line id, wrong order, a set that is not in the '## Sets' list (`key` in
backticks), an average shot over 6 s inside one line, two identical set+size shots three times in a row.
Prints shot count, median shot length, sizes, shots per set and the voice characters."""
import re, runpy, sys, statistics as st
from collections import Counter
from pathlib import Path
F = Path(sys.argv[1])
L = runpy.run_path(str(F / "lines.py"))["L"]
txt = (F / "storyboard.md").read_text()
ids = [l[1] for l in L]
sec = {l[1]: max(len(l[3].split()) / 163 * 60, 0 if l[2] == "N" else 1.75) + .3 for l in L}
SIZES = {"WIDE", "FULL", "MED", "CLOSE", "INSERT", "OTS", "TWO", "AERIAL", "LOW", "POV"}
m = re.search(r"^## Sets.*?\n(.*?)(?=^## )", txt, re.S | re.M)
sets = set(re.findall(r"^\W*`([\w]+)`", m[1], re.M)) if m else set()
rows, bad = [], []
for n, ln in enumerate(txt.splitlines(), 1):
    if not re.match(r"\| *c\d\d_", ln): continue
    c = [x.strip() for x in ln.strip().strip("|").split("|")]
    if len(c) != 5: bad.append(f"line {n}: {len(c)} cells, need 5"); continue
    rows.append(c)
    if c[0] not in sec: bad.append(f"line {n}: unknown id {c[0]}")
    if c[1].split(":")[0] not in sets: bad.append(f"line {n}: set {c[1]} not in '## Sets'")
    if c[2].split()[0] not in SIZES: bad.append(f"line {n}: size {c[2]}")
seen = Counter(r[0] for r in rows)
bad += [f"{i}: no shot" for i in ids if i not in seen]
order = [ids.index(r[0]) for r in rows if r[0] in sec]
bad += [f"order breaks at {rows[k][0]}" for k in range(1, len(order)) if order[k] < order[k - 1]]
lens = []
for i, k in seen.items():
    if i in sec:
        lens += [sec[i] / k] * k
        if sec[i] / k > 6: bad.append(f"{i}: {sec[i]/k:.1f} s per shot, split it")
for a, b, c in zip(rows, rows[1:], rows[2:]):
    if a[1] == b[1] == c[1] and a[2] == b[2] == c[2]: bad.append(f"{c[0]}: third {c[2]} in a row in {c[1]}")
print(f"== {F.name}: {len(rows)} shots, median {st.median(lens):.1f} s, longest {max(lens):.1f} s")
print("sizes:", dict(Counter(r[2].split()[0] for r in rows).most_common()))
print("sets:", dict(Counter(r[1].split(":")[0] for r in rows).most_common()))
print("unused sets:", sorted(sets - {r[1].split(":")[0] for r in rows}) or "none")
ch = Counter()
for l in L: ch[l[2]] += len(l[3])
print("characters:", dict(ch), "| cast", sum(v for k, v in ch.items() if k != "N"), "| all", sum(ch.values()))
print("\n".join("FAIL " + b for b in bad) or "OK: 0 FAIL")
sys.exit(bool(bad))

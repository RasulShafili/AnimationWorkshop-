#!/usr/bin/env python3
"""check_script.py <film_dir> [--premise LINE_ID] — script gate for story-longform films.

Loads <film_dir>/lines.py (L = [(chapter, id, speaker, text)], speaker "N" = narrator) and prints:
  stats (lines, words, est. minutes), long lines, narration/dialogue mix, speakers, chapter table,
  HOOK RULE v2 checks (story-longform SKILL.md), loop-answer positions from NOTES.md, style warnings.
Exit 1 if any FAIL (hook rules, loop answers outside 40-90 %). WARN lines never fail the run.

Time model (calibrated on hidden: 1,318 words -> real film 9:18): speech at 163 wpm, short dialogue padded
to 1.75 s, 0.43 s gap after each line, 1.5 s extra at each chapter change.
"""
import re, sys, runpy, argparse
from collections import Counter
from pathlib import Path

WPM = 163
GAP = 0.43
CHAPTER_GAP = 1.5
MIN_DIALOGUE = 1.75
LONG_WORDS = 22
NARR = {"N", "NARRATOR"}
STOP = set("""a an the of to in on at for and or but if you your yours we he she it they i was were is are be been had has
have what who why how when with his her their them this that my me do did does not no so as by from into out up""".split())
NUM_WORDS = set("""one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen
nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion trillion percent half""".split())
UNITS = re.compile(r"\b(tons?|kg|kilos?|kilograms?|pounds?|lbs?|metres?|meters?|km|kilometres?|miles?|feet|g|gs|degrees?|"
                   r"seconds?|minutes?|hours?|years?|percent|%|times|x)\b", re.I)
SCI = re.compile(r"\b(percent|%|times|x|per|earth'?s?|gravity|kg|kilograms?|km|degrees?|calories|atmospheres?|"
                 r"light[- ]years?|celsius|fahrenheit|average|scientists?|studies|study|research|body|brain|cells?)\b", re.I)
PREMISE_MAX = 22   # rule says ~0:20; estimate is +-2 s
PROMISE = re.compile(r"\b(by the end|stay to the end|until the end|at the end|before this (story|video) ends|"
                     r"by the time|will know|has to|have to|is going to|will (end|change|find|lose|have|cost)|one day|tonight)\b", re.I)

out, fails, warns = [], [], []
def p(s=""): out.append(s)
def FAIL(s): fails.append(s); p("  FAIL  " + s)
def WARN(s): warns.append(s); p("  WARN  " + s)
def OK(s): p("  ok    " + s)

def words(t): return re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-,.]*", t)
def wc(t): return len(words(t))
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
def mmss(s): return f"{int(s // 60)}:{int(s % 60):02d}"

def load(film):
    ns = runpy.run_path(str(film / "lines.py"))
    L = ns.get("L") or ns.get("LINES")
    if not L: sys.exit(f"no L in {film}/lines.py")
    return [tuple(x[:4]) for x in L], (ns.get("__doc__") or "")

def timeline(L):
    t, prev, rows = 0.0, None, []
    for ch, lid, spk, txt in L:
        if prev is not None and ch != prev: t += CHAPTER_GAP
        d = wc(txt) / WPM * 60
        if spk not in NARR: d = max(d, MIN_DIALOGUE)
        rows.append(dict(ch=ch, id=lid, spk=spk, txt=txt, t0=t, t1=t + d, w=wc(txt)))
        t += d + GAP; prev = ch
    return rows, t

def title_keys(doc):
    first = doc.strip().splitlines()[0] if doc.strip() else ""
    m = re.search(r"What If[^?—]*\??", first, re.I)
    ttl = m.group(0) if m else first
    keys = [norm(w) for w in ttl.split()[2:]]
    return ttl, [k for k in keys if k and k not in STOP]

def stem_hit(text, keys):
    ws = [norm(w) for w in text.split()]
    for k in keys:
        stem = k[:5] if len(k) > 5 else k
        if any(w.startswith(stem) or (len(w) >= 4 and k.startswith(w[:5])) for w in ws if w):
            return k
    return None

def numbers_in(t):
    n = len(re.findall(r"\d[\d,.]*", t))
    n += sum(1 for w in t.lower().replace("-", " ").split() if norm(w) in NUM_WORDS)
    return n

def notes_table(film):
    f = film / "NOTES.md"
    if not f.exists(): return None
    txt = f.read_text()
    m = re.search(r"^#+\s*Hook questions[^\n]*answered[^\n]*\n(.*?)(?=\n#|\n\s*\n[^|]|\Z)", txt, re.S | re.M | re.I)
    if not m: return None
    rows = []
    for line in m.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or set(cells[0]) <= set("-: ") or cells[0].lower() == "q": continue
        ids = re.findall(r"`([^`]+)`", cells[2])
        rows.append((cells[0], re.findall(r"`([^`]+)`", cells[1]), ids))
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film"); ap.add_argument("--premise", help="line id that states the premise (overrides detection)")
    ap.add_argument("--oldcast", action="store_true", help="film written before 2026-12-30: allow Ben, Omar and Rosie by name")
    ap.add_argument("--hook", default="v4", choices=["v2", "v3", "v4"], help="v4 (default since 2026-12-26, measured): no time jump back in the "
                    "first 2 min, no question list, somebody speaks or acts by 0:30; v3 (2026-12-20, Miko style): cold open in "
                    "the action, no spoken question list, one prophecy line; v2: mystery + >=3 spoken questions")
    a = ap.parse_args()
    film = Path(a.film).resolve()
    L, doc = load(film)
    rows, total = timeline(L)
    byid = {r["id"]: r for r in rows}
    allw = sum(r["w"] for r in rows)
    ttl, keys = title_keys(doc)

    p(f"== {film.name}: {ttl}")
    p(f"lines {len(rows)}   words {allw:,}   est. {mmss(total)} ({total/60:.1f} min @ {WPM} wpm + pauses)")

    # ---- long lines
    longl = [r for r in rows if r["w"] > LONG_WORDS]
    p(f"\nLong lines (> {LONG_WORDS} words): {len(longl)}")
    for r in sorted(longl, key=lambda r: -r["w"])[:8]:
        p(f"  {r['id']:<10} {r['w']:>3}w  {r['txt'][:90]}{'…' if len(r['txt']) > 90 else ''}")

    # ---- speaker mix
    nw = sum(r["w"] for r in rows if r["spk"] in NARR)
    p(f"\nNarration {nw/allw*100:.0f}% of words ({sum(r['spk'] in NARR for r in rows)} lines) · "
      f"dialogue {100-nw/allw*100:.0f}% ({sum(r['spk'] not in NARR for r in rows)} lines)")
    sc = Counter(r["spk"] for r in rows); swc = Counter()
    for r in rows: swc[r["spk"]] += r["w"]
    p("Speakers: " + "  ".join(f"{s} {sc[s]}/{swc[s]}w" for s, _ in sc.most_common()))

    # ---- chapters
    p("\nChapter   lines  words   %words   start   end")
    chs = []
    for r in rows:
        if not chs or chs[-1][0] != r["ch"]: chs.append([r["ch"], []])
        chs[-1][1].append(r)
    for ch, rs in chs:
        w = sum(r["w"] for r in rs)
        p(f"  {ch:<8}{len(rs):>5}{w:>7}{w/allw*100:>8.1f}%   {mmss(rs[0]['t0']):>5}  {mmss(rs[-1]['t1']):>5}")

    # ---- unnamed hero, new friends (owner 2026-12-30, new films only)
    if not a.oldcast:
        p("\nCAST (hero is only 'you'; friend and sibling new in every film)")
        ben = [r["id"] for r in rows if re.search(r"\bBen\b", r["txt"])]
        old = [r["id"] for r in rows if re.search(r"\b(Omar|Rosie)\b", r["txt"])]
        (FAIL if ben else OK)(f"the hero is called Ben in {len(ben)} lines" + (f": {', '.join(ben[:8])}" if ben else ""))
        (WARN if old else OK)(f"Omar/Rosie named in {len(old)} lines" + (f": {', '.join(old[:8])} (new friends in new films)" if old else ""))

    # ---- hook rule v3 (owner 2026-12-20, Miko style) / v2 (legacy)
    c01 = [r for r in rows if r["ch"] == rows[0]["ch"]]
    narr = [r for r in rows if r["spk"] in NARR]
    fn = narr[0] if narr else None
    if a.hook == "v4":
        p("\nOPENING RULE v4 (research/openings/OPENINGS_2026-12-26.md)")
        if not fn or fn["t0"] > 1.2: FAIL(f"first line at {mmss(fn['t0']) if fn else '—'} — speak at once")
        else: OK(f"opens with {fn['id']}: {fn['txt'][:70]}")
        jump = [r for r in rows if r["t0"] < 120 and r["spk"] in NARR and re.search(
            r"\b(second|minute|hour|day|night|week|month|year)s? (earlier|before that)\b|\blet'?s go back\b|\brewind\b|\bit all (started|began)\b", r["txt"], re.I)]
        if jump: FAIL("time jump back in the first 2 minutes: " + "; ".join(f"{r['id']} {mmss(r['t0'])} {r['txt'][:50]}" for r in jump) + " — our worst kind of line, go forward")
        else: OK("no time jump back in the first 2 minutes")
        q30 = [r for r in c01 if r["spk"] in NARR and "?" in r["txt"]]
        (FAIL if len(q30) >= 3 else WARN if q30 else OK)(f"{len(q30)} narrator questions in chapter 1 (no question list)")
        talk = [r for r in rows if r["t0"] < 30 and r["spk"] not in NARR]
        (OK if talk else WARN)("a character speaks before 0:30: " + (talk[0]["id"] if talk else "nobody; is there a visible reaction?"))
        p("  judge by eye: 15-30 s the first small scene has a RESULT; 30-60 s it causes the next problem; no two attempts with the same outcome")
    elif a.hook == "v3":
        p("\nHOOK RULE v3 (cold open, no question list, prophecy)")
        if not fn or fn["t0"] > 3:
            FAIL(f"first narration starts at {mmss(fn['t0']) if fn else '—'} (> 0:03) — open INSIDE the action")
        else:
            OK(f"cold open {fn['id']} at {fn['t0']:.1f}s: {fn['txt'][:70]}")
        q30 = [r for r in c01 if r["spk"] in NARR and "?" in r["txt"]]
        if len(q30) >= 3: FAIL(f"{len(q30)} narrator questions in the hook ({', '.join(r['id'] for r in q30)}) — v3: no question list")
        elif q30: WARN(f"{len(q30)} narrator question(s) in the hook — v3 prefers none (questions read as spoilers)")
        else: OK("no narrator question list in the hook")
        back = [r for r in rows if r["ch"] != rows[0]["ch"] and re.search(r"how you got here|back to (that|this) (night|moment|punch)|where (this|we) started", r["txt"], re.I)]
        (OK if back else WARN)("cold-open frame returns later: " + (back[0]["id"] if back else "no 'that's how you got here' line found"))
    else:
        p("\nHOOK RULE v2")
        if not fn or fn["t0"] > 5:
            FAIL(f"first narration starts at {mmss(fn['t0']) if fn else '—'} (> 0:05)")
        elif "?" in fn["txt"]:
            OK(f"first narration {fn['id']} at {fn['t0']:.1f}s asks: {fn['txt'][:70]}")
        elif rows[0]["spk"] not in NARR:
            WARN(f"first narration {fn['id']} at {fn['t0']:.1f}s is a statement, not a question")
        else:
            FAIL(f"film opens on a narrator statement ({fn['id']}) — rule v2: show the mystery, ask, don't tell")
        q20 = [r for r in rows if r["t0"] < 20 and "?" in r["txt"]]
        (OK if len(q20) >= 3 else FAIL)(f"{len(q20)} question lines before 0:20 ({', '.join(r['id'] for r in q20)}) — need >= 3")

    prem = None
    if a.premise:
        prem = byid.get(a.premise)
        if not prem: FAIL(f"--premise {a.premise} not in lines")
    else:
        for r in rows:
            if r["t0"] > 25: break
            if r["spk"] in NARR and "?" not in r["txt"] and stem_hit(r["txt"], keys):
                prem = r; break
    if prem and prem["t0"] <= PREMISE_MAX:
        OK(f"premise {prem['id']} at {mmss(prem['t0'])}: {prem['txt'][:70]}")
    elif prem:
        FAIL(f"premise {prem['id']} at {mmss(prem['t0'])} (> 0:{PREMISE_MAX})")
    elif not a.premise:
        FAIL(f"no narration statement by 0:20 matching title words {keys} (pass --premise ID if it's phrased differently)")

    prom = [r for r in c01 if r["spk"] in NARR and PROMISE.search(r["txt"])]
    (OK if prom else FAIL)(f"ending-promise line in {rows[0]['ch']}: " +
                           (f"{prom[-1]['id']}: {prom[-1]['txt'][:70]}" if prom else "none found"))
    p(f"  info  hook chapter ends {mmss(c01[-1]['t1'])}; questions in it: {sum('?' in r['txt'] for r in c01)}")

    # ---- loops from NOTES.md
    p("\nLOOPS (NOTES.md 'Hook questions — where each is answered', answers must land 40-90 %)")
    tab = notes_table(film)
    if tab is None:
        WARN("no 'Hook questions — where each is answered' table in NOTES.md — add one (Q | asked | answered | %)")
    for q, asked, ans in tab or []:
        if not ans: WARN(f"{q[:50]}: no answer id"); continue
        bad = [i for i in asked + ans if i not in byid]
        if bad: FAIL(f"{q[:50]}: unknown ids {bad}"); continue
        r = byid[ans[0]]; pct = r["t0"] / total * 100
        if asked and byid[asked[0]]["t0"] >= r["t0"]:
            FAIL(f"{q[:50]}: answered ({ans[0]}) before it is asked"); continue
        (OK if 40 <= pct <= 90 else FAIL)(f"{q[:55]:<55} {ans[0]:<9} {pct:5.1f} %  ({mmss(r['t0'])})")

    # ---- style warnings (never fail)
    p("\nSTYLE (warnings only)")
    for r in narr:
        n = numbers_in(r["txt"]); u = len(UNITS.findall(r["txt"])); sc = len(SCI.findall(r["txt"]))
        if (n >= 2 and sc >= 1) or (n >= 4 and u >= 2):
            WARN(f"fact-card? {r['id']}: {n} numbers/{u} units/{sc} science words — {r['txt'][:70]}")
    run = []
    for r in narr:
        fw = norm(r["txt"].split()[0]) if r["txt"].split() else ""
        if run and run[-1][0] == fw: run.append((fw, r["id"]))
        else:
            if len(run) >= 3 and run[0][0] not in {"he", "she", "ben"}:
                WARN(f"{len(run)} narration lines in a row start with '{run[0][0]}': {run[0][1]}..{run[-1][1]}")
            run = [(fw, r["id"])]
    starts = Counter(norm(r["txt"].split()[0]) for r in narr if r["txt"].split())
    for w, c in starts.most_common(3):
        if c >= 4 and c / max(1, len(narr)) > 0.18 and w not in {"he", "she", "ben"}:
            WARN(f"'{w.capitalize()}' starts {c}/{len(narr)} narration lines")
    lst = re.compile(r"\b(\w+(?: \w+)?), (\w+(?: \w+)?),? and (\w+)", re.I)
    for r in narr:
        for sent in re.split(r"(?<=[.!?])\s+", r["txt"]):
            m = lst.search(sent)
            if m and m.start() > 0 and not re.match(r"^(but|and|so)\b", sent, re.I):
                WARN(f"list of 3+ in narration {r['id']}: {sent[:70]}")

    p(f"\nRESULT: {len(fails)} FAIL, {len(warns)} WARN")
    print("\n".join(out))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()

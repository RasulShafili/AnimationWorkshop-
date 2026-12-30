#!/usr/bin/env python3
"""Choose the helper for a job from its difficulty and every helper's 5-hour and weekly limit (owner's rule, 2026-12-30).

  python3 -I tools/pick_agent.py table                      all helpers, limits, score
  python3 -I tools/pick_agent.py kind JOB.txt               prints "codex" or "hesab4" (best helper for this job now)
  python3 -I tools/pick_agent.py take JOB.txt NAME          reserves the best Codex seat (.cxbusy file), prints its home; empty = wait

Difficulty = line "LEVEL: hard|normal|easy" in the job file (default normal). "NEEDS: codex" = never the Claude account (thumbnails: image tool).
1. A helper must have enough of its 5-hour window left for that difficulty (NEED).
2. Among those, first the one whose limit would expire unused: much left and close to its reset.
3. If nobody has enough, the free seat with the most 5-hour quota (at least MIN %) takes it; the relay continues elsewhere when it is cut off.
"""
import fcntl, glob, json, os, re, subprocess, sys, time
from datetime import datetime
A = "/home/rasul/Desktop/Animations"; R = A + "/research"; H = "/home/rasul"
NEED = {"codex": {"hard": 40, "normal": 20, "easy": 8}, "hesab4": {"hard": 60, "normal": 35, "easy": 15}}   # % of the 5 h window
MIN = 8; NOW = time.time()


def future(path):
    try: return float(open(path).read().strip()) > NOW
    except (OSError, ValueError): return False


def codex(home):
    """(5 h free %, its reset, week free %, its reset) from the newest session that has numbers"""
    fs = sorted(glob.glob(home + "/sessions/*/*/*/*.jsonl"), key=os.path.getmtime, reverse=True)[:8]
    for f in fs:
        m = re.findall(r'"primary":(\{[^}]*\}),"secondary":(\{[^}]*\})', open(f, errors="ignore").read()[-400000:])
        if m:
            out = []
            for v in map(json.loads, m[-1]):
                over = v["resets_at"] <= NOW                         # window is over: full again
                out += [100. if over else 100. - v["used_percent"], NOW + v["window_minutes"] * 60 if over else v["resets_at"]]
            return out
    return None


def hesab4():
    """`claude -p /usage`, kept for 5 minutes"""
    c = R + "/.usage_hesab4.txt"
    if not os.path.exists(c) or NOW - os.path.getmtime(c) > 300:
        try:
            t = subprocess.run(["claude", "-p", "--no-chrome", "--strict-mcp-config", "/usage"], stdin=subprocess.DEVNULL, timeout=60,
                               capture_output=True, text=True, env={**os.environ, "CLAUDE_CONFIG_DIR": H + "/.claude-hesab4"}).stdout
        except (OSError, subprocess.TimeoutExpired): t = ""
        open(c, "w").write(t)
    t = open(c).read(); out = []
    for key, span in (("Current session", 5 * 3600), ("Current week", 7 * 86400)):
        m = re.search(key + r"[^\n]*?(\d+)% used(?:[^\n]*?resets ([A-Z][a-z]{2} \d+(?:, \d{4})?), (\d+)(?::(\d+))?([ap]m))?", t)
        if not m: return None
        end = NOW + span
        if m[2]:
            day = m[2] if "," in m[2] else f"{m[2]}, {datetime.now().year}"
            end = datetime.strptime(f"{day} {m[3]}:{m[4] or '00'} {m[5]}", "%b %d, %Y %I:%M %p").timestamp()
        out += [100. - int(m[1]), end] if end > NOW else [100., NOW + span]
    return out


def helpers():
    rows = []
    for home in [H + "/.codex"] + sorted(glob.glob(H + "/.codex-seat*")):
        if os.path.exists(home + "/auth.json"):
            k = os.path.basename(home)
            rows.append(("codex", k, home, future(f"{R}/cxlimit_{k}.txt"), os.path.exists(f"{R}/.cxbusy_{k}"), codex(home)))
    if os.path.isdir(H + "/.claude-hesab4"):
        rows.append(("hesab4", "hesab4", "", future(R + "/limit_hesab4.txt"), os.path.exists(R + "/.cxbusy_hesab4"), hesab4()))
    return rows


def score(u):
    """>1 = this quota is being used too slowly and would partly expire unused"""
    if not u: return 0.
    f, fr, w, wr = u
    return f / 100 / max(.05, (fr - NOW) / 18000) + w / 100 / max(.05, (wr - NOW) / 604800)


def choose(level, kinds):
    free = [r for r in helpers() if r[0] in kinds and not r[3] and not r[4] and not (r[5] and r[5][2] < 3)]
    good = [r for r in free if r[5] and r[5][0] >= NEED[r[0]][level]]
    if good: return max(good, key=lambda r: score(r[5]))
    some = [r for r in free if r[0] == "codex" and (not r[5] or r[5][0] >= MIN)]
    return max(some, key=lambda r: r[5][0] if r[5] else MIN) if some else None


def level(job):
    m = re.search(r"^LEVEL: *(hard|normal|easy)\b", open(job).read(), re.M)
    return m[1] if m else "normal"


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "table"
    if cmd == "table":
        for _, k, _, lim, busy, u in helpers():
            t = f"5h {u[0]:3.0f}% left, reset {time.strftime('%H:%M', time.localtime(u[1]))} | week {u[2]:3.0f}% left, reset {time.strftime('%d.%m %H:%M', time.localtime(u[3]))} | score {score(u):.2f}" if u else "no numbers"
            print(f"{k:13s} {t}{'  LIMIT' if lim else ''}{'  busy' if busy else ''}")
    elif cmd == "kind":
        only = re.search(r"^NEEDS: *codex\b", open(sys.argv[2]).read(), re.M)      # pictures: only Codex has the image tool
        r = choose(level(sys.argv[2]), ("codex",) if only else ("codex", "hesab4")); print(r[0] if r else "codex")
    elif cmd == "take":
        with open(R + "/.pick.lock", "w") as lock:                   # two relays never take the same seat
            fcntl.flock(lock, fcntl.LOCK_EX)
            r = choose(level(sys.argv[2]), ("codex",))
            if r: open(f"{R}/.cxbusy_{r[1]}", "w").write(sys.argv[3] + "\n"); print(r[2])


main()

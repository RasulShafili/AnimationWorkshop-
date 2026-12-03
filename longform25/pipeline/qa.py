#!/usr/bin/env python3
"""Automatic QA for a longform25 project (pipeline 2026-12-03). Replaces hand-made still sheets.
  python3 pipeline/qa.py <project_dir> [shot names or index ranges like 10-25] [--sp 6]
Writes <project>/out/qa/sheet_NN.jpg (2×2 at 960 px: 2 frames per shot at 15 % and 85 %, labelled) and qa/report.txt with
automatic flags:
  LONG    shot > 9 s (split it; house style ~10 cuts/min)
  STATIC  the two frames are nearly identical (no push-in, no motion) and the shot is > 4 s
  FLAT    frame almost one colour (camera inside a wall/head, empty set, missing background)
  DARK    mean brightness < 18 (lost in YouTube dark mode)
  EDGE    a black border column/row (camera left the set)
Flags are hints; the sheets must still be read by eye with the checklist in the cartoon-longform skill."""
import os, sys, json
from multiprocessing import get_context
D = os.path.abspath(sys.argv[1]); os.chdir(D); sys.path.insert(0, D)
from core import *                               # noqa (project engine)
from PIL import Image, ImageDraw, ImageFont, ImageStat
import numpy as np
SP = int(sys.argv[sys.argv.index("--sp") + 1]) if "--sp" in sys.argv else 6
args = [a for a in sys.argv[2:] if not a.startswith("--") and not (sys.argv[sys.argv.index(a) - 1] == "--sp")]
Q = f"{O}/qa"; os.makedirs(Q, exist_ok=True)
FNT = ImageFont.truetype("/home/rasul/.local/share/fonts/MontserratXB.ttf", 22) if os.path.exists("/home/rasul/.local/share/fonts/MontserratXB.ttf") else None


def want(k, nm):
    if not args: return True
    for a in args:
        if a == nm or a == str(k) or (a.endswith('*') and nm.startswith(a[:-1])): return True
        if "-" in a and a.replace("-", "").isdigit():
            x, y = map(int, a.split("-"))
            if x <= k <= y: return True
    return False


def job(k):
    if not SHOTS: load_shots()
    st, fn, nm = SHOTS[k]; en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]; out = []
    for q in (.15, .85):
        im = to_pil(render_frame(st + (en - st) * q)).convert("RGB").resize((960, 540)); p = f"{Q}/f{k:03d}_{int(q * 100)}.jpg"; im.save(p, quality=86); out.append(p)
    a, b = (np.asarray(Image.open(p).convert("L").resize((240, 135)), dtype=float) for p in out)
    flags = []
    if en - st > 9: flags.append(f"LONG {en - st:.1f}s")
    if np.abs(a - b).mean() < 1.2 and en - st > 4: flags.append("STATIC")
    for x in (a, b):
        if x.std() < 9: flags.append("FLAT"); break
    if min(a.mean(), b.mean()) < 18: flags.append("DARK")
    for x in (a, b):
        if min(x[:, :3].mean(), x[:, -3:].mean(), x[:3].mean(), x[-3:].mean()) < 3: flags.append("EDGE"); break
    return k, nm, st, en, out, flags


if __name__ == "__main__":
    [os.remove(f"{Q}/{x}") for x in os.listdir(Q) if x.startswith("sheet_")]
    load_shots(); ks = [k for k, (st, fn, nm) in enumerate(SHOTS) if want(k, nm)]
    if SP <= 1: res = sorted(map(job, ks))
    else:
        with get_context("fork").Pool(SP) as pool: res = sorted(pool.map(job, ks))
    cells = []
    for k, nm, st, en, out, flags in res:
        for j, p in enumerate(out): cells.append((Image.open(p), f"{k:03d}{'ab'[j]} {nm}  {st:.1f}s +{en - st:.1f}  {' '.join(flags)}", bool(flags)))
    for s in range(0, len(cells), 4):
        sh = Image.new("RGB", (1920, 1080)); d = ImageDraw.Draw(sh)
        for i, (im, lb, bad) in enumerate(cells[s:s + 4]):
            x, y = (i % 2) * 960, (i // 2) * 540; sh.paste(im, (x, y)); d.rectangle((x, y, x + 960, y + 30), fill=(0, 0, 0)); d.text((x + 8, y + 3), lb, fill=(255, 90, 90) if bad else (255, 230, 80), font=FNT)
        sh.save(f"{Q}/sheet_{s // 4:02d}.jpg", quality=85)
    n = len(SHOTS); mins = G["total"] / 60
    with open(f"{Q}/report.txt", "w") as fo:
        fo.write(f"{n} shots in {mins:.2f} min = {n / mins:.1f} cuts/min (target ~10)\n")
        for k, nm, st, en, out, flags in res:
            if flags: fo.write(f"{k:03d} {nm:22s} {st:7.1f}s  {' '.join(flags)}\n")
    print(open(f"{Q}/report.txt").read()); print(len(cells) // 4 + 1, "sheets in", Q)

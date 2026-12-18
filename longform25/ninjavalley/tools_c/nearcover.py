"""V2b: feet hidden by the NEAR layer (ground baked in near → drawn over the cast → people sunk in the grass).
For every recorded floor point (rec pickle) of a non-sitting char: alpha of the stage's near layer just above the
floor point (y-6 and y-.1*Hw). Prints per shot the share of frames where the feet are covered.
python3 tools_c/nearcover.py out/qa_v2b/rec_v1.pkl"""
import os, pickle, sys
from collections import defaultdict
from pathlib import Path
FILM = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(FILM.parents[0] / "pipeline"), str(FILM.parents[0] / "ifn"), str(FILM)]
os.chdir(FILM)
import sets as S
recs, _ = pickle.load(open(sys.argv[1], "rb"))
hit = defaultdict(lambda: [0, 0, set(), None])
cache = {}
for r in recs:
    st = r["stage"]
    if st not in cache:
        try:
            cache[st] = S.layers(st)["near"].getchannel("A")
        except Exception:
            cache[st] = None
    A = cache[st]
    if A is None:
        continue
    for ch in r["chars"]:
        if ch.get("layer") or ch.get("sit") or ch.get("air"):
            continue
        sx, sy = ch["floor"]
        if not (-40 < sx < 1960 and 0 < sy < 1090):
            continue
        x, y = ch["w_floor"]
        h = hit[(r["shot"], ch["key"])]; h[1] += 1; h[3] = (round(x), round(y)); h[2].add(st)
        xi = int(min(max(x, 0), 2399))
        a1 = A.getpixel((xi, int(min(max(y - 6, 0), 1349))))
        a2 = A.getpixel((xi, int(min(max(y - .1 * ch["Hw"], 0), 1349))))
        if a1 > 200 and a2 > 200:
            h[0] += 1
for (sid, who), (n, tot, st, xy) in sorted(hit.items()):
    if n / tot > .3:
        print(f"{sid:<12} {who:<10} {n}/{tot} covered  at {xy}  {','.join(st)}")

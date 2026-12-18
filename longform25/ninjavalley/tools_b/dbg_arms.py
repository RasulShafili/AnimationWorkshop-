"""Print arm geometry (Hs units, relative to the shoulder) + motionqa elbow verdict for frames of a move.
python3 tools_b/dbg_arms.py <move> <frame> [frame ...] [--who NAME]"""
import sys; from pathlib import Path
H = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(H), str(H.parent / "ifn")]
import cairo, nv_moves as MV, cast as CA, motionqa as MQ
sys.path.insert(0, str(H / "tools_b")); import test_moves as TM
name = sys.argv[1]; who = sys.argv[sys.argv.index("--who") + 1] if "--who" in sys.argv else "BEN"
frs = [int(a) for a in sys.argv[2:] if a.isdigit()]; D = -1 if "--L" in sys.argv else 1
stage, x, floor, hk, cam = TM.CFG[name]; h = CA.height("BEN", stage) * hk
for fr in frs:
    m = MV.MOVES[name](fr / 30, x, floor, h, d=D, stage=stage)
    sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10); c = cairo.Context(sf); rigs = {}
    MV.play(c, m, rigs); r = rigs[who]; Hs = r["h"]
    e = [x_ for x_ in m["cast"] if x_["who"] == who][0]
    print(fr, "reach", {k: tuple(round(v, 3) for v in t) for k, t in e["pose"].get("reach", {}).items()},
          "face", round(r.get("face", 0), 2), MQ._elbow_issue(r.get("arms", []), r.get("face", 0), r["head"][1], Hs))
    for lab, a in zip("lr", r.get("arms", [])):
        print("   ", lab, [tuple(round((v - o) / Hs, 3) for v, o in zip(q, a[0])) for q in a[1:3]], "front" if a[3] else "behind")

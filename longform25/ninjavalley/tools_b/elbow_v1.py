"""Run ELBOW_BACKWARD on the v1 rig records (out/qa_v2b/rec_v1.pkl, stride 6) -> out/qa_v2a/elbow_v1.txt"""
import sys, pickle, collections; from pathlib import Path
H = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(H), str(H.parent / "ifn")]
import motionqa as MQ
recs, shots = pickle.load(open(H / "out/qa_v2b/rec_v1.pkl", "rb"))
by = collections.defaultdict(list); nback = 0
for r in recs:
    if not r: continue
    for ch in r["chars"]:
        if "arms" not in ch: continue
        nback += bool(ch.get("back"))
        fb = (ch.get("face", 0) or 0) if (ch.get("yaw") is not None or ch["name"] == "BEN") else 0.
        hs = MQ.elbow_backward(ch["arms"], fb, ch["Hs"], ch.get("back", False), down=MQ.torso_down(ch))
        for i, deg, why in hs:
            by[r["shot"]].append((r["frame"], ch["name"], why))
out = H / "out/qa_v2a"; out.mkdir(exist_ok=True)
with open(out / "elbow_v1.txt", "w") as f:
    for s in sorted(by):
        whos = collections.Counter(n for _, n, _ in by[s])
        f.write(f"{s}: {len(by[s])} hits {dict(whos)} e.g. f{by[s][0][0]} {by[s][0][1]} {by[s][0][2]}\n")
print(len(recs), "records,", sum(map(len, by.values())), "hits in", len(by), "shots; back-flag", nback)

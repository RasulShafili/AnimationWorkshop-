"""Run autoqa over every money storyboard panel (text report, no images)."""
import os, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.path.insert(0, f"{D}/../money")
import ifnlib as I, autoqa as Q, storyboard as S
Q.watch(I, S, heights=S.HT)
WIDE = {"c09"}; HUG = {"c07b": {("OWEN", "MOM")}}
bad = 0
for sid, title, emo, fn in S.PANELS:
    Q.begin(sid, wide=sid in WIDE, allow_touch=HUG.get(sid, ()))
    S.render(fn, 1, sid)
    for code, msg in Q.end():
        print(f"{sid:5} {code:12} {msg}"); bad += 1
print("issues:", bad)

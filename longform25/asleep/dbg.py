import sys, traceback
from core import *
load_shots()
for k, (st, fn, nm) in enumerate(SHOTS):
    en = SHOTS[k + 1][0] if k + 1 < len(SHOTS) else G["total"]
    for q in (.15, .85):
        try: render_frame(st + (en - st) * q)
        except Exception as e:
            tb = traceback.extract_tb(e.__traceback__)
            fr = [f for f in tb if 'sh_' in f.filename or 'kit.py' in f.filename][-1:] 
            print(nm, q, type(e).__name__, e, [(f.filename.split('/')[-1], f.lineno, f.line) for f in fr], tb[-1].name, tb[-1].lineno); break
print("shots", len(SHOTS))

"""list shots whose action has no painter + shots that still mention HANA in their painter source"""
import sys, inspect
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F
F.load(str(HERE))
import filmkit.core as CORE
import shots as S
for s in CORE.registry().shots:
    fn = S.ACT.get(s.action)
    if fn is None:
        print("NOPAINTER", s.id, s.action, round(s.duration, 2)); continue
    src = inspect.getsource(fn)
    if "HANA" in src or "broom" in src:
        print("HANA", s.id, s.action)

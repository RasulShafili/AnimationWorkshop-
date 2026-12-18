"""print shot id, action, duration (s) for shots whose id/action starts with any prefix"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent / "pipeline"))
from filmkit import film as F
F.load(str(HERE))
import filmkit.core as CORE
for s in CORE.registry().shots:
    if any(s.id.startswith(p) or s.action.startswith(p) for p in sys.argv[1:]):
        print(f"{s.id:14s} {s.action:22s} {s.duration:5.2f}  start {s.start/30:6.1f}")

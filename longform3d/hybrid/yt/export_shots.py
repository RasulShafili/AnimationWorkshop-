"""Freeze just the shot metadata needed by Blender and Colab."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FILM = HERE.parents[2] / "longform25" / "youtuber"
sys.path.insert(0,str(FILM))
from ycore import registry

shots = []
for shot in registry().shots:
    chapter = shot.line["ch"]
    if chapter in {"c01","c02"}:
        shots.append({key:getattr(shot,key) for key in ("id","start","stop","stage","action","drift")})
        shots[-1]["chapter"] = chapter
# Continue the last c02 camera for the 60-second review. The authored cut list is unchanged.
shots[-1]["preview_stop"] = 1800
(HERE/"shots.json").write_text(json.dumps(shots,indent=2)+"\n")

"""Render one local recipe, then exit so Blender releases its memory."""
from pathlib import Path
import json
import sys

OUT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0,str(OUT.parents[2]/'longform3d/hybrid/lib'))
from hybrid import shot

names = sys.argv[sys.argv.index('--')+1:]
if len(names) != 1:
    raise SystemExit('Supply one local recipe per Blender process')
path = OUT/'review_configs'/f'{names[0]}.json'
print('PROOF',path.stem,flush=True)
shot(**json.loads(path.read_text()))

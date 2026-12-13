"""Check each demo's saved marks against an independent perspective projection."""
import json
from pathlib import Path
import sys

import numpy as np

sys.dont_write_bytecode = True
out = Path(__file__).resolve().parent
from proof import hybrid

for room, mark in (('bedroom','rug_back'),('bridge','pier_3')):
    recipe = json.loads((out/'review_configs'/f'{room}_demo.json').read_text())
    meta = json.loads((Path(recipe['out'])/'marks.json').read_text())
    width,height = recipe['res']
    focal = recipe['lens']*width/36
    target = np.array(meta['world_marks'][mark])
    worst = 0.0
    positions = []
    assert len(meta['frames']) == recipe['frames']
    for frame in range(1,recipe['frames']+1):
        values = hybrid.camera_pose(recipe['camera_keys'],frame)
        eye, aim = np.array(values[:3]), np.array(values[3:])
        forward = aim-eye
        forward /= np.linalg.norm(forward)
        right = np.cross(forward,(0,0,1))
        right /= np.linalg.norm(right)
        up = np.cross(right,forward)
        offset = target-eye
        scale = focal/(offset@forward)
        x = width/2+(offset@right)*scale
        y = height/2-(offset@up)*scale
        actual = meta['frames'][str(frame)][mark]
        worst = max(worst,*(abs(actual[key]-value) for key,value in
                            (('x',x),('y',y),('scale',scale))))
        positions.append((x,y))
    move = np.linalg.norm(np.subtract(positions[-1],positions[0]))
    assert move > 5 and worst < .015, (room,move,worst)
    print(f'{room}: {len(positions)} marks at {target.tolist()}, '
          f'{move:.1f}px of camera-induced motion, maximum projection error {worst:.5f}px')

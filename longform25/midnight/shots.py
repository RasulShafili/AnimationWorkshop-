"""Chapter loader and coin transition, keyed by incoming action."""
from filmkit.chapters import *
from filmkit import chapters, core
from functools import lru_cache
import mn_kit as kit

@lru_cache(maxsize=1)
def _last(frame):
    from filmkit.lib import _surface
    return _surface(core.render_frame(frame).convert("RGBA"))[0]

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    direction=kit.ROLLS.get(shot.action)
    if not direction or shot.start<=0 or u>=.35: return
    if c.get_target().get_width()!=core.W: return  # QA records only this shot's rigs
    kit.ROLL(c,u,_last(shot.start-1))

def move(camera,shot,u):
    # The promise is the same centred composition on all three visits.
    if shot.camera==kit.PROMISE_CAM:
        camera=dict(camera,cx=shot.camera[0],z=shot.camera[2]*(1+.017*u))
    return chapters.move(camera,shot,u)

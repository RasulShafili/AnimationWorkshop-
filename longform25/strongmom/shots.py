"""Chapter loader and ticket transition."""
from filmkit.chapters import *
from filmkit import chapters, core
from functools import lru_cache
import sm_kit as kit

@lru_cache(maxsize=1)
def _last(frame):
    from filmkit.lib import _surface
    return _surface(core.render_frame(frame).convert("RGBA"))[0]

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    direction=shot.action in kit.TEARS
    if not direction or shot.start<=0 or u>=.35: return
    if c.get_target().get_width()!=core.W: return  # QA records only this shot's rigs
    kit.TEAR(c,u,_last(shot.start-1))

def move(camera,shot,u):
    # The jar is the same centred composition on all three visits.
    if shot.camera==kit.JAR_CAM:
        camera=dict(camera,cx=shot.camera[0],z=shot.camera[2]*(1+.025*u))
    if shot.action=='reveal_1':
        # recut opening (starts at .9 s): tight on Ben, the car and Mom, back to the wide view by "home"
        k=min(1,max(0,(u-1.45)/1.25)); k=1-k*k*(3-2*k)
        camera=dict(camera,cx=camera['cx']-200*k,cy=camera['cy']+20*k,z=camera['z']*(1+.24*k))
    return chapters.move(camera,shot,u)

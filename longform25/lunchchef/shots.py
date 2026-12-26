"""Filmkit discovers the chapter files present in this checkout."""
from functools import lru_cache
from filmkit.chapters import *
from filmkit import chapters,core
import lc_kit as q

@lru_cache(1)
def _previous(f):
    from filmkit.lib import _surface
    return _surface(core.render_frame(f).convert('RGBA'))[0]

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    q.world(c,shot.line,shot.stage,**q.GRADES.get(shot.action,{}))
    first=shot.id in {q.cast.FIRST[f'c{i:02}']+'_01' for i in (*range(2,11),13)}
    if (first or shot.action in q.SHUTTERS) and shot.start>0 and u<.4:
        prev=_previous(shot.start-1) if u<.2 and c.get_target().get_width()==core.W else None
        q.shutter(c,u,prev)

def move(camera,shot,u):
    if shot.action in q.LOCKED:
        return dict(camera,cx=shot.camera[0],cy=shot.camera[1],z=shot.camera[2])
    if shot.action in q.PUSH:
        camera=dict(camera,cx=shot.camera[0],cy=shot.camera[1],z=shot.camera[2]*(1+.025*u))
    return chapters.move(camera,shot,u)

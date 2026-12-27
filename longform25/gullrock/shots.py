"""Filmkit imports each available shots_cNN module once."""
from filmkit.chapters import *
from filmkit import chapters
import gr_kit as q
from functools import lru_cache

@lru_cache(1)
def _previous(frame):
    from filmkit import core
    from filmkit.lib import _surface
    before=core.registry().at(frame)
    if before.action.startswith('todo_'):return None
    return _surface(core.render_frame(frame,before).convert('RGBA'))[0]

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    q.world(c,shot.line,shot.stage,**q.GRADES.get(shot.action,{}))
    lid=shot.line['id']
    first=lid in q.cast.FIRST.values() and shot.id==lid+'_01' and lid[:3]!='c01'
    if u<.4 and (first or shot.action in q.SHUTTERS):
        opening=lid[:3]=='c13'
        prev=_previous(shot.start-1) if not opening and shot.start and c.get_target().get_width()==1920 else None
        q.shutter(c,u,opening,prev)

def move(camera,shot,u):
    if shot.action in q.RHYMES or shot.stage.startswith('gr_seawall+long') and shot.camera[2]<.9:
        x,y,z=shot.camera
        return dict(camera,cx=x,cy=y,z=z*(1+.035*min(1,u/shot.duration)))
    if shot.action in q.PUSH:
        x,y,z=shot.camera
        camera=dict(camera,cx=x,cy=y,z=z*(1+.025*u))
    return chapters.move(camera,shot,u)

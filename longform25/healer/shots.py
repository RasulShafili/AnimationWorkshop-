"""Filmkit discovers every existing shots_cNN module."""
import he_kit as q
from filmkit import chapters
from filmkit.chapters import *

def move(camera,shot,u):
    push,pan,_=q.MOVES.get(shot.action,(False,None,False))
    if push or pan:
        x,y,z=shot.camera
        dx,dy=pan or (0,0)
        k=u/shot.duration
        camera=dict(camera,cx=x+k*dx,cy=y+k*dy,z=z*(1+.025*u if push else 1))
    return chapters.move(camera,shot,u)

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    q.world(c,shot.line,shot.stage,shot.action in q.MEMORIES)
    if q.MOVES.get(shot.action,(0,0,False))[2]:q.transition(c,u)

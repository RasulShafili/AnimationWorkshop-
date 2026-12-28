"""Import registrations before filmkit discovers the available chapters."""
import dr_kit as q
from filmkit.chapters import *
from filmkit import chapters

def move(camera,shot,u):
    if shot.action in q.MOVES:
        (dx,dy),push=q.MOVES[shot.action]
        x,y,z=shot.camera
        p=min(1,u/shot.duration)
        camera=dict(camera,cx=x+dx*p,cy=y+dy*p,z=z*(1+push*u))
    return chapters.move(camera,shot,u)

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    q.world(c,shot.line,shot.stage)
    if shot.action in q.TURNS:q.turn(c,u)

# A fresh newfilm scaffold references a nonexistent c01_b1. Ignore only
# those two stock rows until the opening builder replaces the file.
for module in chapters.CH:
    if module.__name__.endswith('_shots_c01'):
        module.CUTS=[row for row in module.CUTS if not (
            row[0] in ('c01_n1','c01_b1') and row[1] and
            row[1][0][3] in ('c01_ben_walks_in','c01_ben_talks'))]

"""Port Gladys: register the sets and the kit first, then the chapters."""
import si_kit as q
from filmkit.chapters import *
from filmkit import chapters
move,_overlay=q.kit_move,chapters.overlay

def overlay(c,shot,u,t,camera):
    _overlay(c,shot,u,t,camera)
    q.kit_overlay(c,shot,u,t,camera)

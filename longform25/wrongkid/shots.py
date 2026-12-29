"""Snowford: register the sets and the kit first, then the chapters."""
import wk_kit as q
from filmkit.chapters import *
from filmkit import chapters
move,_overlay=q.kit_move,chapters.overlay

def overlay(c,shot,u,t,camera):
    _overlay(c,shot,u,t,camera)
    q.kit_overlay(c,shot,u,t,camera)

# Keep the newfilm demo out of partial timelines until chapter one lands.
chapters.CH[:]=[m for m in chapters.CH if m.__name__.split('_')[-1] in
                {f'c{i:02}' for i in range(1,9)} and not hasattr(m,'c01_nobody_looks')]

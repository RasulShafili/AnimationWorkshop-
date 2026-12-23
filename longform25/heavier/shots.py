"""Chapter loader and scale-needle transition, keyed by incoming action."""
from filmkit.chapters import *
from filmkit import chapters, core
from functools import lru_cache
import hv_kit as kit

@lru_cache(maxsize=1)
def _last(frame):
    from filmkit.lib import _surface
    return _surface(core.render_frame(frame).convert("RGBA"))[0]

def overlay(c,shot,u,t,camera):
    chapters.overlay(c,shot,u,t,camera)
    direction=kit.SWEEPS.get(shot.action)
    if not direction or shot.start<=0 or u>=.4 or shot.line["id"].startswith("c07"): return
    if c.get_target().get_width()!=core.W: return  # QA records only this shot's rigs
    kit.sweep(c,u,_last(shot.start-1),direction=="back")

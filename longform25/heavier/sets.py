"""Storyboard keys and live layers. Import once before accessing the crossing."""
import cast
from filmkit.lib import SL
import hv_places as P
import hv_gorge as G

G.K = cast.CrossingCast()
G.puller.cache_clear()
G.passenger.cache_clear()
MISSING = {}

def stage(key):
    if key.startswith("gorge"):
        key=G.resolve(key)
    if SL.parse(key)[0] not in SL.S.DRAW:
        MISSING[key]="living_room:day"
        return MISSING[key]
    return key

def bake(key):
    return SL.bake(stage(key))

def live(s,**options):
    return (G if s.stage.startswith("hv_gorge_") else P).live(s,**options)

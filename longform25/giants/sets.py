"""Giants plates and live layers."""
import cast
import gi_places as P
from filmkit.lib import SL
def stage(key):
    if SL.parse(key)[0] not in SL.S.DRAW:raise KeyError(key)
    return key
def bake(key):return SL.bake(stage(key))
live=P.live

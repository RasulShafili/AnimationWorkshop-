"""Register Saltby before chapters resolve camera names."""
from filmkit.lib import SL
import dr_people
import dr_harbour as H
import dr_town as B

def stage(key):
    if key=='dr_beach:dawn': return 'dr_beach:sunrise'
    if SL.parse(key)[0] not in SL.S.DRAW:
        raise KeyError(key)
    return key

def bake(key):
    return SL.bake(stage(key))

def live(s,**options):
    if SL.parse(s.stage)[0] in ('dr_harbour','dr_pier'):
        H.live(s,s.shot.line['id'],**options)
    else:
        B.live(s,**options)

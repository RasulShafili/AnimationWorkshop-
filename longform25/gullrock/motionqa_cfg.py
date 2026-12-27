"""Floor geometry supplements SL.walk for stairs, count marks and the wall."""
import cast, shots
from filmkit.lib import walk_zone
from sets import prison
# These recurring striped inmates are fixed cast, with stable lineup indices.
LEADS=set(cast.LEADS)|{cast.G.LINE[i] for i in prison.FRONT}
HEIGHTS=cast.HEIGHT
ELBOW_BACKWARD=HEAD_EDGE=True
AIR_ACTIONS,WAIVE,NEW_TIME=shots.AIR,shots.WAIVE,shots.NEW_TIME

def WALK(stage):
    zone=walk_zone(stage)
    if not zone:return zone
    extra=[]
    def strip(x,y,w,h):
        extra.append([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
    if stage.startswith('gr_hall'):
        for i in range(9):strip(0,551+41*i,211+51*i,12)
        # Hip projection between adjacent treads during the swing phase.
        extra.append([(153,538),(210,538),(688,947),(611,947)])
    if stage.startswith('gr_yard'):strip(45,1120,2310,24)
    if stage.startswith('gr_seawall+long'):
        extra.append([(0,1136),(2400,606),(2400,633),(0,1163)])
    if stage.startswith('gr_flood+street'):
        strip(310,530,366,13)
        strip(0,909,310,12)
        strip(899,644,540,160) # bobbing piano lid
    return dict(zone,floor=zone['floor']+extra)

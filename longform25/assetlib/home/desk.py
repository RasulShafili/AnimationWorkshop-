"""Writing desk in elevation with a shallow view onto the work surface."""
from ..core import _box, _grad, _line, _shape, _oval
from ._bedroom import end_panel, space, oak, pull, leg, edge, screw

meta=dict(views=("front","side"),name="desk",size_m=(1.3,.75),depth_m=.62,
          contacts={"top":(0,.75),"knee_space":(-.2,.61),
                    "handles":((-.2,.676),(.39,.676),(.39,.53),(.39,.35))},
          animatable={})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    with space(c,x,ground_y,px_per_m,facing):
        if (state or {}).get("view")=="side":
            for d in (-1,1):
                leg(c,24*d,73,3*d)
            end_panel(c,-27,-72,54,48)
            oak(c,27,-72,2,48,.4)
            for y in (-66.5,-53,-35):
                _box(c,29,y-1,2.5,2,.45,"f3bf6c",edge,.3)
            oak(c,-31,-75,62,3.7)
            return
        for d in (-1,1):
            a,foot=50*d,54*d
            _shape(c,[(a-3,-71),(a+3,-71),(foot+2,-5),(foot-2,-5)],"ac613f",edge,.4)
            _box(c,foot-2,-6.8,4,1.8,.3,"75504a")
        _box(c,-53,-73,106,32,.4,_grad(-73,-41,"894736","c87a49"),edge,.43)
        _line(c,[(-52,-43),(52,-43)],"df9058",.65)
        for d in (-1,1):
            leg(c,57*d,73,4*d)
        _box(c,-61,-73,122,12,.5,"995037",edge,.45)
        _box(c,19,-72,40,48,.9,"98503b",edge,.46)
        for a,y,w,h in ((-59,-71,76,9),(20,-71,38,9),(20,-61,38,16),(20,-44,38,18)):
            oak(c,a,y,w,h,.8)
            pull(c,a+w/2,y+h/2)
        for a in (-60,60):
            screw(c,a,-65)
        oak(c,-65,-75,130,3.7)
        _line(c,[(-63,-70.9),(63,-70.9)],"71344388",.8)
        _shape(c,[(-65,-75),(-59,-80),(59,-80),(65,-75)],"ffdfa3",edge,.37)
        _oval(c,42,-77.6,4,1.36,"966147","b67b50",.3)
        _oval(c,42,-77.4,3.3,.8,"6c4340")
        _line(c,[(-64,-74.65),(64,-74.65)],"ffedbc",.46)

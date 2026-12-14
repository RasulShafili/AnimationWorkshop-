"""Rock pigeon. Side profile, with a cyclic upstroke/downstroke for flight.

All coordinates in mm. Flight is relative to the same ground line as perching.
Set altitude (metres) to move the shoulder vertically.
"""
from math import cos, tau

import cairo

from ..core import _grad, _line, _oval, _path, _save, _shape

meta = {
    "name": "pigeon", "size_m": (.34,.24), "views": ("side",),
    "anchor": "ground between feet, +x toward beak, heights up",
    "contacts": {"near_foot": (-.035,0), "far_foot": (.035,0),
                 "beak": (.148,.184), "wing_root": (.031,.158)},
    "wingspan_m": .65,
    "animatable": {"pose": ("standing","flying"), "phase": "wing cycles, 0..1",
                   "altitude": "shoulder height in metres, default 0.34",
                   "blink": (0.,1.)},
}
EDGE = "454762"


def _foot(c,x,far):
    edge = "934254"
    color = "cf6570" if far else "f28383"
    with _save(c):
        c.translate(x,0)
        # Three toes forward, one rear; small curved claws terminate at ground.
        for dx,h in ((-19,4),(32,4),(21,6),(11,5)):
            s = 1 if dx>0 else -1
            toe = [(0,-11),(dx*.45,-13,dx*.68,-h,dx,-h)]
            _line(c,toe,edge,7.8)
            _line(c,toe,color,4.8)
            _shape(c,[(dx,-h-2),(dx+5*s,-h-3,dx+7*s,-3,dx+7*s,0),
                      (dx+3*s,-2,dx+2*s,-2,dx,-h+2)],"62445b")
        if far:
            c.scale(1,.78)
        path = [(7,-71),(-8,-44),(-6,-38,1,-21,0,-11)]
        _line(c,path,edge,11)
        _line(c,path,color,7.5)
        _oval(c,-7,-42,6,7,color,edge,1.4)
        for y in (-32,-24,-16):
            _line(c,[(y*.23-2,y),(y*.23+4,y-1)],"b4505e",1.4)
        _shape(c,[(-15,-46),(-10,-65,-20,-75,8,-87),
                  (31,-70,13,-60,0,-46)],"656981" if far else "9ca3bb",EDGE,1.8)


def _head(c,blink):
    # Cere, upper mandible and shorter lower mandible.
    _shape(c,[(30,5),(43,7,57,11,68,18),(64,24,43,22,29,20)],
           "8a8095",EDGE,1.8)
    _shape(c,[(31,-4),(47,0,69,8,70,18),(57,14,51,18,31,11)],
           _grad(-5,17,"978ca1","544c63"),EDGE,1.8)
    _shape(c,[(29,-8),(32,-11,46,-4,49,4),(41,2,36,10,31,11)],
           "f3ebe6","787288",1.6)
    _oval(c,39,2,3.3,1.6,"a599a7")
    _line(c,[(-6,-14),(-1,-19,9,-21,15,-18)],"969ab2",2.7)
    if blink < .95:
        with _save(c):
            c.translate(7,-2)
            c.scale(1,1-blink)
            _oval(c,0,0,12,12.7,"ffd69a","493e5b",1.8)
            _oval(c,0,0,10.3,11,_grad(-12,11,"d96532","ffc454"))
            _oval(c,1,-.3,8.1,9.3,"302c43")
            _oval(c,3,-4,3,3,"fffdf8")
            _oval(c,-2,2,1.3,1.3,"fff0d5")
    else:
        _line(c,[(-3,-1),(0,5,12,6,18,-1)],"3c374f",2.2)


def _body(c,flying,blink):
    if flying:
        head = (113,-38)
        path = [(-98,-21),(-62,-48,28,-21,69,-53),
                (89,-77,136,-83,145,-44),(149,-27,137,-17,130,-10),
                (117,34,69,62,6,56),(-55,53,-90,27,-112,4)]
        throat = [(44,-48),(38,-10,75,35,120,21),(95,22),
                  (115,31,123,29,137,25),(175,-56),(107,-104)]
        gloss = [(76,-44),(104,-50,117,-31,144,-36),
                 (129,-8,109,4,80,-10),(86,-5),(67,-10,56,-28,63,-41)]
        shade = [(-123,-25),(-63,26,74,68,128,-8),(150,70),(-111,67)]
    else:
        head = (79,-201)
        path = [(-122,-96),(-65,-127,-46,-149,9,-160),
                (46,-171,29,-213,52,-230),(73,-248,110,-236,111,-208),
                (113,-186,94,-187,105,-161),(138,-90,88,-45,22,-46),
                (-52,-47,-84,-91,-122,-96)]
        throat = [(6,-193),(18,-143,54,-96,102,-101),(95,-106),
                  (110,-104,116,-107,125,-116),(134,-248),(50,-251)]
        gloss = [(37,-201),(59,-176,80,-167,109,-188),
                 (117,-150),(100,-138,84,-133,63,-144),(69,-137),
                 (39,-145,28,-164,24,-181)]
        shade = [(-129,-104),(-41,-90,61,-31,113,-119),(115,-24),(-99,-40)]
    _shape(c,path,_grad(head[1],head[1]+152,"6f7694","b6bdd0"))
    _line(c,path,EDGE,2)
    with _save(c):
        _path(c,path)
        c.clip()
        _shape(c,shade,"5e608059")
        _shape(c,throat,_grad(head[1]-36,head[1]+94,"727c99","515474","915b91"))
        _shape(c,gloss,_grad(head[1]+10,head[1]+69,"39667e","3aafab","426792"))
        with _save(c):
            c.translate(*head)
            _line(c,[(-25,-22),(-15,-33,9,-34,18,-26)],"a1acc6",3.3)
            if not flying:
                for x,y in ((-24,39),(-9,46),(7,44),(-8,33)):
                    _line(c,[(x,y),(x+3,y+3,x+7,y+3,x+10,y+1)],"85dad0",2)
    with _save(c):
        c.translate(*head)
        _head(c,blink)


def _tail(c,flying):
    with _save(c):
        if not flying:
            c.translate(0,-121)
            c.rotate(-.32)
        path = [(-68,-22),(-142,-23,-180,-33,-189,-23),
                (-192,-15,-189,-8,-181,-8),(-190,4,-187,12,-179,12),
                (-183,22,-175,25,-161,25),(-128,24,-98,18,-60,24)]
        _shape(c,path,_grad(-28,23,"828ca7","686d87"),EDGE,2)
        with _save(c):
            _path(c,path)
            c.clip()
            _shape(c,[(-193,-35),(-160,-38),(-149,-3,-154,15,-146,32),(-199,30)],EDGE)
            for y in (-8,12):
                _line(c,[(-187,y),(-143,y*.7,-119,y*.5,-78,y*.7)],"a5a9bd",1.3)


def _folded(c):
    _shape(c,[(-158,-90),(-133,-109,-77,-132,-29,-145),(4,-112),
              (-45,-102,-129,-79,-158,-90)],"565c79",EDGE,2)
    for k in range(3):
        x,y = -153+k*12,-92-k*8
        _line(c,[(x,y),(x+19,y+3,x+68,y-10,x+94,y-15)],"9098b5",1.9)
    wing = [(-130,-104),(-81,-133,-53,-169,8,-163),
            (56,-160,65,-110,19,-91),(-2,-81,-55,-78,-88,-90),
            (-110,-92,-137,-94,-130,-104)]
    _shape(c,wing,_grad(-166,-83,"d1d9eb","919bb6"),"565d7e",2)
    with _save(c):
        _path(c,wing)
        c.clip()
        _shape(c,[(-137,-104),(-91,-113,-49,-120,-37,-139),
                  (-43,-109,-10,-81,40,-122),(29,-74),(-140,-78)],"717c99")
        for x in (-101,-71):
            _shape(c,[(x,-159),(x+4,-132,x+5,-103,x+41,-80),
                      (x+56,-82),(x+28,-110,x+23,-137,x+19,-164)],EDGE)
        for x,y in ((-32,-141),(-13,-145),(7,-143),(-22,-129),(-2,-131)):
            _line(c,[(x,y),(x+2,y+5,x+9,y+6,x+13,y+1)],"8c96b2",2)
        _line(c,[(-43,-148),(-21,-159,14,-161,27,-147)],"e4eaf6",3)


def _wing(c,phase,far):
    # Foreshortening through the horizontal stroke. Primaries sweep aft.
    z = cos(tau*phase)
    if abs(z) < .055:
        # Edge-on at mid-stroke.
        with _save(c):
            c.translate(26 if far else 21,-18 if far else -9)
            tip = -102 if far else -260
            _shape(c,[(-46,7),(tip,-5),(tip+16,-15,2,-16,39,-9),
                      (57,0,34,15,-46,7)],"929fba",EDGE,1.6)
        return
    with _save(c):
        c.translate(26 if far else 21,-18 if far else -9)
        c.transform(cairo.Matrix(.84 if far else 1,0,
                                 (.53*(1-z*z) + (-.39 if far else 0)),
                                 (.85 if far else 1)*z,
                                 0,0))
        edge = "484e6c"
        # Fan of overlapping, round-ended flight feathers.
        for i,(x,y) in enumerate([(-112,-99),(-132,-122),(-142,-148),(-150,-174),
                                   (-150,-203),(-140,-229),(-122,-253),(-99,-270),(-68,-272)]):
            start = -27 + i*7
            feather = [(start,-62),(x+60,y+40,x+12,y+25,x-3,y+8),
                       (x-13,y-5,x-2,y-12,x+10,y-4),
                       (x+47,y+13,start+36,-153,start+16,-62)]
            col = "68718c" if far else _grad(y,-67,"626b87","a8b2cd")
            _shape(c,feather,col,edge,1.9)
            _line(c,[(x+6,y+4),(x+19,y+19,x+45,y+42,start,-95)],
                  "919bb3" if far else "c2cbdf",1.4)
        path = [(-36,14),(-82,-8,-116,-79,-109,-105),(-105,-113,-96,-114,-91,-111),
                (-97,-126,-86,-132,-78,-129),(-81,-141,-67,-150,-61,-145),
                (-66,-163,-49,-168,-42,-161),(-54,-183,-41,-191,-32,-183),
                (-57,-201,-90,-294,-70,-287),
                (-39,-275,27,-178,44,-117),(56,-75,56,-22,25,4),
                (11,17,-18,18,-36,14)]
        _shape(c,path,_grad(-241,10,*(("919bb1","69758e") if far else ("adb9d3","d4dced"))),edge,2)
        with _save(c):
            _path(c,path)
            c.clip()
            for x in (-89,-57):
                _shape(c,[(x-23,-176),(x+21,-141,x+10,-81,x+55,-6),
                          (x+36,-12),(x+7,-40,x-10,-110,x-23,-111)],edge)
            if not far:
                _line(c,[(-51,-258),(-9,-200,58,-115,38,-43)],"edf3ff",4)
                for x,y in ((-8,-125),(10,-106),(-12,-95),(8,-77),(-11,-64),(12,-48)):
                    _line(c,[(x,y),(x-5,y+7,x-3,y+13,x+4,y+15)],"929fbc",2)


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    state = state or {}
    flying = state.get("pose","standing") == "flying"
    phase = state.get("phase",0.)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/1000,px_per_m/1000)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        if flying:
            c.translate(0,9-1000*state.get("altitude",.34))
            _wing(c,phase,True)
            for x in (-102,-90):
                _line(c,[(x+43,13),(x+18,34),(x,36)],"954b5d",7)
                _line(c,[(x+43,13),(x+18,34),(x,36)],"e5787d",4)
                _line(c,[(x+18,34),(x+1,41)],"b7556c",3)
        else:
            _foot(c,35,True)
            _foot(c,-35,False)
        _tail(c,flying)
        _body(c,flying,max(0,min(1,state.get("blink",0))))
        if flying:
            _wing(c,phase,False)
        else:
            _folded(c)

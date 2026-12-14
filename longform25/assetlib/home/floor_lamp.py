"""Brass reading lamp with a linen drum and bead pull."""
import cairo
from ..core import _save, _box, _line, _shape, _oval, _grad, _rgb

meta=dict(name="floor_lamp",size_m=(.53,1.62),views=("side",),
          contacts={"pull":(.134,1.025),"bulb":(0,1.405)},animatable={"on":(False,True),"glow_separate":(False,True)})

def draw_glow(c,x,ground_y,px_per_m,facing=1,state=None):
    """Paint before the cast, then pass glow_separate=True to draw."""
    if not (state or {}).get("on",False):
        return
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        g=cairo.RadialGradient(0,-143,8,0,-143,74)
        for t,col in ((0,"fff9baff"),(.42,"ffda7590"),(1,"ffda7500")):
            g.add_color_stop_rgba(t,*_rgb(col))
        _oval(c,0,-143,74,74,g)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    on=s.get("on",False)
    if on and not s.get("glow_separate"):
        draw_glow(c,x,ground_y,px_per_m,facing,s)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        bronze="865033"
        def metal(a,y,w,h):
            _box(c,a-w/2,y,w,h,min(1,h/3),_grad(y,y+h,"ffe39b","d69046","aa582f"),bronze,.38)
        metal(0,-6,36,5)
        _oval(c,0,-5.5,17.8,2.1,"ffc972",bronze,.42)
        _box(c,-17,-1.5,34,1.5,.6,"70403a")
        metal(0,-10,10,5)
        _box(c,-1.65,-133,3.3,125,.6,"d59046",bronze,.44)
        _line(c,[(-.8,-132),(-.8,-9)],"ffe9aa",.65)
        for y in (-116,-74,-13):
            metal(0,y,5,3)
        metal(0,-132,7,12)
        _oval(c,0,-125,26.5,3.4,"fcd591" if on else "bb774e",bronze,.44)
        _line(c,[(13.4,-128),(13.4,-104)],bronze,.33)
        for i in range(13):
            _oval(c,13.4,-123+i*1.5,.47,.53,"f3bd66",bronze,.21)
        _oval(c,13.4,-102.5,1.6,2.3,"dd9549",bronze,.4)
        _shape(c,[(-21,-160),(-20,-163,20,-163,21,-160),(26.5,-125),
                  (21,-121,-21,-121,-26.5,-125)],
               _grad(-160,-123,*("ffd071","fffbd0","ffde89") if on else ("ffdfa5","fff2cf","efb677")),bronze,.46)
        _shape(c,[(14,-161),(21,-160),(26,-125),(19,-124)],"c16b3730")
        for d in (-1,1):
            _line(c,[(d*16,-160),(d*20,-124)],"b5714155",.35)
        for y,w in ((-160,21),(-126,26)):
            _line(c,[(-w,y),(-w*.65,y+3,w*.65,y+3,w,y)],"ca7a42",1.1)
            _line(c,[(-w,y+.7),(-w*.65,y+3.7,w*.65,y+3.7,w,y+.7)],"fff1be",.45)

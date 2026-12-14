"""TV and low console. image accepts "coast" or RGB hex with or without #."""
import cairo
from ..core import _save, _box, _line, _shape, _oval, _grad, _rect, _rgb
from .coffee_table import _slab
from .sofa import _foot

meta=dict(name="tv_stand",size_m=(1.72,1.39),depth_m=.42,views=("side",),
          contacts={"top":(0,.51),"screen":(0,.97),"pulls":((-.545,.29),(.545,.29))},
          animatable={"on":(False,True),"image":"coast or hex colour"})

def _screen(c,image):
    with _save(c):
        _rect(c,-70.5,-137,141,77.5,.45)
        c.clip()
        if image=="coast":
            _box(c,-71,-138,142,80,0,_grad(-137,-94,"529ad9","a7e7ec","ffe6aa"))
            _oval(c,31,-108,13,13,"fff5bd")
            for x,y in ((-44,-118),(4,-126)):
                _box(c,x-13,y,26,4,2,"fff9df")
                _oval(c,x-3,y,6,4,"fff9df")
                _oval(c,x+4,y,4,2.5,"fff9df")
            _shape(c,[(-71,-108),(-51,-101),(-40,-104),(-16,-92),(22,-92),
                      (50,-103),(58,-101),(71,-110),(71,-88),(-71,-88)],"508497")
            _box(c,-71,-92,142,33,0,_grad(-92,-59,"57cfc9","206a9b"))
            for y,w in ((-91,22),(-88,15),(-85,18),(-81,10),(-76,6)):
                _box(c,31-w/2,y,w,1,.5,"ffedac")
            _line(c,[(-17,-114),(-17,-79)],"494864",1)
            _shape(c,[(-19,-113),(-35,-84),(-19,-84)],"fff5ce","ce945a",.45)
            _shape(c,[(-15,-109),(-15,-84),(0,-84)],"ff885d","b35048",.45)
            _shape(c,[(-38,-81),(4,-81),(-2,-75),(-32,-75)],"ae4144","77354c",.55)
            _line(c,[(-37,-80),(2,-80)],"ffce78",1.4)
            for a,y,w in ((-44,-74,49),(-27,-71,18),(4,-68,20),(-60,-84,12),(44,-72,16)):
                _box(c,a,y,w,1,.5,"bbfff1")
        else:
            _box(c,-71,-138,142,80,0,image.lstrip("#"))
        c.translate(0,-98)
        c.scale(71,42)
        glow=cairo.RadialGradient(0,0,0,0,0,1.38)
        for t,col in ((0,"e7ffff66"),(.65,"baffff18"),(1,"12225768")):
            glow.add_color_stop_rgba(t,*_rgb(col))
        c.set_source(glow)
        c.paint()

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    on=s.get("on",s.get("screen")=="on")
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for a in (-74,74):
            _foot(c,a,0)
        _box(c,-83,-49,166,39,1,"a2573b","763d33",.55)
        _box(c,-29,-48,58,35,0,_grad(-48,-13,"5c3535","8e4f37"),"663832",.5)
        _box(c,-29,-31,58,2.5,.3,"e79858","77402e",.4)
        for d in (-1,1):
            with _save(c):
                c.scale(d,1)
                _box(c,30,-47,51,35,1,_grad(-47,-12,"ffca85","e69150"),"853e2e",.55)
                _box(c,32,-45,47,31,.5,"ffffff00","ffe6ac",.37)
                for a in range(36,78,4):
                    _box(c,a,-44,1.2,30,.6,"ac512d66")
                for a in (48,61):
                    _box(c,a-1,-30,2,4,.35,"774339")
                _box(c,46,-30,17,2.1,.65,_grad(-30,-28,"fff2ab","db8644"),"864435",.42)
                _shape(c,[(51,-60),(55,-60),(64,-51),(59,-51)],"414052","29293b",.5)
                _box(c,57,-52.5,10,1.5,.5,"68677a","313041",.42)
        _slab(c,-86,-51,172,3,2,1.5)
        for y,w,col in ((-17,29,"86c5bf"),(-21,26,"ffe09a"),(-25,27,"d7684c")):
            _box(c,-24,y,w,4,.5,col,"714043",.35)
            _line(c,[(-21,y+.4),(-21,y+3.6)],"fff3cf",.55)
        _box(c,-22,-39,44,8,1.2,_grad(-39,-31,"777486","37384a"),"302b3f",.48)
        _box(c,-18,-36,22,.9,.4,"292a3b")
        _oval(c,17,-35,.8,.8,"91ffe1")
        _box(c,-73,-139,146,82,1.5,_grad(-139,-57,"56566b","373647"),"28283b",.64)
        _box(c,-70.5,-137,141,77.5,.45,_grad(-137,-60,"25283d","474d69"),"222539",.6)
        if on:
            _screen(c,s.get("image","58c9df"))
        for a,w in ((-34,14),(-15,5),(51,19)):
            _shape(c,[(a,-136.7),(a+w,-136.7),(a+w-34,-59.8),(a-34,-59.8)],"dcfcff16")
        _box(c,-3,-58.7,6,.65,.3,"9999ae")
        _oval(c,67,-58.2,.5,.5,"7effd7" if on else "ff7868")

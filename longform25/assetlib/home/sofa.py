"""Upholstery in cm. Side looks along the row of seats, facing right."""
import cairo
from ..core import _save, _box, _line, _shape, _oval, _grad

meta = dict(name="sofa", size_m=(2.22,.90), depth_m=.94, seat_line=.45, views=("side","3/4"),
            contacts={"seat":(.12,.45), "seats_3/4":tuple((i*.58+.115,.45) for i in (-1,0,1)),
                      "arm":(.1,.40),"arm_3/4":(.1,.64)}, animatable={})

def _foot(c,x,y):
    with _save(c):
        c.translate(x,y)
        _shape(c,[(-4,-15),(4,-15),(2.6,0),(-2.6,0)],_grad(-13,0,"623843","ac6544"),"643a38",.48)
        _shape(c,[(-4,-14),(-1,-14),(-.8,-1),(-2.5,-1)],"613940")
        _box(c,-2.8,-2,5.6,1.6,.3,"db995a","875036",.3)

def _seat(c,x,y,p,facing,state,n,palette):
    light,top,mid,shade,dark,edge=palette
    def pad(x,y,w,h,r,side=False):
        hi,lo=(mid,shade) if side else (top,mid)
        _box(c,x,y,w,h,r,_grad(y,y+h,hi,lo),edge,.54)
        _shape(c,[(x+.4,y+h-r),(x+r,y+h-1.8),(x+w-r,y+h-1.8),
                  (x+w-.4,y+h-2,x+w-.4,y+h-r,x+w-.4,y+h-r),
                  (x+w-.4,y+h-.3,x+w-r,y+h-.3,x+w-r,y+h-.3),
                  (x+r,y+h-.3),(x+1,y+h-.3,x+.4,y+h-r,x+.4,y+h-r)],dark+"88")
        _line(c,[(x+1,y+r),(x+1,y+1,x+r,y+1,x+r,y+1),(x+w-r,y+1)],light+"a0",.65)
        _box(c,x+1.6,y+1.6,w-3.2,h-3.2,max(.6,r-1),"ffffff00",edge+"60",.25)
    with _save(c):
        c.translate(x,y)
        c.scale(facing*p/100,p/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        if (state or {}).get("view","side")=="side":
            for a in (-36,36):
                _foot(c,a,0)
            _box(c,-43,-30,87,19,3,dark,edge,.5)
            with _save(c):
                c.translate(-37,-27)
                c.rotate(-.11)
                pad(-5,-62,13,66,5,True)
                pad(6,-61,20,48,6)
            # Low cutaway arm exposes the profile seat line without covering the sitter.
            pad(-20,-45,63,15,5)
            _shape(c,[(-43,-53),(-42,-63,-34,-64,-29,-59),
                      (-21,-51,-23,-40,-8,-40),(38,-40),
                      (43,-40,45,-38,45,-33),(45,-17),(45,-13,43,-12,40,-12),
                      (-39,-12),(-44,-12,-44,-17,-44,-23)],_grad(-54,-12,top,mid,shade),edge,.55)
            _line(c,[(-41,-53),(-40,-61,-34,-61,-30,-57),
                     (-23,-49,-24,-38,-8,-38),(38,-38),(42,-38,43,-36,43,-33),(43,-19)],light,.68)
            _line(c,[(-41,-51),(-41,-17),(-41,-15,-40,-14,-37,-14),(40,-14)],dark,.62)
            _line(c,[(-39,-19),(-39,-51),(-38,-58,-34,-58,-31,-54),
                     (-25,-46,-25,-36,-8,-36),(38,-36),(41,-36,41,-34,41,-32)],edge+"77",.35)
            return
        # Oblique projection. Rear edges recede 34 cm left and 11 cm up.
        w=58*n+36
        c.translate(17-w/2,0)
        for a,b in ((-24,-11),(w-44,-12),(10,0),(w-10,0)):
            _foot(c,a,b)
        with _save(c):
            c.transform(cairo.Matrix(1,11/34,0,1,0,0))
            pad(-34,-64,44,52,4,True)
        pad(-34,-101,w,55,6,True)
        pad(1,-33,w-2,21,4,True)
        _box(c,15,-34,w-30,7,2,dark)
        _shape(c,[(w-45,-65),(w-18,-58),(w-12,-25),(w-48,-35)],shade,edge,.45)
        for i in range(n):
            a=18+i*58
            with _save(c):
                c.translate(a-22,-51)
                c.transform(cairo.Matrix(1,0,.12,1,0,0))
                pad(0,-49,58,51,6)
                for u in (18,40):
                    for s in (-1,1):
                        _line(c,[(u-3,-27+s*3),(u,-27),(u+3,-27-s*3)],edge+"55",.43)
                    _oval(c,u,-26.6,1.65,1.65,light)
                    _oval(c,u,-27,1.55,1.55,shade,edge,.4)
                    _oval(c,u,-27.4,.85,.65,mid)
        for i in range(n):
            a=18+i*58
            _shape(c,[(a-23,-52),(a+35,-52),(a+58,-45),(a+55,-40),(a,-40),(a,-45)],
                   _grad(-52,-43,mid,light),edge,.5)
        for i in range(n):
            a=18+i*58
            pad(a,-45,58,15,4)
        for a in (w-18,0):
            with _save(c):
                c.translate(a,0)
                _shape(c,[(-25,-68),(-25,-74,-19,-74,-14,-73),(12,-65),(17,-63,18,-61,18,-55),
                          (15,-47),(-4,-51),(-25,-60)],_grad(-74,-55,light,top),edge,.5)
                if a==0:
                    _shape(c,[(-33,-69),(-33,-76,-25,-76,-20,-73),(9,-64),(1,-58),(1,-15),
                              (-33,-25)],_grad(-73,-20,mid,shade),edge,.5)
                    _line(c,[(-31,-67),(-31,-72,-28,-74,-23,-72),(3,-64)],light,.6)
                pad(0,-64,18,52,5)

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    _seat(c,x,ground_y,px_per_m,facing,state,3,
          ("c4f2df","7bcfc2","4aada9","36868d","2b6979","245968"))

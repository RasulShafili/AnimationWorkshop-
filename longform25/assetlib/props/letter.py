"""Airmail. The held state shows the extracted sheet, ready to grip."""
from ..core import _save, _grad, _shape, _line, _box, _oval, _word, _path
from math import sin, cos, radians, pi

import cairo

meta=dict(name="Letter for Leon",size_m=(.22,.11),grip=(-.091,.034),
          contacts=dict(grip=(-.091,.034)),animatable={"pose":("closed","open","held")})
ink="305e90"
edge="bd9f72"


def _paper(c,y):
    _box(c,-10.4,y,20.8,14.8,.13,_grad(y,y+15,"fffef0","ffedc5"),edge,.09)
    _line(c,[(-10.3,y+7.4),(10.3,y+7.4)],"dfc9a2",.11)
    _line(c,[(-10.3,y+7.55),(10.3,y+7.55)],"fffdf2",.1)
    for j,n in enumerate([8,19,17,20,15,19,16,7]):
        a=2 if j==7 else -8.4
        b=y+2+j*1.42
        for i in range(n):
            h=.48+.23*sin(i*7+j)
            _line(c,[(a,b),(a+.12,b-h,a+.39,b-h,a+.31,b),(a+.45,b+.18,a+.55,b-.44,a+.77,b-.2)],ink,.085)
            a+=.78+(.34 if i%5==3 else 0)


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    pose=state if isinstance(state,str) else (state or {}).get("pose","closed")
    with _save(c):
        c.translate(x,ground_y)
        c.scale(px_per_m/100,px_per_m/100)
        c.set_line_join(1)
        c.set_line_cap(1)
        if pose=="held":
            _paper(c,-14.8)
            return
        if pose=="open":
            _shape(c,[(-11,-10.9),(-1,-18),(0,-18.8,0,-18.8,1,-18),(11,-10.9),(11,0),(-11,0)],"e6c899",edge,.12)
            _paper(c,-19.3)
            _shape(c,[(-11,-11),(0,-4.6),(11,-11),(11,0),(-11,0)],"fff3d5",edge,.11)
            _shape(c,[(-11,0),(-1,-5.9),(0,-6.4,0,-6.4,1,-5.9),(11,0)],_grad(-6,0,"fffcec","f5dfb7"),edge,.09)
            return
        _box(c,-11,-11,22,11,.18,_grad(-11,0,"fffdf0","fbe7c0"),edge,.11)
        for d in (-1,1):
            for i in range(14):
                a=-10.65+1.51*i
                b=-5.5+d*4.9
                _shape(c,[(a,b+.3),(a+.47,b-.3),(a+1.41,b-.3),(a+.94,b+.3)],ink if i%2 else "df6350")
            for i in range(6):
                a=d*10.42
                b=-9.9+i*1.51
                _shape(c,[(a-.3,b+.4),(a+.3,b),(a+.3,b+.94),(a-.3,b+1.34)],ink if i%2 else "df6350")
        _box(c,6.1,-9.65,3.4,3.1,.04,"fffdfa",edge,.07)
        _box(c,6.34,-9.43,2.92,2.62,.04,_grad(-9.4,-6.8,"83c9ec",ink))
        _shape(c,[(6.6,-8),(7.46,-8.18),(7.98,-9.19),(8.27,-9.19),(8.04,-8.22),(9,-8),(8,-7.87),(7.63,-7.11),(7.37,-7.11),(7.51,-7.87)],"ffffff")
        for i in range(3):
            b=-8.4+i*.36
            _line(c,[(3.4,b),(4.3,b-.6,5,b+.6,6.9,b)],"354c6599",.09)
        c.select_font_face("DejaVu Serif",cairo.FONT_SLANT_ITALIC)
        c.set_font_size(2.25)
        c.translate(-3,-3.85)
        c.rotate(-.071)
        c.move_to(0,0)
        c.text_path("Λέων")
        c.set_source_rgb(.16,.31,.52)
        c.fill()
        _line(c,[(-.3,.57),(1,.2,4,.48,6.6,.29)],ink,.07)

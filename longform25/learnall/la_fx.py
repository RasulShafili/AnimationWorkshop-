"""World-space power effects. Times are local seconds, distances scale with Ben."""
import math
import random
import cairo
import la_cast as A
from la_cast import _bolt, _glow, _stroke, I, C

CHIME_TIME = 4.0


def chime_time(start=0):
    return start + CHIME_TIME


def _label(c, text, x, y, size, color="ffffff"):
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)
    c.move_to(x,y)
    c.set_source_rgb(*C(color))
    c.show_text(text)


def halo(c, rig, count, t=4., dad=0, shatter=None, powers=A.POWERS, h=None):
    """count includes the current power. t is age of its acquisition.
    dad is practice in percentage points. shatter is seconds since fracture."""
    x,y,r = rig["head"]
    h = h or rig["h"]
    if not 0 <= count <= len(powers):
        raise ValueError("count must fit the power list")
    rows = list(powers[:count]) + [None]
    age = max(0,shatter or 0)
    fall = I.clamp((age-.24)/.85)
    if fall >= 1:
        return
    c.save()
    c.translate(x,y-r-.104*h)
    c.scale(h,h)
    for j,name in enumerate(rows):
        if name:
            pct = int(100*I.clamp(t/CHIME_TIME)) if j == count-1 else 100
        else:
            pct = min(3,max(0,int(dad)))
        col = A.FORM_COL[name] if name else "bbc2cc"
        c.save()
        c.translate(-.226,(j-count)*.079)
        c.save()
        c.rectangle(-.014,-.014,.48,.094)
        c.clip()
        c.push_group()
        for w,a in ((.018,.13),(.008,.32),(.003,.95)):
            I.rrect(c,0,0,.452,.066,.018)
            c.set_source_rgba(*C(col),a)
            c.set_line_width(w)
            c.stroke()
        I.rrect(c,0,0,.452,.066,.018)
        c.set_source_rgb(*C("15243d" if name else "566170"))
        c.fill_preserve()
        c.save()
        c.clip()
        c.rectangle(0,0,.00452*pct,.066)
        c.set_source_rgba(*C(col),.35)
        c.fill()
        c.rectangle(0,.055,.00452*pct,.011)
        c.set_source_rgb(*C(col))
        c.fill()
        c.restore()
        if name:
            # The active row carries the running total in a bright medallion.
            if j == count-1:
                I.ell(c,.026,.031,.023,.023)
                c.set_source_rgb(*C(col))
                c.fill()
            _label(c,str(j+1),.014,.044,.034,"14223a" if j==count-1 else col)
            _label(c,name.upper(),.055,.044,.034)
        elif pct:
            _label(c,"DAD",.055,.044,.034)
        if name or pct:
            _label(c,f"{pct}%",.327,.044,.034)
        if age:
            for i in range(1,5):
                u = i*.09
                _stroke(c,[(u,0),(u-.018,.032),(u+.01,.066)],C("ffffff"),.004,I.clamp((age-.018*j)*16))
        bar = c.pop_group()
        c.restore()
        if not fall:
            c.set_source(bar)
            c.paint()
        else:
            for i in range(5):
                rnd = random.Random(17*j+i)
                c.save()
                c.translate((i-2)*.21*fall,.95*fall**2-rnd.uniform(.1,.75)*fall)
                u = i*.09
                c.translate(u+.045,.033)
                c.rotate(rnd.uniform(-5,5)*fall)
                c.translate(-u-.045,-.033)
                c.rectangle(u-.012 if not i else u,-.016,.102 if not i or i==4 else .09,.1)
                c.clip()
                c.set_source(bar)
                c.paint_with_alpha(1-fall)
                c.restore()
        c.restore()
    c.restore()


def practice(c,rig,t,end=1):
    """Use for the practice reveal after overload. No copied bars survive."""
    if end not in (1,3):
        raise ValueError("DAD reaches 1 or 3 percent")
    halo(c,rig,0,dad=round(end*I.ease(t/CHIME_TIME)))


def afterimages(c,body,h,f,k):
    for i in (3,2,1):
        c.save()
        c.translate(-i*.19*h*f,0)
        c.set_source(body)
        c.paint_with_alpha((4-i)*.105*k*abs(f))
        c.restore()


def shimmer(c,body,h,k,t):
    c.save()
    c.push_group()
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        c.save()
        c.translate(dx*h*.005,dy*h*.005)
        c.set_source_rgba(.57+.34*math.sin(8*t),.94,1,.9*k)
        c.mask(body)
        c.restore()
    c.set_operator(cairo.OPERATOR_DEST_OUT)
    c.set_source(body)
    c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source()
    c.paint()
    c.set_source(body)
    c.paint_with_alpha(1-.93*k)
    c.restore()


def lightning(c,start,end,h,t,k=1):
    _bolt(c,start,end,random.Random(int(24*t)),"62dbff",h*.009,k,13)


def impact(c,x,y,h,age,col="fff8da"):
    if 0 <= age < .4:
        u = age/.4
        for s in (.7,1):
            c.new_path()
            c.arc(x,y,h*s*(.03+.38*u),0,math.tau)
            c.set_source_rgba(*C(col),1-u)
            c.set_line_width(.017*h*(1-u))
            c.stroke()


def burst(c,rig,form,t):
    """Flash at chime, preceded by contracting light."""
    x,y = rig["collar"]
    h = rig["h"]
    if 3.4 < t < 4:
        k = (t-3.4)/.6
        _glow(c,x,y+.2*h,(.8-.48*k)*h,A.FORM_COL[form],k)
    A.form_burst(c,form,rig,(t-4)/.54,h)


def particles(c,x,y,h,d,t,k,kind):
    for i in range(12):
        u = (t*(2.3 if kind=="dust" else .81)+i*.371)%1
        a = math.sin(math.pi*u)*k
        c.save()
        c.translate(x,y)
        c.scale(h,h)
        if kind=="feather":
            side = -d if abs(d)>.25 else (-1)**i
            c.translate(side*(.25+.5*u+.12*math.sin(i)),.54*u-.24+.12*math.cos(i))
            c.rotate(i+u*4)
            I.ell(c,0,0,.032,.008)
            c.set_source_rgba(1,.92,.62,a)
            c.fill()
            _stroke(c,[(-.04,0),(.02,0)],C("ffffff"),.003,a)
        elif kind=="dust":
            c.translate(-(d or (-1)**i)*(.085+.62*u),-.024-.095*u*(1+math.sin(i)))
            c.scale(1.2,.76)
            for dx,dy in ((0,0),(.042,-.023),(-.034,-.012)):
                _glow(c,dx*u,dy*u,.028+.092*u,"bbafa1",.44*a*(1-u))
        else:
            I.ell(c,-d*.36*u+.06*math.sin(i+u*9),-.62*u,.009+i*.001,.009+i*.001)
            c.set_source_rgba(.76,.96,1,a)
            c.set_line_width(.004)
            c.stroke()
        c.restore()


def feathers(c,rig,h,d,t,k=1):
    """loose feathers around the wings — never across the face/hair (D1: they fell over Ben's eyes)"""
    hx,hy,R = rig["head"]
    c.save()
    c.rectangle(-9999,-9999,30000,30000)
    c.arc(hx,hy,1.3*R,0,math.tau)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.clip()
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    particles(c,*rig["collar"],h,d,t,k,"feather")
    c.restore()


def dust(c,x,y,h,d,t,k=1):
    particles(c,x,y,h,d,t,k,"dust")


def bubbles(c,x,y,h,d,t,k=1):
    particles(c,x,y,h,d,t,k,"bubble")


def fire_cone(c,x,y,h,d,t,k=1):
    if k<=0:
        return
    c.save()
    c.translate(x,y)
    c.scale(h*k*d,h*k)
    _glow(c,.73,0,.63,"ff8425",.57)
    for j,col in enumerate(("f0461c","ff9220","ffdf43","fff8d2")):
        c.move_to(0,-.012)
        for i in range(27):
            a = -1.4+2.8*i/26
            r = (1-.16*j)*(.92+.12*math.sin(i*7.2-21*t)+.08*math.sin(i*3-t*17))
            c.line_to(r*(.88+.35*math.cos(a)),r*.31*math.sin(a))
        c.line_to(0,.012)
        c.set_source_rgb(*C(col))
        c.fill()
    for i in range(24):
        u = (t*1.6+.173*i)%1
        _stroke(c,[(1.37*u,.42*u*math.sin(i)),(1.37*u+.04,.42*u*math.sin(i)-.008)],C("ffbd35"),.011,1-u)
    c.restore()


def camera_flash(c,x,y,h,age):
    if 0<=age<.22:
        _glow(c,x,y,.9*h,"ffffff",1-age/.22)
        impact(c,x,y,h,age)


def news_ticker(c,x,y,w,h,text,t):
    """Clip to the supplied TV screen's lower edge."""
    c.save()
    c.rectangle(x,y+h*.86,w,h*.14)
    c.clip()
    c.set_source_rgb(*C("b02335"))
    c.paint()
    c.select_font_face("DejaVu Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(h*.079)
    step = c.text_extents(text).x_advance + h*.18
    c.rectangle(x+.035*w,y+.86*h,.93*w,.14*h)
    c.clip()
    for i in range(2+int(w/step)):
        _label(c,text,x+i*step-(t*h*.22)%step,y+.96*h,h*.079)
    c.restore()

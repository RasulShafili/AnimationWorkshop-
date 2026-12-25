"""Heavier shared actors, signature, props and action helpers. See KIT.md."""
import math
import warnings
from contextvars import ContextVar

_page_insert=ContextVar('heavier_page_insert',default=None)

import cairo

import sys as _sys
from pathlib import Path as _P
_sys.path[:0] = [q_ for q_ in (str(_P(__file__).resolve().parent), str(_P(__file__).resolve().parents[1] / "pipeline")) if q_ not in _sys.path]
from filmkit.lib import A, FX, K, M, OB, SL, X, XF            # noqa: F401
import cast
import sets
import ifnlib as I

TAU = math.tau
line = K._line
PAPER, BLUE_LINE, PEN, WAVY = "fff6df", "a9cbe0", "2b3560", "f4e6c4"


def ramp(t, a, b):
    k = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return k * k * (3 - 2 * k)


def bell(t, a, b):
    return math.sin(math.pi * (t - a) / (b - a)) if a < t < b else 0.


def oval(c, x, y, w, h, col, edge=None, lw=2., a=1.):
    # Legacy c05 letter calls this thumb after page(). Its grip is now part of the page.
    if _page_insert.get()=="letter" and (w,h,col)==(21,58,"f8c39a"): return
    c.save(); c.translate(x, y); c.scale(max(w, 1e-3), max(h, 1e-3)); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore()
    K._rgb(c, col, a); c.fill_preserve()
    if edge:
        K._rgb(c, edge); c.set_line_width(lw); c.stroke()
    c.new_path()


def text(c, x, y, s, h, col=PEN, font="Nunito", bold=True, align="c", slant=0., w=None):
    """one line of text; (x, y) = middle of the line (align c), its left (l) or right end (r). w = widest allowed"""
    c.save(); c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(h)
    if w:
        c.set_font_size(h * min(1., w / max(1., c.text_extents(s)[4])))
    e = c.text_extents(s); c.translate(x - dict(c=e[4] / 2, l=0, r=e[4])[align], y + h * .34)
    if slant:
        c.transform(cairo.Matrix(1, 0, -slant, 1, 0, 0))
    c.move_to(0, 0); K._rgb(c, col); c.show_text(s); c.restore(); c.new_path()
    return e[4]


# ================================================================ faces
def _overlay(q, fn):
    """remember fn(c, th, spec) for the head of this person; seal() binds it to the finished pose"""
    q.setdefault("_ov", []).append(fn)
    return q


def seal(who, base, q):
    """last step of every face: base = the pose, q = the changes. Paints the remembered things over the head, turned like the head"""
    fns = q.pop("_ov", None)
    if fns:
        p = {**base, **q}; th, sp, old = K._theta(p), K.spec(who), p.get("head_overlay")

        def paint(c):
            if old:
                old(c)
            for fn in fns:
                c.save(); fn(c, th, sp); c.restore()
        q["head_overlay"] = paint
    return q


def _mouth_space(c, male, th):
    f = th / .93
    c.translate(math.sin(f * 1.11) * .85, .47); c.rotate(-.12 * f); c.scale((1 - .32 * abs(f)) * (.88 if male else 1.), .90 if male else 1.)


def own_mouth(p, k=1., open_=0., left=1., right=1., width=1., tears=0., t=0., tongue=0.):
    """replace the painted mouth: k 1 neat smile .. 0 straight .. -1 hanging corners; left / right multiply one corner; open_ 0..1 (voice);
    tears 0..1 = length of the tear tracks. Eyes and brows stay those of p["emo"]. Works with every move, turn and tilt of the head."""
    def paint(c, th, s):
        if abs(th) > 1.2:
            return
        c.save(); _mouth_space(c, s["male"], th)
        c.rectangle(-.31, -.160, .62, .42); c.restore(); c.save(); c.clip()                    # the skin of the ball again: the old mouth is gone
        K._skin_ball(c, K.C(s["skin"]), s["male"]); c.restore()
        if tears > 0:
            for d in (-1, 1):
                x, y, z = K._sph(d * .45, -.27, 1., th)
                if z < .18:
                    continue
                ln = (.28 + .36 * tears) * (.96 + .04 * math.sin(3 * t + d)); drop = (t * .75 + .4 * d) % 1.
                pts = [(x, y), (x + d * .035, y + ln * .5), (x + d * .01, y + ln)]
                c.push_group(); line(c, pts, "6fb0d8", .080); line(c, pts, "d2f2ff", .050); c.pop_group_to_source(); c.paint_with_alpha(.88)
                u = y + ln * drop; oval(c, x + d * .03 * math.sin(math.pi * drop), u, .050, .072, "f2fcff", "6fb0d8", .012)
        c.save(); _mouth_space(c, s["male"], th)
        w = .188 * width; b = .108 * k
        ly, ry = -b * .62 * left, -b * .62 * right                                              # the corners
        mid = b * .72
        if open_ > .04:
            h = .05 + .14 * open_
            c.new_path(); c.move_to(-w, ly); c.curve_to(-w * .4, mid * .55, w * .4, mid * .55, w, ry); c.curve_to(w * .75, mid + h * 1.05, -w * .75, mid + h * 1.05, -w, ly); c.close_path()
            K._rgb(c, "76202f"); c.fill_preserve(); c.save(); c.clip()
            c.rectangle(-w, min(ly, ry) - .02, 2 * w, abs(b) * .9 + .045); K._rgb(c, "fffdf6"); c.fill()   # a neat row of teeth
            oval(c, 0, mid + h * .92, w * .55, h * (.42 + .5 * tongue), "ea7286"); c.restore()
            c.new_path(); c.move_to(-w, ly); c.curve_to(-w * .4, mid * .55, w * .4, mid * .55, w, ry); c.curve_to(w * .75, mid + h * 1.05, -w * .75, mid + h * 1.05, -w, ly); c.close_path()
            K._rgb(c, "2b2030"); c.set_line_width(.026); c.stroke()
        else:
            line(c, _curve((-w, ly), (-w * .45, mid), (w * .45, mid), (w, ry)), "2b2030", .034)
        if k > .25:                                                                             # small creases: this smile is held
            for d, y, m in ((-1, ly, left), (1, ry, right)):
                if m > .3:
                    line(c, _curve((d * (w + .015), y - .035), (d * (w + .045), y - .01), (d * (w + .045), y + .02), (d * (w + .02), y + .045)), "2b2030", .018)
        c.restore()
    return _overlay(p, paint)


def _curve(a, b, c_, d, n=14):
    return [K._bez(a, b, c_, d, i / n) for i in range(n + 1)]

def _boot():
    from filmkit import film
    from pathlib import Path
    here = Path(__file__).resolve().parent
    film.load(here)
    return here


def _check(command, only=()):
    from pathlib import Path
    from types import ModuleType
    import json
    import re
    from filmkit import core
    from PIL import Image
    here = _boot()
    if command == "sets":
        keys = sorted(set(re.findall(r"^\| c\d\d_\S+ \| (\S+) \|", (here / "storyboard.md").read_text(), re.M)))
        keys = [k for k in keys if not only or any(k.startswith(o) for o in only)]
        for key in keys:
            key = "page:day" if key == "page" else key
            real = sets.stage(key); assert sets.stage(real) == real, real
            im = sets.bake(key); assert im.mode == "RGB" and im.size == (2400, 1350), key
            assert SL.marks(real)["stand"], real
            assert SL.camera(real, "medium")
            print(key, "->", real, flush=True); SL._bake.cache_clear(); SL.R._stack.cache_clear()
        print(len(keys), "keys. Stand-ins:", sets.MISSING or "none")
        return
    src = (here / "KIT.md").read_text().split("```python", 1)[1].split("```", 1)[0]
    m = ModuleType("kit_examples"); exec(compile(src, "KIT.md", "exec"), vars(m))
    from filmkit import chapters
    chapters.CH[:] = [m]; chapters.AIR.update(m.AIR)
    if command == "qa":
        warnings.simplefilter("error", StateWarning)
        import motionqa as mq
        import motionqa_cfg as cfg
        cfg.WAIVE = {k: set(v) for k, v in {**cfg.WAIVE, **m.WAIVE}.items()}; mq.install(cfg)
    if only:
        m.CUTS[:] = [q_ for q_ in m.CUTS if q_[0] in only]
    n = len(m.CUTS); page_ = Image.new("RGB", (1440, 405 * math.ceil(n / 2))); hits = []
    g = json.loads((here / "out" / "global.json").read_text()); real_lines = {q_["id"]: q_ for q_ in g["lines"]}
    for i, (lid, [b], *_) in enumerate(m.CUTS):
        key, cam, size, action, dlg = b; ln = dict(real_lines[lid]); t0 = ln["t0"]
        ln.update(who=ln["who"] if dlg else ln["who"], t0=0., t1=ln["t1"] - t0, words=[(a - t0, z - t0, w) for a, z, w in ln["words"]])
        shot = core.Shot(lid + "_01", ln, 0, round((4 if lid=="c07_n13" else 2.5) * core.FPS), key, cam, size, action, 0, dlg)
        if command == "qa":
            rec = []
            for k in range(shot.stop):
                mq.begin(k, shot); core.render_frame(k, shot, qa_preview=True); rec.append(mq.end())
            hits += mq.analyse(rec, [shot], cfg, stride=1)
        else:
            im = core.render_frame(round(core.FPS * m.AT.get(action, 1.0)), shot); page_.paste(im.resize((720, 405)), (i % 2 * 720, i // 2 * 405))
        print(lid, action, key, flush=True); core.background.cache_clear(); SL._bake.cache_clear(); SL.R._stack.cache_clear()
    if command == "qa":
        print("\n".join(map(str, hits[:20])) or "0 hits"); raise SystemExit(bool(hits))
    page_.save("/tmp/hvkit_some.jpg" if only else here / "assets" / "kit_examples.jpg", quality=90)


from la_core import box, poly
G,P=sets.G,sets.P
INK="34303b"
from contextlib import contextmanager

@contextmanager
def local(c,x,y,k=1,rot=0):
    c.save()
    try:
        c.translate(x,y)
        c.rotate(rot)
        c.scale(k,k)
        yield
    finally:
        c.restore()

JUMPS={"c02_b2":(1,2),"c03_b1":(2,5),"c03_n6":(5,20),
       "c03_b2":(20,50),"c04_n2":(50,100),"c08_m1":(1,2)}
LEVELS=(1,2,5,20,50,100)

def signature(lid,t):
    """Seconds since first false fine, pencil contact, or start of n13. One clock for all layers."""
    old,new=JUMPS.get(lid,(1,1))
    truth=lid=="c07_n13"
    dip=ramp(t,0,.095)
    hop=max(0,4*t/.36*(1-t/.36)) if t>=0 else 0
    n=cast.state(lid)["number"]
    alpha=1
    if truth:
        n=100
        for at,v in [(3.08,50),(7.84,20),(9.04,5),(9.38,2),(9.74,None)]:
            if t>=at: n=v
            if abs(t-at)<.13: alpha=abs(t-at)/.13
        return dict(number=n,alpha=alpha,weight=n or 1,relax=ramp(t,.85,1.65),
                    dip=0,hop=1-ramp(t,.85,1.32),smile=0,dust=bell(t,.86,2.2))
    if lid in ("c03_n2","c03_n3"):
        n=2 if lid=="c03_n2" else 5
        if t<0: n=None if n==2 else 2
        else: alpha=ramp(t,0,.32)
    if lid not in JUMPS:
        return dict(number=n,alpha=alpha,weight=cast.state(lid)["weight"],smile=0,hop=0,dip=0,dust=0,relax=0)
    if new>=20:
        n=old if t<.35 else new
        alpha=1 if t<.35 else ramp(t,.35,.63)
    return dict(number=n,alpha=alpha,weight=new if t>=0 else old,relax=0,
                smile=ramp(t,-.045,.055),dip=dip,hop=hop,dust=bell(t,.04,.56))

def graphite(c,x,y,w,number,alpha=1):
    if not number or alpha<=0: return
    with local(c,x,y,w/100,-.14):
        c.push_group()
        glyphs={
            "×":[[(1,8),(17,27)],[(17,8),(1,27)]],
            "1":[[(2,9),(11,1),(10,31)],[(4,31),(16,31)]],
            "2":[[(0,8),(5,2),(12,1),(17,6),(15,13),(0,31),(18,30)]],
            "5":[[(17,1),(2,1),(1,14),(10,12),(17,16),(17,25),(11,31),(4,31),(0,28)]],
            "0":[[(9,1),(15,3),(18,13),(16,25),(11,31),(5,31),(1,24),(0,13),(3,4),(9,1)]]}
        digits="×"+str(number)
        for i,g in enumerate(digits):
            for path in glyphs[g]:
                line(c,[(24*(i-len(digits)/2)+x+4-y*.09,y-16) for x,y in path],INK,4.7)
        c.pop_group_to_source(); c.paint_with_alpha(alpha)

def _finger(c,path,skin,width,edge="694238"):
    line(c,path,edge,width+3)
    line(c,path,skin,width)

def _writing(c,tip):
    skin="a8714c"
    with local(c,tip,7-.14*tip):
        # Palm, wrist and curled fingers behind the shaft.
        line(c,[(117,-49),(254,-41)],"633c34",93)
        line(c,[(117,-49),(254,-41)],skin,89)
        box(c,168,-107,355,131,"3f9a55",16,3)
        box(c,158,-100,29,116,"307543",7,2)
        for i in range(3):
            _finger(c,[(121,-40+13*i),(89+i*7,-18+12*i),(67+i*10,-25+12*i)],skin,22)
        with local(c,0,0,1,.92):
            poly(c,[(0,0),(-7,-23),(7,-23)],"f1cc95",1.6)
            poly(c,[(0,0),(-2,-7),(2,-7)],INK,1)
            box(c,-7,-228,14,206,"ffbf3f",2,2)
            line(c,[(-3,-222),(-3,-26)],"fff395",2)
            box(c,-7,-243,14,19,"ee8787",3,2)
            box(c,-8,-231,16,11,"bac9d8",1,1.5)
        _finger(c,[(139,-70),(101,-90),(71,-86),(49,-57)],skin,24)
        _finger(c,[(143,-36),(103,-46),(78,-43),(54,-28)],skin,30)
        line(c,[(56,-32),(63,-36)],"d69b76",9)
        line(c,[(110,-42),(106,-35)],"87543e",2)

def hand(c,x,y,k=1,number=None,alpha=1,write=None,rot=0):
    """Back of Ben's left fist. Only the first two marks are written on camera."""
    # The original Thursday notebook insert also requested a stray marked fist.
    if _page_insert.get()=="book" and number==100 and k<1: return
    if number in (20,50): write=None
    with local(c,x,y,k,rot):
        skin,edge="f2c9a4","a86852"
        box(c,-52,31,104,400,K.BLUE,19,4)
        box(c,-60,36,120,43,"224da4",12,3)
        # One silhouette from the little knuckle round the tucked thumb to the cuff.
        c.move_to(-49,54)
        for curve in [(-67,25,-79,-28,-73,-54),(-69,-74,-49,-78,-39,-68),
                      (-35,-87,-12,-90,-4,-78),(5,-95,29,-91,34,-76),
                      (55,-88,71,-72,69,-48),(68,-29,65,-22,66,-14),
                      (84,-28,92,-4,80,17),(73,30,59,41,48,54),
                      (30,63,-28,63,-49,54)]:
            c.curve_to(*curve)
        c.close_path()
        K._rgb(c,skin); c.fill_preserve()
        K._rgb(c,edge); c.set_line_width(2.3); c.stroke()
        for a,b in [(-39,-68),(-4,-78),(34,-76),(66,-14)]:
            line(c,[(a,b),(a-2,b+12),(a-1,b+19)],edge,2.3)
        for a,b in [(-56,-53),(-22,-64),(15,-68),(49,-64)]:
            line(c,[(a-6,b),(a+4,b-2)],"ffdfc0",5)
        c.save()
        if write is not None:
            tip=56*write-33
            c.rectangle(-60,-50,60+tip,105);c.clip()
        graphite(c,-5,5,111,number,alpha);c.restore()
        if write is not None: _writing(c,tip)

def crack(c,x,y,k=1,progress=1):
    for d in (-1,1):
        pts=[(x+d*k*a*progress,y+b*k*progress) for a,b in [(0,0),(33,8),(65,-6),(91,-1),(131,-18),(155,-14)]]
        line(c,pts,INK,4*k)
        line(c,[pts[2],(x+d*77*k*progress,y+16*k*progress)],INK,2*k)

def imprint(c,x,y,k=1):
    with local(c,x,y,k,-.12):
        oval(c,0,0,49,16,"805c4b",INK,3)
        for i in range(-3,4): line(c,[(i*11-3,-9),(i*11+2,8)],"523e38",4)

def ground(c,x,y,k,level,beat,loose="stone"):
    """Anchor at sole level. Material response is the only weight cue."""
    strength=LEVELS.index(level)/5
    a=beat["dip"]
    with local(c,x,y,k):
        if a:
            oval(c,0,0,83+42*strength,3+a*(4+6*strength),"503b33",a=.64*a)
            line(c,[(-138,-3),(-65,a*7),(65,a*7),(138,-3)],"71513f",4*a)
            crack(c,-20,3,.22+strength,a)
        for i in range(8):
            d=(-1)**i
            xx=d*(80+13*i)
            yy=6*math.sin(i*3.7)
            if beat["dust"]:
                oval(c,xx,-(15+i*3)*beat["dust"],9+i,5+i,"dac7a1",a=.58*beat["dust"])
            if loose=="washer":
                yy-=beat["hop"]*(20+i*3)
                oval(c,xx,yy,9,5,"c9d2d1",INK,2)
                oval(c,xx,yy,4,2,"536271")
            if loose=="stone":
                oval(c,xx,yy-beat["hop"]*(18+3*i),7,4,"a28866",INK,1)
        if loose=="spoon": spoon(c,126,-27*beat["hop"],1,beat["hop"]*.29)

def spoon(c,x,y,k=1,rot=0):
    with local(c,x,y,k,rot):
        line(c,[(-35,0),(29,0)],INK,9)
        line(c,[(-35,0),(29,0)],"cbd7db",5)
        oval(c,33,0,15,8,"e2edef",INK,2)

def plank(c,x,y,k=1,d=1,sink=0):
    with local(c,x,y,k,-d*.105):
        c.translate(90*d,0)
        w=290
        box(c,-145,0,w,32,"774537",4,3)
        box(c,-145,-7,w,29,"daa058",4,3)
        for a in (-134,37): box(c,a,-3,96,20,"c58446",2,2)
        for a in (-116,105): box(c,a,17,21,12,"737780",2,2)
        oval(c,124,2,8,6,"ffce54",INK,2)
        c.translate(-90*d,0)
        for a in (-17,13):
            line(c,[(a-8,-1),(a,-23),(a+8,-21),(a+12,19)],INK,8)
            line(c,[(a-8,-1),(a,-23),(a+8,-21),(a+12,19)],"995434",4)
        if sink: oval(c,90*d,32,151,18*sink,"887045")

def doors(c,r,sink=0):
    for lab,(x,y) in sorted(r["ankles"].items(),key=lambda item:item[1][1]):
        d=-1 if lab=="l" else 1
        plank(c,x,y+.039*r["h"],r["h"]/400,d,sink)

def duck(p):
    """Widen each planted stride. Keep library gait and ankle lift."""
    return dict(ankles={lab:(x+(.048 if lab=="r" else -.048),y)
                        for lab,(x,y) in p.get("ankles",{}).items()},
                motion_yaw=p.get("motion_yaw",0)*.62)

def rope(c,points,w=16):
    line(c,points,INK,w+5);line(c,points,"cc8432",w)
    for (x,y),(a,b) in zip(points,points[1:]):
        n=max(1,round(math.hypot(a-x,b-y)/w))
        for j in range(n):
            with local(c,x+(a-x)*(j+.5)/n,y+(b-y)*(j+.5)/n,w/16,math.atan2(b-y,a-x)):
                line(c,[(-4,6),(4,-6)],"ffda78",3)

def sandwich(c,x,y,k=1,bites=0,rot=0):
    with local(c,x,y,k,rot):
        c.push_group()
        for j,col in enumerate(("e8a04c","ffcb6c","71ad42","ce5145","fff1b5")):
            box(c,-48,-j*8+8,96,18,col,8,2)
        for i in range(5): oval(c,-33+14*i,-17+i%2*4,3,1.4,"d39a57")
        c.set_operator(cairo.OPERATOR_CLEAR)
        for i in range(bites):
            for j in range(3): oval(c,-48+15*i,-22+9*j,12,9,"ffffff")
        c.set_operator(cairo.OPERATOR_OVER);c.pop_group_to_source();c.paint()

def _skins(who):
    skin={"BEN":"f2c9a4","OMAR":"a8714c"}.get(who) or K.spec(who)["skin"]
    rgb=K.C(skin)[:3]
    return skin,"%02x%02x%02x"%tuple(int(255*v*f) for v,f in zip(rgb,(.62,.47,.44)))

def fist(c,who,r,lab,rot=0,k=1.):
    """Four knuckles over a rope, a handle or a cable."""
    x,y=r["hands"][lab]
    if who not in ("BEN","OMAR","ROSIE"):k*=K.hand_size(who)
    skin,edge=_skins(who)
    with local(c,x,y,.037*r["h"]/23*k,rot):
        for i in range(4):
            box(c,-24+11.6*i,-20+2*abs(i-1),13.2,38-3*abs(i-1),edge,6.4,0)
            box(c,-22.7+11.6*i,-18.7+2*abs(i-1),10.6,35.4-3*abs(i-1),skin,5.2,0)

def grasp(c,who,r,lab,d=None,k=1.):
    """Fingers round the thing the hand holds. They point away from the forearm, or to d."""
    x,y=r["hands"][lab]
    if d is None:d=-1 if M._forearm_dir(r,lab)[0]<0 else 1
    if who not in ("BEN","OMAR","ROSIE"):k*=K.hand_size(who)
    skin,edge=_skins(who)
    with local(c,x,y,.037*r["h"]/23*k):
        c.scale(d,1)
        oval(c,-3,1,20,24,skin,edge,1.6)
        for i in range(4):
            w=(25,31,30,23)[i]
            box(c,-4,-22.5+11.3*i,w+5.4,13,edge,6.4,0)
            box(c,-6,-21.2+11.3*i,w+6,10.4,skin,5.2,0)
        box(c,-10,-17,13,36,skin,6,0)

def flying(c,start,end,u,k=1,height=340,bites=1):
    a,b=start; x,y=end
    sandwich(c,a+(x-a)*u,b+(y-b)*u-height*4*u*(1-u),k,bites,math.tau*u)

def _grip(c,y,skin,edge):
    """Fingers curl behind the left edge, thumb rests on the margin."""
    with local(c,-170,y):
        _finger(c,[(-87,137),(-45,60),(-39,9)],skin,61,edge)
        for i in range(4):
            a=-57+22*i
            _finger(c,[(-41,a+24),(-25,a+5),(-3,a)],skin,19,edge)
        _finger(c,[(-50,66),(-26,30),(0,-2),(8,-24)],skin,28,edge)
        line(c,[(5,-22),(2,-14)],"d79c79" if skin=="a8714c" else "ffe0c6",13)
        line(c,[(-9,4),(-1,8)],edge,1.6)

def page(c,x,y,k=1,kind="book",rot=0,*,grip=None,skin=None):
    with local(c,x,y,k,rot):
        box(c,-171,-207,342,423,"68433c",8,4)
        box(c,-168,-210,336,419,PAPER,5,4)
        for j in range(13): line(c,[(-152,-160+j*29),(152,-160+j*29)],BLUE_LINE,1,.6)
        rows={"book":["Omar’s notebook","MON    I’m fine.      ×2","TUE     I’m fine.      ×5","WED   I’m fine.    ×20","THU    I’m fine.    ×50","FRI      I’m fine.  ×100"],
              "letter":["Dear Ben,","I won’t be there on","Saturday. I’m staying","here, for good. Please","tell Rosie for me.","You’re so good at","carrying things."]}[kind]
        for i,s in enumerate(rows):
            text(c,-143,-175+i*58,s,25,PEN,"URW Chancery L" if kind=="letter" else "Nunito",False,"l",.18,290)
        if kind=="book":
            for j in range(15): line(c,[(-178,-192+j*27),(-154,-192+j*27)],INK,5)

        if grip is None: grip=k>=.75
        if grip:
            if kind=="book": _grip(c,-14,skin or "a8714c","694238")
            else: _grip(c,99,skin or "f8c39a","ac6d55")

def envelope(c,x,y,k=1,state="post"):
    if state=="open": return page(c,x,y,k,"letter",-.035)
    with local(c,x,y,k*(.93 if state=="pocket" else 1),-.03 if state=="pocket" else .03):
        P.envelope(c,0,0,130,72)
        text(c,-35,15,"Ben",19,PEN,slant=.2)
        if state=="pocket":
            box(c,-64,-7,128,50,K.BLUE,10,2)
            line(c,[(-58,0),(58,0)],"84aff5",2)

def flat_letter(c,x,y,k=1):
    """The envelope lying on a table: squashed and turned with the surface."""
    c.save();c.translate(x,y);c.scale(1,.36)
    oval(c,3,7,72*k,46*k,"3a2430",None,a=.25)
    with local(c,0,0,k,-.13):
        P.envelope(c,0,0,130,84);text(c,-35,20,"Ben",22,PEN,slant=.2)
    c.restore()

def note(c,x=856,y=611,k=1):
    with local(c,x,y,k,-.047):
        box(c,-77,-55,154,110,"fff394",3,2)
        box(c,-21,-61,42,16,"ead8ac",1,1)
        for i,s in enumerate(("Gone to the fair.","See you at the top.")):
            text(c,0,-15+30*i,s,16,INK,slant=.13,w=143)

def plate(c,x,y,k=1):
    oval(c,x,y,48*k,16*k,"ffffff",INK,2*k)
    oval(c,x,y,36*k,11*k,"ebf6fa","aebfd4",k)

def cello(c,x,y,k=1,d=1):
    with local(c,x,y,k,-d*.25):
        P.cello(c,0,0)

def umbrella(c,x,y,k=1,rot=0,col="974e77"):
    with local(c,x,y,k,rot):
        line(c,[(0,-292),(0,15),(14,24),(25,15)],INK,7)
        for i in range(-2,2):
            a=i*84
            c.move_to(0,-277)
            c.curve_to(a*.7,-274,a,-226,a,-188)
            c.curve_to(a+30,-211,a+50,-211,a+84,-188)
            c.curve_to(a+84,-225,(a+84)*.66,-274,0,-277)
            K._rgb(c,col if i%2 else "f0b456");c.fill_preserve();K._rgb(c,INK);c.set_line_width(3);c.stroke()

def snapshot(c,x,y,k=1,t=0):
    """Omar’s angry goose photograph and the two-hour wait."""
    with local(c,x,y,k,-.05):
        box(c,-181,-180,362,368,PAPER,4,3)
        box(c,-165,-163,330,246,"98c7c3",2,2)
        box(c,-165,21,330,62,"87969f",2,2)
        goose(c,-31,48,1+.09*bell(t,0,.5),t)
        for j in range(2):
            a,b=87*j-113,135
            oval(c,a,b,34,34,"fff9ee",PEN,3)
            line(c,[(a,b-26),(a,b),(a+18,b+(-10 if not j else 10))],PEN,4)
        text(c,96,135,"9 lb",39,PEN,slant=.15)

NAMES="""Al Bea Cal Dee Eva Fay Gus Hal Ivy Jay Kim Leo Mai Ned Ola Pip Rae Sam Uma Vic Wes Zoe
Amy Bo Cy Dom Eli Flo Gil Han Ida Jo Kai Liv Max Noa Ori Pat Ren Sol Tom Val Wyn Zak
Ava Ben Chi Dan Emi Fox Gia Hugo Ian Jan Kit Lou Mel Nia Ora Pam Rex Sue Tim Una Viv Xia
Ada Bob Cam Dot Ed Fran Geo Hope Iz Jim Kat Lin Mo Nat Opal Paz Roy Sid Ted Uri Van Will
Ash Brock Cia Drew Eve Finn Ana Joy Ken Luz Ray""".split()
def plaster(c,r,signed=False):
    _,(x,y),(a,b),_=next(arm for arm in r["arms"] if arm[2]==r["hands"]["l"])
    h=r["h"]
    with local(c,x,y,h/400,math.atan2(b-y,a-x)):
        w=math.hypot(a-x,b-y)*400/h
        skin,edge=_skins("OMAR")
        if signed:                                          # seen large: a real hand, not a ball
            oval(c,w+5,0,15,14.5,skin,edge,1)
            for i in range(4):box(c,w+7,-13.6+6.7*i,(17,21,20,15)[i],7.4,skin,3.6,1);line(c,[(w+15,-11.8+6.7*i),(w+15,-8.2+6.7*i)],edge,.5)
            box(c,w-1,-12,13,24,skin,5,0)
            with local(c,w+3,11,1,.5):box(c,-3,-4,19,8,skin,4,1)
        else:oval(c,w+7,0,14,14,skin,INK,1.8)               # his own hand comes out of the cast
        box(c,-8,-17,w+6,34,"fffdf1",9,3)
        for j in range(3):
            z=w*(.2+.25*j);line(c,[(z,-16),(z-6,16)],"dedddd",1)
        if signed:
            for j in range(99):
                a=(j%11)*(w-15)/11-4
                b=-13+(j//11)*3.2
                with local(c,a,b+.36*math.sin(j*13),1,.10*math.sin(j*4)):
                    text(c,0,0,NAMES[j],2.25,("774161","376164",PEN)[j%3],
                         "Nunito" if j%2 else "URW Chancery L",j%4==1,slant=.22,w=(w-15)/13)
            poly(c,[(w-10,7),(w-17,-6),(w-11,-3),(w-8,-10),(w-6,-3),(w-1,-6)],"815538",1)

def goose(c,x,y,k=1,t=0):
    with local(c,x,y,k):
        for a in (-28,26):
            line(c,[(a,-36),(a,0),(a+24,0)],"e59025",10)
        oval(c,0,-63,79,46,"fffaf2",INK,4)
        with local(c,-7,-69,1,.63*math.sin(t*16)):
            oval(c,-31,-11,55,26,"e2e6ef",INK,3)
        for col,w in [(INK,35),("fffaf2",27)]:
            line(c,[(55,-66),(61,-127),(84,-153)],col,w)
        oval(c,86,-156,32,26,"fffaf2",INK,4)
        for d in (-1,1): poly(c,[(108,-160),(151,-154+d*12),(109,-153)],"ffaf32",2)
        oval(c,93,-159,5,5,INK)
        line(c,[(80,-172),(102,-162)],INK,5)

class StateWarning(UserWarning):
    pass

def hv_state(shot,**actual):
    """Compare declared shot state with the end of the line. Frame calls this for explicit overrides."""
    lid=shot.line["id"]
    expected=cast.state(lid,shot.stage)
    given={**getattr(shot,"hv",{}),**actual}
    if "plate" in given: given["plates"]=given["plate"]
    if shot.stage.startswith(("gorge","hv_gorge_")):
        given.setdefault("snow","snow" in shot.stage or "dusk" in shot.stage)
    hits=[]
    for key in ("number","doors","plaster","plates","snow"):
        if key not in given: continue
        val=given[key]
        if key=="doors": val=bool(val)
        if val==expected[key]: continue
        if key=="doors" and lid=="c03_n8": continue
        if key=="plates" and lid=="c02_n7" and val==3: continue
        if key=="number" and (lid=="c07_n13" and val in LEVELS or
                              lid in JUMPS and val==JUMPS[lid][0] or
                              lid=="c03_n2" and val is None or lid=="c03_n3" and val==2): continue
        hits.append(f"{shot.id} {key}={val}, expected {expected[key]}")
    for msg in hits: warnings.warn(msg,StateWarning,stacklevel=2)
    return hits

class Frame:
    def __init__(self,s,*,set_live=True,fine=None,write=None,memory=False,**options):
        self.s,self.t,self.id=s,s.u,s.shot.line["id"]
        self.data=cast.state(self.id,s.stage)
        self.options,self.set_live=options,set_live
        if "plate" in options: options["plates"]=options.pop("plate")
        if not memory: hv_state(s.shot,**options)
        for key in ("number","plaster","snow","doors","plates"):
            if key in options: self.data[key]=options.pop(key)
        self.number=self.data["number"]
        self.thunk=None
        self.beat=None
        self.who="MOM" if self.id=="c08_m1" else "BEN"
        if self.id=="c07_n13":
            self.beat=signature(self.id,s.t-s.shot.line["t0"])
        elif self.id in JUMPS and fine is not False:
            if fine is None and self.id in ("c03_n6","c04_n2") and "kitchen" not in s.stage:
                fine=False
            if fine is not False:
                if fine is None or fine=="voice":
                    fine=self.said("slept" if self.id=="c04_n2" else "fine")
                self.thunk=fine
                self.beat=signature(self.id,self.t-fine)
        elif write is not None and self.id in ("c03_n2","c03_n3"):
            self.beat=signature(self.id,self.t-write)
        if self.beat: self.number=self.beat["number"]

    def __enter__(self): return self

    def __exit__(self,exc,*a):
        if exc or not self.set_live: return
        s,opt=self.s,self.options
        stage=SL.parse(s.stage)[0]
        if stage.startswith("hv_gorge_"):
            self.crossing()
            return
        if stage=="hv_kitchen":
            opt["plates"]=self.data["plates"]
            if opt.pop("note",self.id.startswith("c06")): s.put(900,note)
        if stage=="hv_hall":
            if opt.pop("post",self.id=="c02_n8"):
                s.put(955,lambda c:envelope(c,389,970,1.04))
            if self.id=="c02_b2" and self.beat:
                s.put(899,lambda c:box(c,301,782-16*self.beat["hop"],174,17,"eab04a",2,2))
            if self.id=="c08_n3":opt.setdefault("state","cello")
            if self.id=="c04_n11":opt.setdefault("state","hole")
        if stage=="hv_bedroom":
            if opt.pop("envelope_on",self.id=="c03_n14"):
                s.put(932,lambda c:flat_letter(c,P.desk_xy[0],P.desk_xy[1]+5,.95))
            opt["envelope_on"]=False
        if stage=="hv_yard":
            weight=self.beat["weight"] if self.beat else self.data["weight"]
            opt.setdefault("value",140*weight if self.id not in ("c08_n1","c08_n2") else 14000)
            if self.id=="c03_b1" and self.beat: opt.setdefault("jump",self.beat["hop"])
        if stage=="hv_field":opt.setdefault("rope",False)
        if stage=="hv_hill" and self.id=="c06_n5":opt.setdefault("alarm",1)
        if self.data["snow"] and stage in ("hv_hill","hv_buses") and "night" not in s.stage:
            s.put(1500,lambda c:FX.snow(c,0,0,s.u*.39,1350,width=2400,k=.33))
        sets.live(s,**opt)

    def crossing(self):
        s,opt=self.s,self.options
        v,_=G.parse(s.stage)
        if v in ("station","ben","face"):
            if v=="ben" or opt.get("cable") in ("line","ben"):
                opt.setdefault("doors",2 if self.data["doors"] is True else int(self.data["doors"]))
            face=dict(opt.get("face") or {})
            if self.beat:face.setdefault("lean",-.055*self.beat["relax"])
            if s.shot.dialogue:face.setdefault("mouth",self.voice("BEN"))
            opt["face"]=face
        def paint(c):
            r=G.draw(c,s.stage,s.u,**opt)
            if not isinstance(r,dict) or "hands" not in r or v not in ("station","face","ben"): return
            with local(c,*((-886,-492,2.05) if v=="ben" else (0,0,1))):
                self.mark(c,r)
                if v!="face":
                    for ax,ay in r["ankles"].values():
                        line(c,[(ax-12,ay-5),(ax+10,ay+7),(ax+6,ay+23)],"79452e",7)
                    if self.beat and self.id=="c07_n13":
                        floor=r["floor"]
                        ground(c,865,floor,1,100,self.beat,None)
                        line(c,[(706,floor+22),(706,floor+10-15*self.beat["hop"])],INK,5)
                        oval(c,706,floor+10-15*self.beat["hop"],7,3,"bbc7d3",INK,2)
            if s.shot.dialogue and s.shot.line["who"]=="BEN":
                if v=="ben":
                    x,y,rad=r["head"]
                    r=dict(r,head=(2.05*x-886,2.05*y-492,rad*2.05))
                s.rigs["BEN"]=r
        s.put(-100,paint)

    def mark(self,c,r):
        graphite(c,*r["hands"]["l"],r["h"]*.054,self.number,self.beat["alpha"] if self.beat else 1)
    def voice(self, who):
        from filmkit import core
        return core.speaking(self.s.shot, self.s.t) if self.s.shot.line["who"] == who else 0.

    def said(self, word=None, n=0):
        """second in this shot at which the word (default: the first) of the line begins: yes=f.said("yes")"""
        ws = [w for w in self.s.shot.line["words"] if word is None or w[2].lower().strip(".,!?…") == word.lower()]
        start = self.s.t - self.s.u
        return ws[min(n, len(ws) - 1)][0] - start if ws else 0.

    def face(self,who,d=1,over=None,duck_walk=False):
        def apply(p):
            q=dict((over(p) if callable(over) else over) or {})
            if who=="MOM" and "blink" not in q:
                q["blink"]=max(.19,p.get("blink",0))
            if duck_walk and p.get("ankles"):q.update(duck(p))
            q.update(cast.detail(who,{**p,**q},who=="ROSIE" and "gorge" in self.s.stage))
            if self.beat and who==self.who:
                k=self.beat["smile"]
                if k:
                    q.update(emo="sad")
                    own_mouth(q,k,self.voice(who))
            return seal(who,p,q)
        return apply

    def _after(self,who,extra=None):
        def paint(c,r):
            if who=="OMAR" and self.data["plaster"]: plaster(c,r,self.data["signed"])
            if who=="BEN" and self.data["doors"]: doors(c,r)
            if extra: extra(c,r)
            if who=="BEN": self.mark(c,r)
        return paint

    def _args(self,who,kw,walk=False):
        over=kw.pop("over",None)
        after=kw.pop("after",None)
        if "emo" in kw:
            emo=kw.pop("emo")
            old=over
            over=lambda p:dict((old(p) if callable(old) else old) or {},emo=emo)
        return {**cast.clothes(who,self.id,self.s.stage),**kw,
                "over":self.face(who,over=over,duck_walk=walk and who=="BEN" and self.data["doors"]),
                "after":self._after(who,after)}

    def _yield(self,who,x,y,k):
        if who!=self.who or not self.beat or self.id not in JUMPS: return 0
        kitchen="kitchen" in self.s.stage
        loose=None if kitchen or "hall" in self.s.stage else "washer" if "yard" in self.s.stage else "stone"
        self.put(y-1,lambda c:ground(c,x,y,k,JUMPS[self.id][1],self.beat,loose))
        if kitchen:
            self.put(1220,lambda c:spoon(c,1715,981-42*self.beat["hop"],1.15,.28*self.beat["hop"]))
        return 7*k*self.beat["dip"]

    def on(self,who,move="idle",at="center",d=1,*,back_cello=False,**kw):
        x,y=self.s.xy(at)
        k=self.s.scale(y)
        shift=self._yield(who,x,y,k)
        args=self._args(who,kw)
        if shift:
            # Translate the pose, keeping the mark's original perspective scale.
            base=args["over"]
            args["over"]=lambda p:dict(base(p),root_y=p.get("root_y",0)+shift/K.height(who,k))
        if back_cello:
            self.put(y-.1,lambda c:cello(c,x-d*82*k,y-135*k,k*.69,d))
        self.s.on(who,move,(x,y),d,**args)

    def arm_around(self,a,b,at="center",d=1,*,amount=1,over=None):
        """Queue a then b at a shared midpoint. d=1 puts a on the left.
        The inner sleeve stays behind b. Only the fingers wrap onto the far shoulder.
        """
        s=self.s
        x,y=s.xy(at)
        k=s.scale(y)
        h=K.height(a,k)
        u=max(0,min(1,amount))
        side="r" if d>0 else "l"
        gap=.174*max(h,K.height(b,k))
        ax,bx=x-d*gap,x+d*gap
        def pose(w,facing):
            p=M.pose("idle",self.t,facing,w)
            p.update(face_roll=.055*facing*u,face_yaw=.28*facing)
            extra=(over or {}).get(w,{})
            p.update(extra(p) if callable(extra) else extra)
            return p
        pa,pb=pose(a,d),pose(b,-d)
        target=M.probe(b,bx,y,pb,self.t,k)
        sx,sy=max((arm[0] for arm in target["arms"]),key=lambda pt:d*pt[0])
        start=M.probe(a,ax,y,pa,self.t,k)["hands"][side]
        wrist=(start[0]*(1-u)+(sx-d*.012*h)*u,
               start[1]*(1-u)+(sy-.012*h)*u-.095*h*math.sin(math.pi*u))
        pa["reach"]={**pa.get("reach",{}),side:K.local(wrist,a,ax,y,h,pa)}
        def wrap(c,r):
            if u<.82: return
            source=s.rigs[a]
            c.push_group()
            wx,wy=source["hands"][side]
            with local(c,wx,wy,h/400):
                cuff=K.ch_for(a).top
                c.set_source_rgb(*cuff)
                c.arc(-d*3,-10,13,0,TAU)
                c.fill()
            M._hand(c,a,source,side)
            if a=="BEN" and side=="l": self.mark(c,source)
            c.pop_group_to_source()
            c.paint_with_alpha(ramp(u,.82,1))
        self.on(a,at=(ax,y),d=d,p=pa)
        self.on(b,at=(bx,y),d=-d,p=pb,after=wrap)

    def seat(self,who,seat,move="sofa",d=None,**kw):
        loc=SL.seat(self.s.stage,seat)
        self._yield(who,loc["x"],loc["floor"],loc["ppm"]/K.PPM)
        args=self._args(who,kw)
        if self.beat and who==self.who and self.id in JUMPS:
            over=args["over"]
            args["over"]=lambda p:dict(over(p),root_y=p.get("root_y",0)+.013*self.beat["dip"])
        self.s.seat(who,move,seat,d=d,**args)

    def walk(self,who,start,end,t0=.2,**kw):
        return self.s.walk(who,start,end,t0,**self._args(who,kw,True))

    def pair(self,name,who,at="center",start=0.,d=1,over=None,after=None,**kw):
        faces={w:self.face(w,over=(over or {}).get(w)) for w in who}
        wear={w:cast.clothes(w,self.id,self.s.stage) for w in who}
        wear.update(kw.pop("wear",{}))
        def done(c,r):
            for w in who:self._after(w)(c,r[w])
            if after:after(c,r)
        self.s.pair(name,who,at,start,d,over=faces,after=done,wear=wear,**kw)

    def put(self,y,fn,layer=0):
        # Scope legacy hand replacements to the two full-page inserts only.
        if self.id in ("c05_n4","c05_n8") and self.s.shot.action in (
                "tuesday","thursday","dear","for_good","last_line"):
            def insert(c):
                token=_page_insert.set("book" if self.id=="c05_n4" else "letter")
                try: fn(c)
                finally: _page_insert.reset(token)
            self.s.put(y,insert,layer)
        else:
            self.s.put(y,fn,layer)

    def dialogue(self,left,right,listen="idle"):
        for (w,p),d in zip((left,right),(1,-1)):
            self.on(w,"talk" if self.s.shot.line["who"]==w else listen,p,d)

    def row(self,people,marks,move="idle",d=1,delay=.12,**kw):
        for j,(w,p) in enumerate(zip(people,marks)):
            self.on(w,move,p,d,t=max(0,self.t-delay*j),**kw)

    def hand(self,x=1200,y=660,k=4,**kw):
        self.put(1700,lambda c:hand(c,x,y,k,self.number,self.beat["alpha"] if self.beat else 1,**kw))

def dialogue(s,left,right,**options):
    with Frame(s,**options) as f:f.dialogue(left,right)

SWEEPS={}
def cut(key,action,view="medium",size="medium",dlg=False,*,sweep=None):
    from filmkit.chapters import beat
    if sweep:SWEEPS[action]=sweep
    if SL.parse(key)[0] in ("hv_kitchen","hv_bedroom") and action in ("outside","clean_plate","read_note","promise"):
        key+="+withsnow"
    if SL.parse(key)[0]=="hv_hill" and not SL.parse(key)[2]:
        if action.startswith("c02_"): key+="+pavement"
        elif action.startswith("six_"): key+="+withsnow"
    return beat(sets.stage(key),view,action,size,dlg)
def frame(key, *people, size="medium"):
    """camera round people: (name, mark or (x, y)) ...; size full | medium | close"""
    key = sets.stage(key); b = []
    for name, p in people:
        x, y = SL.marks(key)["stand"][p] if isinstance(p, str) else p; h = K.height(name, SL.ppm(key, y) / K.PPM)
        b.append((x - .36 * h, x + .36 * h, y - 1.18 * h, y + dict(full=.13, medium=-.36, close=-.62)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))


def seat_frame(key, *people, size="medium"):
    """the same for sitters: (name, seat) ..."""
    key = sets.stage(key); b = []
    for name, seat in people:
        q_ = A.on_seat(SL, key, seat, name); h = K.height(name, q_["scale"]); x, y = SL.seat(key, seat)["x"], SL.seat(key, seat)["y"]
        b.append((x - .40 * h, x + .40 * h, y - .80 * h, y + dict(full=.36, medium=.05, close=-.20)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))



FIRST_CAM=(1200,675,.80)
def first_picture(s):
    """One shared Friday composition, with a strand threaded through actual rig grips."""
    with Frame(s,sink=.60) as f:
        for i,w in enumerate(cast.TEAM):
            x=222+124*i
            y=984+i*8
            h=K.height(w,s.scale(y))
            def strain(p,w=w,x=x,y=y,h=h):
                return A.touch(p,w,x,y,s.scale(y),l=(x+.055*h,783+x*.024),r=(x+.157*h,785+x*.024))
            f.on(w,"pull",(x,y),1,t=f.t+i*.13,over=strain)
        def bite(p):
            return A.touch(dict(p,emo="neutral",motion_yaw=-.22,face_yaw=-.47),
                           "BEN",1940,1100,s.scale(1100),l=(1820,829),r=(1935,809+9*math.cos(s.u*5)))
        f.on("BEN","idle","ben",-1,over=bite)
        def grips(c):
            hands=[(w,lab) for w in cast.TEAM for lab in ("l","r")]+[("BEN","l")]
            pts=sorted(s.rigs[w]["hands"][lab] for w,lab in hands)
            rope(c,[(-20,782),*pts],17)
            for w,lab in hands: fist(c,w,s.rigs[w],lab)
            r=s.rigs["BEN"]
            f.mark(c,r)
            x,y=r["hands"]["r"]
            sandwich(c,x-24,y-23,.92,int(s.u>.85),-.11)
            grasp(c,"BEN",r,"r",-1)
        f.put(1150,grips)

def first_cut():
    return cut("hv_field:day","first_picture",FIRST_CAM,"wide")

def sweep(c,u,previous,back=False):
    """World already painted underneath. Pivot below the bottom edge over 400 ms."""
    if not 0<=u<.4:return
    with local(c,960,1240):
        if back:c.scale(-1,1)
        angle=-math.pi+.11+(math.pi-.22)*ramp(u,0,.4)
        c.save()
        c.move_to(0,0);c.arc(0,0,2200,angle,.1);c.close_path();c.clip()
        if back:c.scale(-1,1)
        c.set_source_surface(previous,-960,-1240);c.paint()
        c.restore()
        c.rotate(angle)
        poly(c,[(0,-45),(1840,-2),(1870,0),(1840,2),(0,45)],"da9639",6)
        line(c,[(20,-34),(1720,-2)],"ffdf83",7)

if __name__=="__main__":
    _sys.modules.setdefault("hv_kit",_sys.modules[__name__])
    _check(_sys.argv[1],_sys.argv[2:])

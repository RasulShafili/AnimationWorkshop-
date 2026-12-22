"""Last Place set kit: pieces used by several lp_* sets. Everything in metres through the active camera (K.pt), see sets_engine.Cam."""
import math
import random

import cairo
import lp_world as LP
import sets_engine as R
import la_moves as M
from sets_engine import (K, S, N, I, Cam, W, H, INK, WHITE, IVORY, GOLD, GOLD2, NAVY, CRIM, rect, poly, oval, line, grad, halo, label, lt, dk, hexmix,
                         register, stage, box_floor)
import sets_lib as SL

BRICK, BRICK2, CREAM, TEAL, TEAL2, TEAL3 = "bd5341", "a94536", "fbf1dc", "2f8f8a", "1f6a66", "bfe0d8"
SEAT = M.SOFA_SEAT("BEN") * 1.40                       # metres: bench top above the step that fits every sitter of la_cast
LANE = 1.22


def reg_layers(name, info=None, **layers):
    SL.LAYERS.setdefault(name, {}).update(layers)
    if info:
        S.INFO[name] = info


def clipped(c, pts):
    c.save(); c.new_path()
    for p in pts:
        c.line_to(*p)
    c.close_path(); c.clip()


# ------------------------------------------------------------------ floor
def fquad(c, x0, x1, z0, z1, col, a=1.):
    poly(c, [K.pt(x0, 0, z1), K.pt(x1, 0, z1), K.pt(x1, 0, z0), K.pt(x0, 0, z0)], col, 0, a, out=False)


def floor_text(c, text, xm, z, size, col=WHITE, a=.95, turn=0, sx=1.):
    """letters painted on the ground, true perspective. size = letter height in metres, turn = quarter turns (1: read from the left)"""
    t = cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 8, 8))
    t.select_font_face("Nunito", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); t.set_font_size(100)
    e = t.text_extents(text)
    t.set_tolerance(.6); t.move_to(-e.x_bearing - e.width / 2, -e.y_bearing - e.height / 2); t.text_path(text)
    k = size / 72.
    ca, sa = ((1, 0), (0, 1), (-1, 0), (0, -1))[turn % 4]
    c.new_path()
    for kind, p in t.copy_path_flat():
        if kind == cairo.PATH_CLOSE_PATH:
            c.close_path()
            continue
        u, v = p[0] * k * sx, -p[1] * k
        q = K.pt(xm + u * ca + v * sa, 0, max(.3, z - u * sa + v * ca))
        c.move_to(*q) if kind == cairo.PATH_MOVE_TO else c.line_to(*q)
    c.set_source_rgba(*I.C(col), a); c.fill()


def lanes_side(c, z0, x0=-60, x1=60, n=8, col=BRICK, col2=BRICK2, wear=5):
    """n lanes running across the picture; lane 8 (Ben) is the nearest. z0 = near edge."""
    zf = z0 + n * LANE
    y1, y0 = K.pt(0, 0, zf)[1], K.pt(0, 0, z0)[1]
    grad(c, -20, y1, W + 40, y0 - y1 + 1, hexmix(col, "ffe2c0", .12), col)
    for i in range(0, n, 2):
        fquad(c, x0, x1, z0 + i * LANE, z0 + (i + 1) * LANE, col2, .28)
    rng = random.Random(wear)
    for _ in range(420):                                                 # rubber grain
        z = z0 + n * LANE * rng.random(); x = rng.uniform(-1.2, 1.2) * z * W / 2 / K.pz(1)
        u, v = K.pt(x, 0, z); p = K.pz(z)
        oval(c, u, v, rng.uniform(.03, .10) * p, .012 * p, rng.choice((dk(col, .18), lt(col, .18))), 0, .35, out=False)
    for _ in range(16):                                                  # worn streaks along the lanes
        z = z0 + LANE * (rng.randrange(n) + rng.uniform(.3, .7)); x = rng.uniform(-14, 14)
        fquad(c, x, x + rng.uniform(1.5, 5), z, z + .10, lt(col, .25), .35)
    for i in range(n + 1):
        z = z0 + i * LANE
        fquad(c, x0, x1, z - .03, z + .03, WHITE, .95)


def lanes_deep(c, x0, z0=.4, z1=140, n=8, col=BRICK, col2=BRICK2):
    """lanes running away from the camera: lane 1 starts at x0 on the left, lane 8 is the last on the right."""
    x1 = x0 + n * LANE
    pts = [K.pt(x0, 0, z1), K.pt(x1, 0, z1), K.pt(x1, 0, z0), K.pt(x0, 0, z0)]
    poly(c, pts, col, 0, out=False)
    clipped(c, pts)
    g = cairo.LinearGradient(0, pts[0][1], 0, H); g.add_color_stop_rgba(0, *I.C("ffd9b0"), .45); g.add_color_stop_rgba(.5, *I.C("ffd9b0"), 0); c.set_source(g); c.paint()
    for i in range(0, n, 2):
        fquad(c, x0 + i * LANE, x0 + (i + 1) * LANE, z0, z1, col2, .28)
    rng = random.Random(4)
    for _ in range(420):
        z = z0 + 22 * rng.random() ** 2; x = rng.uniform(x0, x1); u, v = K.pt(x, 0, z); p = K.pz(z)
        oval(c, u, v, rng.uniform(.012, .035) * p, rng.uniform(.006, .02) * p, rng.choice((dk(col, .18), lt(col, .18))), 0, .4, out=False)
    c.restore()
    for i in range(n + 1):
        fquad(c, x0 + i * LANE - .03, x0 + i * LANE + .03, z0, z1, WHITE, .95)


def grass(c, z0, z1, top="8cc866", bot="6db454", seed=2, n=500, stripes=1.6, zt=None):
    """mown grass band from z1 (far) to z0 (near; <.6 = to the lower edge) with tufts and flowers"""
    y1 = K.pt(0, 0, z1)[1]; y0 = K.pt(0, 0, z0)[1] if z0 > .6 else H + 10
    grad(c, -20, y1, W + 40, y0 - y1 + 1, top, bot)
    if stripes:
        k = -60
        while k < 60:
            pts = [K.pt(k * stripes, 0, z1), K.pt((k + 1) * stripes, 0, z1), K.pt((k + 1) * stripes, 0, max(z0, .5)), K.pt(k * stripes, 0, max(z0, .5))]
            poly(c, pts, lt(bot, .16), 0, .45, out=False); k += 2
    rng = random.Random(seed)
    for _ in range(n):
        z = z0 + (min(z1, zt or 30) - z0) * rng.random() ** 1.7; z = max(z, .6)
        x = rng.uniform(-1.15, 1.15) * z * W / 2 / K.pz(1); u, v = K.pt(x, 0, z); p = K.pz(z)
        for d in (-1, 0, 1):
            line(c, ((u + d * .02 * p, v), (u + d * .05 * p, v - rng.uniform(.04, .09) * p)), rng.choice((dk(bot, .2), lt(top, .3), dk(bot, .1))), max(1.2, .011 * p))
        if rng.random() < .07 and z < 14:
            oval(c, u, v - .07 * p, .022 * p, .022 * p, rng.choice(("ffffff", "ffe27a", "ffd0dc")), 1, out=False)


# ------------------------------------------------------------------ stands
def step_h(k, h0, rise):
    return h0 + k * rise


def bleacher(c, x0, x1, z0, rows=5, dep=.85, rise=.44, h0=.5, col=TEAL, wall=CREAM, plank="f3dfb8", aisles=(), aw=1.1):
    """open benches facing us. Row k: feet on the step (h0 + k*rise) at z0 + k*dep, bench SEAT above it. aisles = x of the stairs."""
    for k in reversed(range(rows)):
        z, h = z0 + k * dep, step_h(k, h0, rise)
        K.quad(c, x0, x1, 0, h, z, dk(wall, .05 + .02 * (k % 2)), 1.6)                       # riser
        K.hquad(c, x0, x1, z, z + dep, h, lt(wall, .3), 1.4)                               # step
        line(c, (K.pt(x0, h - .04, z), K.pt(x1, h - .04, z)), col, max(2, .05 * K.pz(z)))
        zb = z + dep * .42
        cuts = [x0] + [q for a in aisles for q in (a - aw / 2, a + aw / 2)] + [x1]
        for a, b in zip(cuts[::2], cuts[1::2]):
            n = max(2, int((b - a) / 1.6))
            for i in range(n + 1):
                x = a + .15 + (b - a - .3) * i / n
                K.quad(c, x - .035, x + .035, h, h + SEAT - .05, zb + .1, dk(col, .2), 1)
            K.box3(c, a, b, zb, zb + .30, h + SEAT - .06, h + SEAT, plank, lw=1.5)
        for a in aisles:                                                     # half steps
            K.box3(c, a - aw / 2, a + aw / 2, z - .02, z + dep * .5, h, h + rise / 2, "e9ddc4", top="fff8e6", lw=1.2) if k < rows - 1 else None
            line(c, (K.pt(a - aw / 2, h + rise / 2, z), K.pt(a + aw / 2, h + rise / 2, z)), "f0c23c", max(1.5, .04 * K.pz(z)))


def bleacher_spots(cam, x0, x1, z0, rows=5, per=12, dep=.85, rise=.44, h0=.5, aisles=(), aw=1.3, seed=0):
    """matching seats for A.Audience(spots, bench=None) / lp_crowd: [dict(x, y, h, row, i, xm, z)], far to near"""
    rnd, out = random.Random(seed), []
    for k in reversed(range(rows)):
        z, h = z0 + k * dep, step_h(k, h0, rise)
        zf = z + dep * .16
        n = per
        for i in range(n):
            xm = x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-.08, .08)
            if any(abs(xm - a) < aw / 2 + .15 for a in aisles):
                continue
            x, y = cam.pt(xm, h, zf)
            out.append(dict(x=x, y=y, h=1.40 * cam.pz(zf), row=rows - 1 - k, i=i, xm=xm, z=zf, hm=h))
    return out


# ------------------------------------------------------------------ outdoor pieces
def mesh_fence(c, x0, x1, z, hm=1.8, step=2.4, col="8fa3a0", a=.55):
    p = K.pz(z)
    ax, ay = K.pt(x0, 0, z); bx, by = K.pt(x1, hm, z)
    c.save(); c.rectangle(ax, by, bx - ax, ay - by); c.clip()
    d = max(9, .16 * p); hh = ay - by
    u = ax - hh
    while u < bx + hh:
        line(c, ((u, ay), (u + hh, by)), col, max(1, .012 * p), a); line(c, ((u, by), (u + hh, ay)), col, max(1, .012 * p), a); u += d
    c.restore()
    x = x0
    while x <= x1 + .01:
        q, t = K.pt(x, 0, z), K.pt(x, hm + .06, z); line(c, (q, t), dk(col, .25), max(3, .07 * p)); oval(c, t[0], t[1], .05 * p, .05 * p, dk(col, .1), 1); x += step
    for h in (hm, .06):
        line(c, (K.pt(x0, h, z), K.pt(x1, h, z)), dk(col, .25), max(2.5, .05 * p))


def tree_line(c, z, x0, x1, seed=0, hm=(5, 8), cols=("6aa04e", "8cc066", "4f8a42"), step=3.2, pine=.2):
    rng = random.Random(seed); x = x0
    while x < x1:
        K.tree3(c, x, z + rng.uniform(-1, 1), rng.uniform(*hm), rng.randrange(99), cols, kind="pine" if rng.random() < pine else "round"); x += rng.uniform(.6, 1.5) * step


def hills(c, y, cols=("a8d0b4", "8cc09a"), seed=1, amp=70):
    rng = random.Random(seed)
    for j, col in enumerate(cols):
        pts = [(-40, y + 40)]
        a, b = rng.uniform(0, 6), rng.uniform(0, 6)
        for i in range(61):
            u = i / 60; pts.append((-40 + (W + 80) * u, y - amp * (1 - .4 * j) * (.55 + .3 * math.sin(a + u * 7) + .15 * math.sin(b + u * 17)) + 24 * j))
        pts.append((W + 40, y + 40)); poly(c, pts, col, 0, out=False)


def skyline(c, y, seed=3, cols=("b9cfe0", "a7c1d6"), hh=(50, 190), lit=0., wd=(46, 110), x0=-30, x1=W + 30, win="eaf6ff"):
    rng = random.Random(seed)
    for j, col in enumerate(cols):
        x = x0 + j * -20
        while x < x1:
            w, h = rng.uniform(*wd), rng.uniform(*hh) * (1 - .35 * j)
            rect(c, x, y - h, w, h + 6, col)
            if rng.random() < .3:
                line(c, ((x + w * .5, y - h), (x + w * .5, y - h - 26)), col, 4)
            for a in range(int(w // 17)):
                for b in range(int(h // 22)):
                    if rng.random() < .75:
                        on = rng.random() < lit
                        rect(c, x + 7 + a * 17, y - h + 9 + b * 22, 8, 11, "ffd98a" if on else win, .95 if on else .35)
            x += w + rng.uniform(-6, 14)


def wave_flag(c, x, y, w, h, wt, col, star=None, seed=0., d=1, pole=None):
    """cloth on world time: hangs still when the world stops. (x, y) = upper corner at the pole"""
    if pole:
        line(c, ((x, y - .12 * h), (x, pole)), "e6e6ea", max(4, h * .06)); oval(c, x, y - .14 * h, h * .07, h * .07, GOLD, 1.5)
    n, up, lo = 14, [], []
    for i in range(n + 1):
        u = i / n
        dy = math.sin(wt * 5.2 - u * 5.5 + seed) * h * .13 * u ** .7 + u * h * .10
        q = x + d * w * u * (1 - .04 * math.cos(wt * 5.2 - u * 5.5 + seed))
        up.append((q, y + dy)); lo.append((q, y + dy + h * (1 - .06 * u)))
    poly(c, up + lo[::-1], col, max(1.5, h * .025))
    for i in (4, 9):
        poly(c, [up[i], up[i + 2], lo[i + 2], lo[i]], dk(col, .2), 0, .25, out=False)
    if star:
        q = up[7]; R.star(c, q[0], q[1] + h * .47, h * .26, star, max(1, h * .02))


def bird(c, x, y, s, wt, col="5a6478", seed=0.):
    f = math.sin(wt * 13 + seed)
    line(c, ((x - s, y - s * .55 * f), (x - s * .4, y - s * .25 * f - s * .1), (x, y), (x + s * .4, y - s * .25 * f - s * .1), (x + s, y - s * .55 * f)), col, max(2, s * .16))
    oval(c, x, y + s * .04, s * .26, s * .11, col, 1, out=False)


def pigeon(c, x, y, s, wt=0., d=1, step=0., fly=None, eye=False):
    """city pigeon, s = body length px, feet at (x, y). step = phase of his walk (one foot up at .5); fly = seconds since take-off"""
    c.save(); c.translate(x, y); c.scale(d * s, s)
    if fly:
        c.translate(1.9 * fly + .8 * fly * fly, -2.4 * fly - .6 * fly * fly); c.rotate(-.35)
    w = .035
    up = max(0., math.sin(step * math.tau)) if not fly else 0
    for sx, l in ((.03, 0), (-.08, up)):
        kx, ky = sx + .05 * l, -.17 - .05 * l
        c.set_line_width(w * .9); c.set_source_rgb(*I.C("d8705a"))
        c.move_to(sx, -.32); c.line_to(kx - .02, ky); c.line_to(kx + .02 + .06 * l, -.015 - .11 * l); c.rel_line_to(.10, .012); c.stroke()
        c.move_to(kx + .02 + .06 * l, -.015 - .11 * l); c.rel_line_to(-.05, .012); c.stroke()

    def shape(pts, col):
        c.new_path(); c.move_to(*pts[0])
        for q in pts[1:]:
            c.curve_to(*q)
        c.close_path(); c.set_source_rgb(*I.C(col)); c.fill_preserve(); c.set_source_rgb(*I.C("3a3f52")); c.set_line_width(.028); c.stroke()
    shape([(-.30, -.42), (-.45, -.44, -.60, -.38, -.72, -.30), (-.62, -.27, -.42, -.26, -.26, -.30)], "6c7690")            # tail
    shape([(-.36, -.42), (-.22, -.64, .10, -.66, .22, -.62), (.38, -.52, .30, -.30, .12, -.24), (-.10, -.18, -.34, -.24, -.36, -.42)], "9aa4bc")
    shape([(.08, -.58), (.12, -.74, .18, -.84, .27, -.86), (.36, -.78, .38, -.60, .32, -.46), (.24, -.42, .14, -.46, .08, -.58)], "5f8f8a")
    oval(c, .30, -.86, .115, .105, "7f8aa6", .028)
    shape([(.40, -.885), (.46, -.88, .50, -.85, .52, -.825), (.46, -.82, .42, -.82, .395, -.835)], "f0b04a")
    if eye:                                                      # oval() has a smallest radius of .1: at this unit scale the old eye covers the head
        for r, col in ((.046, "20202c"), (.036, "ff9a4a"), (.017, "20202c")):
            c.new_path(); c.arc(.335, -.885, r, 0, math.tau); c.set_source_rgb(*I.C(col)); c.fill()
    else:
        oval(c, .335, -.885, .034, .036, "ff9a4a", .012); oval(c, .34, -.885, .016, .018, "20202c", 1, out=False)
    if fly:
        f = math.sin(fly * 38)
        shape([(-.18, -.50), (-.30, -.5 - .55 * f, -.12, -.5 - .75 * f, .06, -.5 - .85 * f), (.18, -.5 - .5 * f, .16, -.5, .10, -.46)], "b8c0d4")
    else:
        shape([(-.42, -.40), (-.20, -.58, .02, -.56, .12, -.48), (.04, -.32, -.18, -.30, -.42, -.40)], "b8c0d4")
        for k in (0, 1):
            c.new_path(); c.move_to(-.30 + k * .11, -.42); c.line_to(-.14 + k * .11, -.33); c.set_source_rgb(*I.C("4a5270")); c.set_line_width(.045); c.stroke()
    c.restore()


# ------------------------------------------------------------------ finish of a set
def day_shade(L, y0, y1, a=.10, col="2a3a6a"):
    """soft contact shade band at the foot of a wall"""
    c = L.ctx["mid"]; g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *I.C(col), a); g.add_color_stop_rgba(1, *I.C(col), 0); c.rectangle(0, y0, W, y1 - y0); c.set_source(g); c.fill()


# Chapter API. Keep K above as the perspective camera used by lp_sets_*.
import sys
if str(LP.HERE.parent / "pipeline") not in sys.path:
    sys.path.append(str(LP.HERE.parent / "pipeline"))
from filmkit.lib import K as Cast, FX as Effects, OB as Objects, A as Acting
import la_moves_extra as Moves
import la_fx_extra
import cast as wardrobe


def medal(c, x, y, size=100):
    c.save()
    c.translate(x,y)
    c.scale(size/100,size/100)
    oval(c,0,0,49,49,"b37741",3)
    oval(c,0,-2,46,45,"f5cf89",1)
    for i in range(22):
        a = i*math.tau/22
        line(c,[(r*math.cos(a),r*math.sin(a)-2) for r in (39,44)],"c99154",2)
    oval(c,0,-36,3,3,INK,1)
    for text,y,size,col in (("FOR MY",-18,15,INK),("SLOW",0,21,"b33443"),("BROTHER",18,14,INK)):
        label(c,text,0,y,size,col)
    c.restore()


def actor(c, name, move, x, floor, t=0., d=1, scale=1., lid="c02", state=None,
          wear=None, over=None, upper=None, heat=False, **kw):
    """M.draw with continuity and attachments. All coordinates in plate pixels."""
    who, clothes, st = wardrobe.wardrobe(name,lid,**(state or {}))
    clothes.update(wear or {})
    sling = name=="DAD" and st["sling"]
    def change(p):
        q = dict(over(p) if callable(over) else over or {})
        if sling:
            dy = p.get("root_y",0.) + (.127 if p.get("sit") else 0.)
            q["reach"] = {**p.get("reach",{}),**q.get("reach",{}),"l":(.027,-.492+dy)}
            q["elbows"] = {"l":(-.117,-.51+dy)}
            q.update(motion_yaw=.09, arms_front=True)
        return q
    if upper:
        kw["p"] = Moves.jog_with(upper,t,d,who)
        move = "jog"
    r = M.draw(c,move,who,x,floor,t,d,scale,wear=clothes,outfit=clothes.pop("outfit",None),
               over=change,travel=False,**kw)
    h = r["h"]
    a,b = r["collar"]
    if sling:
        _,el,hand,_ = next(arm for arm in r["arms"] if arm[2]==r["hands"]["l"])
        line(c,[el,(a+.065*h,b),hand],INK,.026*h)
        line(c,[el,(a+.065*h,b),hand],"f4efe5",.016*h)
        line(c,[el,hand],INK,.086*h)
        line(c,[el,hand],"fff8ec",.074*h)
        line(c,[el,hand],"dccfbd",.009*h)
    if name=="OMAR" and st["relay"]:
        u,v,z = r["head"]
        band = [(u+z*i/10,v-z*(.53-.10*(i/10)**2)) for i in range(-10,11)]
        line(c,band,INK,z*.23)
        line(c,band,"f7dc92",z*.18)
        line(c,band,CRIM,z*.055)
    if name.startswith("ROBBER"):
        u,v,z = r["head"]
        z *= 1.28
        poly(c,[(u-z*1.1,v-1.24*z),(u+1.1*z,v-1.24*z),(u+1.16*z,v+z),(u-1.16*z,v+z)],"c99558")
        rect(c,u-z,v-z,2*z,1.94*z,"edbf80")
        for side in (-1,1):
            oval(c,u+z*(.2*d+.41*side),v,.25*z,.21*z,INK)
            oval(c,u+z*(.28*d+.41*side),v,.09*z,.13*z,WHITE,1)
        label(c,name[-1],u,v+.58*z,z*.46,"945735")
    if name in ("BEN","LBEN"):
        if st["medal"]=="over" and (wear or {}).get("view")!="back":
            u,v = r["hip"]
            centre = (.57*a+.43*u,.57*b+.43*v)
            line(c,[(a-h*.065,b),centre,(a+h*.065,b)],"91432b",.011*h)
            medal(c,*centre,h*.126)
        shoe = st["shoes"]
        for j,(u,v) in enumerate(r["ankles"].values()):
            if shoe=="melted":
                for i in (-1,0,1):
                    oval(c,u+i*h*.025,v+.025*h,h*.017,h*(.012+.007*(i==0)),"704433",1)
            if heat or shoe in ("smoking","burning","melted"):
                Effects.hot_soles(c,u,v,t,.112*h,d=d,fire=float(shoe=="burning"),seed=j)
    return r


# Props in centimetres. Hand props pivot at grip, vehicles at ground centre.
def _bar(c, pts, width, colour):
    line(c,pts,INK,width+1.4)
    line(c,pts,colour,width)


def _box(c,x,y,w,h,col):
    rect(c,x-.7,y-.7,w+1.4,h+1.4,INK)
    rect(c,x,y,w,h,col)


def _wheel(c,x,r):
    oval(c,x,-r,r,r,"42424b",1)
    oval(c,x,-r,.63*r,.63*r,"d6ded9",.8)
    oval(c,x,-r,.25*r,.25*r,TEAL,.6)


def _bow(c,x,y):
    for d in (-1,1):
        pts=[(x,y),(x+9*d,y-3),(x+10*d,y-6),(x+7*d,y-7),(x,y),(x+5*d,y+4)]
        _bar(c,pts,1.1,"ec4644")
    oval(c,x,y,1.5,1.5,"ff7562",.6)


def prop(c,kind,x,y,m=Cast.PPM,state="",t=0.,d=1,angle=0.):
    """m = pixels/metre. Returns grips for trolley, pram and bike."""
    c.save()
    try:
        c.translate(x,y)
        c.rotate(angle)
        c.scale(m/100,m/100)
        if kind not in ("pack","board","sign","medal","photo","ribbons"):
            c.scale(d,1)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        grips = _prop(c,kind,state,t) or {}
        return {k:(x+m*d*u/100*math.cos(angle)-m*v/100*math.sin(angle),
                   y+m*d*u/100*math.sin(angle)+m*v/100*math.cos(angle)) for k,(u,v) in grips.items()}
    finally:
        c.restore()


def _prop(c,k,state,t):
    if k=="banana":
        pts=[(0,3),(3,0),(5,-4),(6,-9),(5,-15),(3,-19)]
        _bar(c,pts,4.8,"ffce39")
        line(c,[(0,3),(4,-4),(5,-10),(3,-17)],"fff4a3",1.4)
        line(c,[(0,4),(-2,6)],"674636",2)
        line(c,[(3,-19),(2,-20)],"694729",2)
    elif k=="radio":
        _bar(c,[(2,-6),(2,-17)],1,"454552")
        _box(c,-4,-9,8,15,"424352")
        _box(c,-3,-7,6,3,"ffbd42" if state=="on" else "88b5a2")
        for i in range(5):
            line(c,[(-2,i-2),(2,i-2)],INK,.65)
        oval(c,2,4,.7,.7,"ff4337" if state=="on" else "858182",.25)
    elif k=="pack":
        Objects.backpack(c,0,0,100,at="base",col="b24a39")
        if state=="open":
            oval(c,0,-36,13,5,"552e31",1)
            prop(c,"banana",-9,-36,100,angle=.06)
            prop(c,"banana",-4,-35,100,angle=.22)
            prop(c,"radio",7,-40,105,"on")
        _box(c,-13,-20,26,14,CREAM)
        label(c,"EMERGENCY",0,-15,3.8)
        label(c,"KIT",0,-10,5,CRIM)
    elif k=="trolley" and state=="passenger_front":
        # Draw the mesh above passengers using the same coordinates as a loaded cart.
        _basket_front(c)
        return {"handle":(-52,-93)}
    elif k=="trolley":
        for a in (-28,32):
            _wheel(c,a,7)
        _bar(c,[(36,-15),(-31,-15),(-46,-93),(-57,-93)],4,"a3babe")
        _bar(c,[(-58,-93),(-45,-93)],5,CRIM)
        _box(c,-39,-80,80,41,"87a2a7")
        if state=="passenger_back":
            return {"handle":(-52,-93)}
        if state!="empty":
            _box(c,-31,-87,40,32,"f5eee0")
            rect(c,-17,-82,12,23,CRIM)
            rect(c,-23,-76,24,11,CRIM)
            for i in range(0 if state=="single" else 3):
                prop(c,"banana",10+7*i,-74,120,angle=.3*i)
            prop(c,"radio",32,-78,154,"on")
            prop(c,"banana",-6,-90,138,angle=1.7)
        _basket_front(c)
        return {"handle":(-52,-93)}
    elif k=="medal":
        medal(c,0,0,19)
    elif k=="baton":
        _bar(c,[(0,5),(0,-23)],3,"faba33")
        line(c,[(-.6,4),(-.6,-22)],"fff2b4",.6)
        for v in (-20,2):
            line(c,[(-1.5,v),(1.5,v)],CRIM,1.6)
    elif k=="sandwich":
        if state in ("bitten","bite"):
            c.rectangle(-12,-14,24,26)
            for u,v,r in ((1,-6,2.12),(4,-3,2.12),(7,0,2.12)) if state=="bitten" else ((8.6,2.6,3.2),(6.2,-.6,2.3),(5.2,4.4,2.2),(8.8,6.4,3.4)):
                c.new_sub_path()
                c.arc(u,v,r,0,math.tau)
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.clip()
        for v,col in ((2,"bc7638"),(1,"d44b42"),(0,"86b649"),(-1,"ffe192")):
            poly(c,[(-8,v+2),(0,v-7),(8,v+2),(0,v+5)],col,.52)
        line(c,[(-5,0),(0,-6),(5,0)],"fff4cf",1)
    elif k=="shoes":
        for a in (-14,14):
            poly(c,[(a-12,-14),(a-4,-14),(a+4,-8),(a+12,-6),(a+13,-1),(a-12,-1)],"fff7df",1)
            _bar(c,[(a-11,-2),(a+12,-2)],2,"e7b798")
            for i in range(3):
                line(c,[(a-4+i*3,-10+i),(a-1+i*3,-12+i)],CRIM,1.3)
            _bar(c,[(a,-10),(0,-14) if state=="bow" else (a+8,-3)],.8,CRIM)
        if state=="bow":
            _bow(c,0,-14)
    elif k=="bow":
        _bow(c,0,0)
    elif k=="sign":
        if state!="loose":
            _bar(c,[(0,-4),(0,-100)],6,"b0b5b3")
            _box(c,-23,-7,46,7,"575464")
        if state!="stand":
            c.translate(0,0 if state=="loose" else -99)
            _box(c,-39,-29,78,58,"ffcb2f")
            poly(c,[(0,-26),(-13,-5),(13,-5)],INK,1)
            label(c,"!",0,-13,13,"ffcf30")
            label(c,"CAREFUL!",0,5,11)
            label(c,"BIG HOLE",0,18,14)
    elif k=="pram":
        for a in (-29,25):
            _bar(c,[(a,-12),(-a,-53)],3,"d2d6cf")
            _wheel(c,a,12)
        _bar(c,[(-30,-50),(-53,-94),(-64,-94)],4,TEAL)
        oval(c,-14,-74,28,30,"e47766",1.6)
        oval(c,-7,-74,19,24,"813f4e",1)
        if state=="laugh":                               # a real baby: curl, cheeks, laughing eyes, a waving hand, blanket
            b=.8*math.sin(9*t)
            oval(c,0,-80+b,11.5,11,"f8cba2",1)
            oval(c,-10,-79+b,2.2,2.8,"f8cba2",.9)
            c.new_path(); c.arc(-1,-81+b,11,math.pi*1.02,math.pi*1.75); c.curve_to(3,-87+b,-3,-85+b,-6,-81+b); c.close_path()
            c.set_source_rgb(*I.C("9a5a34")); c.fill()
            c.new_path(); c.arc(1,-93+b,2.4,math.pi*.6,math.pi*2.2); c.set_source_rgb(*I.C("9a5a34")); c.set_line_width(1.3); c.stroke()
            for a in (-3.2,6):
                c.new_path(); c.arc(a,-80.2+b,2.1,math.pi*1.08,math.pi*1.92); c.set_source_rgb(*I.C(INK)); c.set_line_width(1.); c.stroke()
                oval(c,a-.6+(1.6 if a>0 else -1.2),-76.6+b,2,1.2,"f29a8c",0,.8)
            c.new_path(); c.arc(1.5,-77+b,3.6,0,math.pi); c.close_path(); c.set_source_rgb(*I.C("8a2f45")); c.fill()
            rect(c,.6,-77+b,1.8,1.2,WHITE)
            a=.35*math.sin(9*t)
            line(c,[(13,-68),(19+3*a,-79-2*a)],INK,5.6); line(c,[(13,-68),(19+3*a,-79-2*a)],"fff1c9",4.4)
            oval(c,19.5+3*a,-81-2*a,2.7,2.7,"f8cba2",.8)
            poly(c,[(-26,-72),(-14,-75),(0,-71.5),(12,-74),(25,-71),(25,-64),(-26,-64)],"fff1c9",1)
        elif state!="empty":
            oval(c,1,-82,12,12,"f8cba2",1)
            for a in (-3,6):
                oval(c,a,-82,1.35,2,INK,.4)
            oval(c,2,-76,3,1.6,"a24d54",.5)
        poly(c,[(-43,-70),(43,-70),(32,-43),(-32,-43)],"f08e76",2)
        _bar(c,[(-43,-70),(43,-70)],4,CREAM)
        return {"handle":(-59,-94)}
    elif k=="bike":
        grips=Objects.bike(c,0,0,100,wheel_angle=t)
        if state!="empty":
            for i in range(4):
                Objects.letter(c,51+i*4,-92,100,rot=(i-1)*.22)
        _box(c,37,-90,34,22,TEAL)
        Objects.letter(c,64,-77,95)
        return grips
    elif k=="letter":
        Objects.letter(c,0,0,100)
    elif k=="ribbons":
        _box(c,-93,-58,186,116,"a06348")
        rect(c,-90,-55,180,110,"ebc198")
        for i in range(41):
            a,b=i%9*20-80,i//9*22-48
            poly(c,[(a-5,b),(a+5,b),(a+5,b+14),(a,b+10),(a-5,b+14)],CRIM,.7)
            oval(c,a,b,8,8,"ffd176",.8)
            label(c,"LAST",a,b,4.6)
    elif k=="board":
        from lp_sets_arena import lane_board
        lane_board(c,-120,-75,240,150,marks_=["100 m"]*8 if state=="finish" else None)
    elif k=="photo":
        _box(c,-23,-15,46,33,CREAM)
        grad(c,-21,-13,42,26,"84c5da","fbebbd")
        rect(c,-21,4,42,9,BRICK)
        for b in (6,10):
            line(c,[(-21,b),(21,b)],WHITE,.45)
        if state=="omar":
            actor(c,"OMAR","run",0,11,.24,1,.059,"c05_n4",over=dict(emo="happy",blink=1))
            label(c,"9 SECONDS",0,15.5,3)
        else:
            for name,a,col in (("ROSIE",11,"f286ad"),("BEN",-3,"3985ea")):
                for i in range(7):
                    line(c,[(-20,-4+i),(a,-4+i)],col,.82,.7)
                actor(c,name,"run",a,11,.16,1,.061,"c08")
    else:
        raise KeyError(k)


from functools import lru_cache

SAVED = {0:(0,0), 40:(30,10), 70:(50,20), 130:(80,50),
         150:(90,60), 180:(100,80), 200:(100,100)}
STOP = LP.Clock([(0,None)])


@lru_cache(1)
def _arena(key):
    import lp_crowd as crowd
    import lp_sets_arena as arena
    if "+high" not in key:
        raise ValueError("Use arena:stop+high or arena:night+high for the full grass")
    seats = crowd.Seated(key,arena.block_spots("high"),"gasp",904,1.,people=wardrobe.ARENA)
    grass_row = crowd.Grass(key,100,100,(-13,-.6),(.6,13),(11.4,15.4),904)
    if len(seats.people)!=200 or len(grass_row.people)!=200:
        raise ValueError("Check the arena seat plan")
    for seat,q in zip(seats.people,grass_row.people):
        q["who"] = seat["who"]
        q["H"] = Cast.height(q["who"],q["scale"])
    return seats,grass_row


def rescue(key,count,elapsed=0.,mood=None):
    """Return still items. Hide layer block. elapsed starts at the GO snap."""
    seats,row = _arena(key)
    b,r = SAVED[count]
    gone = [*range(b),*range(100,100+r)]
    return seats.items(elapsed,elapsed<=0,gone,state=mood) + [
        (q["y"],lambda c,q=q: row._one(c,q,elapsed))
        for q in (row.people[i] for i in gone)]


@lru_cache(1)
def _scene(key):
    return LP.Scene(key)


def mark(key,at):
    if isinstance(at,str):
        return LP.at(key,at)
    if isinstance(at,dict):
        return at
    return LP.on_floor(key,*at)


class Frame:
    """One live shot, on a filmkit Scene. Use as a context manager."""
    def __init__(self,s,clock=None,**options):
        self.s,self.key,self.t = s,s.stage.replace("+withstop","+stop"),s.u
        self.lid = s.shot.id.rsplit("_",1)[0]
        self.clock = clock or (STOP if LP.resolve(self.key)[1] else LP.NEVER)
        self.stop = self.clock.stopped(self.t)
        self.wt = round(self.clock.wt(self.t),8)
        self.options = options
        self.still,self.movers = [],[]
        if self.stop and LP.resolve(self.key)[0].startswith("lp_arena:"):
            options.setdefault("extra",{})["clock"]="9:00:04"

    def __enter__(self):
        return self

    def __exit__(self,exc,*args):
        if exc is None:
            # LP dust drifts in personal time by default. Freeze even the motes here.
            dust = self.options.pop("dust",1.)
            c = self.s.c
            _scene(self.key).draw(c,self.t,self.clock,self.still,self.movers,dust=0,**self.options)
            now,u = self.clock.snap(self.t)
            amount = dust*(u if now else 1-u)
            if amount:
                c.save()
                la_fx_extra.hang_dust(c,0,0,self.wt,H,W,60,amount)
                c.restore()
            if not self.s.q.items:            # nothing waits in the outer queue: do not load every layer of the set again
                self.s.flush = lambda: None

    def saved(self,count,elapsed=None,mood=None):
        self.options["hide"] = (*self.options.get("hide",()),"block")
        self.still.extend(rescue(self.key,count,0 if self.stop else
                                 self.wt if elapsed is None else elapsed,mood))

    def crowd(self,group,**kw):
        self.still.extend(group.items(self.wt,self.stop,**kw))

    def on(self,name,move,at,d=1,*,active=None,path=False,phase=0.,hold=None,
           upper=None,trail=False,over=None,bubble=None,rest=False,**kw):
        """path=True follows authored stride. hold=(kind, hand, state, angle)."""
        if active is None:
            active = name=="BEN" or (name=="ROSIE" and self.lid.startswith(("c07","c08"))
                and self.lid not in ("c07_n1","c07_n2","c07_n3","c07_n4","c07_n5"))
        if active and name not in ("BEN","ROSIE"):
            raise ValueError("Only Ben and Rosie have personal time")
        if rest and self.lid not in ("c07_n5","c07_n6","c07_n9","c07_n10","c08_n5","c08_n7"):
            raise ValueError("Rest requires the sibling running in a relay beat")
        if move=="sack_hop":
            kw.setdefault("props",True)
        if self.stop and active and not path and not rest and move!="sack_hop" and not move.startswith("jog"):
            upper = upper or move
        if self.stop and active and path and move not in ("sprint","run","sack_hop"):
            raise ValueError("Run or jog while stopped")
        p = mark(self.key,at)
        x,y,z = p["x"],p["floor"],p["scale"]
        who = wardrobe.IDS.get(name,name)
        t = (self.t if active else self.wt)+phase
        def draw(c,u):
            dx = 0.
            if path:
                dx = Cast.height(who,z)*(M.pose(move,u,d,who)["travel"]-M.pose(move,phase,d,who)["travel"])
            r = actor(c,name,move,x+dx,y,u,d,z,self.lid,over=self.s._face(name,over),
                      upper=upper,heat=path and name=="BEN" and move in ("run","sprint"),**kw)
            if hold:
                kind,hand,*args = hold
                state = args[0] if args else ""
                angle = args[1] if len(args)>1 else 0.
                prop(c,kind,*r["hands"][hand],Cast.PPM*z,state,u,d,angle)
            return r
        def paint(c):
            if trail and path and active:
                Moves.after_images(c,draw,t,n=min(3,int(self.t/.07)))
            self.s.rigs[name] = draw(c,t)
            if bubble is not None:
                self.s.rigs[name]["d"] = bubble
        (self.movers if active else self.still).append((y,paint))

    def seat(self,name,move,seat,d=1,**kw):
        spot = LP.seat(self.key,seat)
        self.on(name,move,dict(x=spot["x"],floor=spot["floor"],scale=spot["ppm"]/Cast.PPM),
                d,seat=(spot["x"],spot["y"]),**kw)

    def thing(self,kind,at,state="",d=1,angle=0.):
        """Grounded prop, or a centre anchor with explicit scale from mark()."""
        p = mark(self.key,at)
        self.still.append((p["floor"],lambda c:prop(c,kind,p["x"],p["floor"],
                           p["scale"]*Cast.PPM,state,self.wt,d,angle)))

    def dialogue(self,left,right,side=None):
        """Pairs are (cast, mark). Stage the reverse line with the same pair."""
        for (name,at),d in ((left,1),(right,-1)):
            speaking = self.s.shot.line["who"]==name
            self.on(name,"talk" if speaking else "idle",at,d,bubble=side if speaking else None)


def frame(key,*people,size="medium",face=0):
    """Filmkit camera tuple from one or two (name, mark) pairs."""
    import camera
    import sets
    def point(info):
        who,at = info
        p = mark(key,at)
        return p["x"],p["floor"],wardrobe.HEIGHT[who]*p["scale"]
    a,y,h = point(people[0])
    if len(people)==1:
        cam = camera.frame(a,y,h,size,face)
    else:
        b,v,j = point(people[1])
        top = min(y-h,v-j)
        bottom = max(y,v)
        cam = camera.two_shot(a,b,bottom,bottom-top,size)
        cam["z"] *= .76
    cam = camera.clamp_cam(cam)
    return cam["cx"],cam["cy"],cam["z"]


def cut(key,action,view="medium",size="medium",dlg=False):
    """Drop-in beat with storyboard keys and live layers."""
    import sets
    from filmkit.chapters import beat
    return beat(sets.stage(key),view,action,size,dlg)


def _basket_front(c):
    for i in range(-36,41,9):
        line(c,[(i,-80),(i,-38)],"e3e8db",1.5)
    for i in range(-80,-37,10):
        line(c,[(-40,i),(41,i)],"f6f4dc",1.4)
    _bar(c,[(-40,-81),(43,-81)],3,TEAL)

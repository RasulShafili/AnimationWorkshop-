"""shift: every shape Finn (and Crane) can become, drawn sharp in world coordinates, plus the MORPH effect.
Scale: s=1 is real size next to the 360 px teen (≈240 px per metre). Feet/belly at y, facing f=±1.
eye="finn" → lime eyes (every Finn-shape has them, so viewers always know which animal is Finn); eye="crane" → red eyes; None → normal."""
from rlib import *

LIME = C("c6ff4a"); RED_EYE = C("ff4a3a")


def _eye(c, x, y, r, eye=None, look=(0, 0), shut=0.):
    if eye == "shut": line(c, [(x - r, y + r * .2), (x, y + r * .5), (x + r, y + r * .2)], INK, r * .4); return
    col = LIME if eye == "finn" else RED_EYE if eye == "crane" else (1, 1, 1)
    if eye: glow(c, x, y, r * 3.2, "c6ff4a" if eye == "finn" else "ff4a3a", .35)
    if shut > .5: line(c, [(x - r, y), (x + r, y)], INK, r * .45); return
    c.new_path(); c.arc(x, y, r, 0, 7); fill(c, col)
    c.new_path(); c.arc(x + look[0] * r * .35, y + look[1] * r * .3, r * .55, 0, 7); fill(c, INK)
    c.new_path(); c.arc(x + look[0] * r * .35 + r * .22, y - r * .22, r * .18, 0, 7); fill(c, (1, 1, 1))


def _shade(c, path_fn, x0, x1, light=1, a=.22):
    """side shading inside a path (rim light on the lit side)"""
    c.save(); path_fn(); c.clip(); g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, a if light > 0 else 0); g.add_color_stop_rgba(.55, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a if light < 0 else 0)
    c.set_source(g); c.paint(); c.restore()


def _leg2(c, hip, ln, a, knee, w, col, back=False, hoof=None, paw=None):
    """tapered two-segment leg from hip (thick thigh → thin shin); a = swing (rad, + forward), knee = bend. Returns foot point."""
    l1, l2 = ln * .5, ln * .52
    kx = hip[0] + math.sin(a) * l1; ky = hip[1] + math.cos(a) * l1
    b = a + (-knee if not back else knee)
    fx = kx + math.sin(b) * l2; fy = ky + math.cos(b) * l2
    def seg(p0, p1, w0, w1):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n
        c.new_path(); c.move_to(p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2); c.line_to(p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2)
        c.line_to(p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2); c.line_to(p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2); c.close_path(); fill(c, col)
        c.new_path(); c.arc(p1[0], p1[1], w1 / 2, 0, 7); fill(c, col)
    c.new_path(); ell(c, hip[0], hip[1] + w * .2, w * .85, w * 1.1); fill(c, col)          # thigh / shoulder muscle
    seg(hip, (kx, ky), w * 1.5, w * .8); seg((kx, ky), (fx, fy), w * .8, w * .62)
    if hoof: c.new_path(); rrect(c, fx - w * .42, fy - w * .4, w * .84, w * .45, w * .12); fill(c, C(hoof))
    if paw: c.new_path(); ell(c, fx + w * .2, fy - w * .18, w * .55, w * .26); fill(c, col)
    return fx, fy


# ---------------------------------------------------------------- generic four-legged animal
def quad(c, x, y, s=1., f=1, t=0., run=0., dist=None, sp=None, eye="finn", look=(0, 0), light=1, pose=None):
    """sp: dict(L, H, bh, lw, col, belly, far, hoof, paw, head=fn(c,hx,hy,k), tail=fn(c,tx,ty,k,ph), extra=fn(c,k), neck=(dx,dy), stride)
    run 0..1 = gallop amount; dist = distance travelled (feet don't slide) — default t*600*run."""
    L, H, bh, lw = sp["L"], sp["H"], sp["bh"], sp["lw"]; col = C(sp["col"]); far = mix(col, (0, 0, 0), .3)
    st = sp.get("stride", L * 1.6); d = dist if dist is not None else t * 600 * run
    ph = d / st * 2 * math.pi
    bob = -abs(math.sin(ph)) * .07 * H * run + (0 if run else math.sin(t * 2.2) * 1.5)
    pitch = .07 * math.sin(ph) * run
    pose = pose or {}
    c.save(); c.translate(x, y); c.scale(f * s, s)
    if not sp.get("noshadow"):
        g = cairo.RadialGradient(0, 2, 0, 0, 2, L * .7); g.add_color_stop_rgba(0, 0, 0, 0, .35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.save(); c.scale(1, .16); c.set_source(g); c.arc(0, 12, L * .7, 0, 7); c.fill(); c.restore()
    c.translate(0, bob + pose.get("dy", 0)); c.rotate(pitch + pose.get("rot", 0))
    hipy = -H + bh * .62; fx_, hx_ = L * .3, -L * .3; ln = H - bh * .62
    amp = .75 * run
    def legs(far_side):
        res = []
        for k, (lx, off, back) in enumerate(((fx_, 0., False), (hx_, math.pi, True))):
            o = off + (.55 if far_side else 0)
            a = amp * math.sin(ph + o) + pose.get("front_a" if not back else "back_a", 0)
            kn = (.15 + 1.1 * max(0, math.sin(ph + o + 1.7))) * run + pose.get("front_k" if not back else "back_k", 0)
            res.append(_leg2(c, (lx + (6 if far_side else -6), hipy), ln, a, kn, lw * (.95 if far_side else 1), far if far_side else col, back,
                             hoof=sp.get("hoof"), paw=sp.get("paw") and (far if far_side else col)))
        return res
    legs(True)
    if sp.get("tail"): sp["tail"](c, -L * .5, -H + bh * .15, 1, ph)
    def body():
        c.new_path(); c.move_to(-L * .5, -H + bh * .25)
        c.curve_to(-L * .45, -H - bh * .08, L * .1, -H - bh * .06, L * .36, -H - bh * .02)        # back line, withers
        c.curve_to(L * .55, -H + bh * .02, L * .58, -H + bh * .75, L * .4, -H + bh * .98)        # chest
        c.curve_to(L * .1, -H + bh * 1.02, -L * .25, -H + bh * .9, -L * .42, -H + bh * .8)       # belly line (tucks up at the hips)
        c.curve_to(-L * .56, -H + bh * .72, -L * .56, -H + bh * .4, -L * .5, -H + bh * .25); c.close_path()
    body(); fill(c, col)
    if sp.get("belly"):
        c.save(); body(); c.clip(); c.new_path(); ell(c, L * .05, -H + bh * .98, L * .48, bh * .3); fill(c, C(sp["belly"])); c.restore()
    _shade(c, body, -L * .6, L * .6, light)
    if sp.get("extra"): sp["extra"](c, 1)
    nx, ny = sp.get("neck", (L * .52, -H - bh * .15))
    hx, hy = nx + pose.get("head_dx", 0), ny + pose.get("head_dy", 0)
    if sp.get("neckw"): line(c, [(L * .32, -H + bh * .35), (hx, hy)], col, sp["neckw"])
    sp["head"](c, hx, hy, eye, look, t, **pose.get("head_kw", {}))
    legs(False)
    c.restore()


def _ear(c, x, y, w, h, col, ang=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.new_path(); c.move_to(-w / 2, 0); c.line_to(0, -h); c.line_to(w / 2, 0); c.close_path(); fill(c, col); c.restore()


# ---- heads
def _cheetah_head(c, hx, hy, eye, look, t):
    col = C("e0b25a")
    _ear(c, hx - 14, hy - 26, 18, 18, col, -.3); c.new_path(); c.arc(hx, hy, 34, 0, 7); fill(c, col)
    ell(c, hx + 30, hy + 8, 22, 15); fill(c, C("f4e2b8")); c.new_path(); c.arc(hx + 48, hy + 2, 6, 0, 7); fill(c, INK)
    line(c, [(hx + 16, hy - 4), (hx + 22, hy + 22)], INK, 4)                       # black tear line
    _eye(c, hx + 14, hy - 8, 8, eye, look)


def _cheetah_extra(c, k):
    r = random.Random(3)
    for _ in range(46):
        sx, sy = r.uniform(-160, 160), r.uniform(-200, -110)
        if (sx / 165) ** 2 + ((sy + 155) / 45) ** 2 < 1: c.new_path(); c.arc(sx, sy, r.uniform(4, 7), 0, 7); fill(c, INK, .8)


def _cheetah_tail(c, tx, ty, k, ph):
    line(c, [(tx, ty), (tx - 70, ty + 30 + 12 * math.sin(ph)), (tx - 130, ty + 10 + 20 * math.sin(ph + 1)), (tx - 160, ty - 30)], C("e0b25a"), 12)
    for q in range(3): c.new_path(); c.arc(tx - 125 - q * 12, ty + 6 - q * 12, 7, 0, 7); fill(c, INK)


CHEETAH = dict(L=330, H=200, bh=95, lw=17, col="e0b25a", belly="f4e2b8", paw=1, head=_cheetah_head, extra=_cheetah_extra, tail=_cheetah_tail,
               neck=(190, -225), neckw=40, stride=520)


def _ele_head(c, hx, hy, eye, look, t, col="8c8e98", tusk=True, trunk_up=0.):
    col = C(col); dk = mix(col, (0, 0, 0), .2)
    c.new_path(); ell(c, hx - 60, hy + 40, 120, 170, -.15); fill(c, dk)               # big ear
    c.new_path(); ell(c, hx - 60, hy + 40, 90, 135, -.15); fill(c, mix(dk, C("c88a8a"), .25))
    c.new_path(); c.arc(hx + 30, hy, 140, 0, 7); fill(c, col)
    sw = math.sin(t * 2.4) * 18 * (1 - trunk_up)
    down = [(hx + 140, hy + 20), (hx + 190, hy + 120), (hx + 200 + sw, hy + 250), (hx + 170 + sw * 1.5, hy + 360)]
    raised = [(hx + 140, hy + 20), (hx + 250, hy + 10), (hx + 250, hy - 130), (hx + 160, hy - 170)]   # curled up in front of the forehead
    pts = [(lerp(down[i][0], raised[i][0], trunk_up), lerp(down[i][1], raised[i][1], trunk_up)) for i in range(4)]
    c.new_path(); c.move_to(*pts[0]); c.curve_to(*pts[1], *pts[2], *pts[3]); c.set_source_rgb(*col); c.set_line_width(60); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    for k in range(6):
        q = .25 + k * .12; px = (1 - q) ** 3 * pts[0][0] + 3 * (1 - q) ** 2 * q * pts[1][0] + 3 * (1 - q) * q * q * pts[2][0] + q ** 3 * pts[3][0]
        py = (1 - q) ** 3 * pts[0][1] + 3 * (1 - q) ** 2 * q * pts[1][1] + 3 * (1 - q) * q * q * pts[2][1] + q ** 3 * pts[3][1]
        line(c, [(px - 22, py), (px + 22, py - 6)], dk, 4)
    if tusk:
        c.new_path(); c.move_to(hx + 120, hy + 80); c.curve_to(hx + 170, hy + 170, hx + 230, hy + 170, hx + 260, hy + 130); c.line_to(hx + 250, hy + 120)
        c.curve_to(hx + 220, hy + 150, hx + 175, hy + 140, hx + 140, hy + 70); c.close_path(); fill(c, C("f4ecd8"))
    _eye(c, hx + 80, hy - 30, 15, eye, look)


def _ele_tail(c, tx, ty, k, ph):
    line(c, [(tx + 10, ty), (tx - 30, ty + 120 + 10 * math.sin(ph)), (tx - 36, ty + 220)], C("7c7e88"), 14)
    c.new_path(); ell(c, tx - 36, ty + 232, 12, 22); fill(c, INK)


def _ele_extra(c, k):
    for q in range(5): line(c, [(-200 + q * 90, -600), (-190 + q * 90, -550)], (0, 0, 0, .1), 6)


ELEPHANT = dict(L=660, H=700, bh=440, lw=120, col="8c8e98", belly="9c9ea8", hoof="dcd6c8", head=_ele_head, tail=_ele_tail, extra=_ele_extra,
                neck=(330, -640), stride=900)


def _horse_head(c, hx, hy, eye, look, t, col="8a5a3a", mane="3a2416"):
    col = C(col)
    c.save(); c.translate(hx, hy); c.rotate(.55)
    c.new_path(); rrect(c, -30, -36, 150, 64, 30); fill(c, col)
    c.new_path(); ell(c, 112, 2, 30, 28); fill(c, mix(col, (0, 0, 0), .1)); c.new_path(); c.arc(124, -4, 5, 0, 7); fill(c, INK)
    c.restore()
    _ear(c, hx - 10, hy - 30, 16, 30, col, -.2)
    _eye(c, hx + 22, hy - 4, 9, eye, look)


def _horse_tail(c, tx, ty, k, ph, mane="3a2416"):
    c.new_path(); c.move_to(tx, ty); c.curve_to(tx - 60, ty + 10 + 10 * math.sin(ph), tx - 90, ty + 120, tx - 70 + 15 * math.sin(ph), ty + 220)
    c.curve_to(tx - 40, ty + 150, tx - 30, ty + 60, tx + 10, ty + 20); c.close_path(); fill(c, C(mane))


def _horse_extra(c, k, mane="3a2416"):
    c.new_path(); c.move_to(150, -400); c.curve_to(190, -460, 230, -510, 255, -560); c.line_to(275, -530); c.curve_to(250, -490, 215, -440, 185, -385); c.close_path(); fill(c, C(mane))


HORSE = dict(L=440, H=385, bh=185, lw=30, col="8a5a3a", belly="9a6a48", hoof="2a2420", head=_horse_head, tail=_horse_tail, extra=_horse_extra,
             neck=(270, -530), neckw=90, stride=720)


def _wolf_head(c, hx, hy, eye, look, t, col="7a8090", snarl=0.):
    col = C(col)
    _ear(c, hx - 12, hy - 22, 22, 34, col, -.15)
    c.new_path(); c.move_to(hx - 34, hy - 16); c.curve_to(hx - 20, hy - 40, hx + 20, hy - 34, hx + 30, hy - 14); c.line_to(hx + 80, hy + 2)
    c.curve_to(hx + 84, hy + 16, hx + 60, hy + 26, hx + 30, hy + 26); c.curve_to(hx, hy + 40, hx - 34, hy + 26, hx - 34, hy - 16); fill(c, col)
    ell(c, hx + 40, hy + 16, 30, 10); fill(c, mix(col, (1, 1, 1), .4)); c.new_path(); c.arc(hx + 80, hy + 2, 7, 0, 7); fill(c, INK)
    if snarl:
        for q in range(4): c.new_path(); c.move_to(hx + 36 + q * 11, hy + 22); c.line_to(hx + 41 + q * 11, hy + 33); c.line_to(hx + 46 + q * 11, hy + 22); fill(c, (1, 1, 1))
    _eye(c, hx + 16, hy - 10, 8, eye, look)


def _wolf_tail(c, tx, ty, k, ph):
    c.new_path(); c.move_to(tx + 6, ty); c.curve_to(tx - 60, ty + 4 + 8 * math.sin(ph), tx - 110, ty + 40, tx - 130, ty + 60)
    c.curve_to(tx - 90, ty + 70, tx - 40, ty + 50, tx + 6, ty + 26); c.close_path(); fill(c, C("6a7080"))


WOLF = dict(L=300, H=190, bh=100, lw=16, col="7a8090", belly="b8bcc8", paw=1, head=_wolf_head, tail=_wolf_tail, neck=(170, -215), neckw=50, stride=520)


def _bear_head(c, hx, hy, eye, look, t, col="6a4630"):
    col = C(col)
    for ex in (-26, 14): c.new_path(); c.arc(hx + ex, hy - 34, 16, 0, 7); fill(c, col)
    c.new_path(); c.arc(hx, hy, 46, 0, 7); fill(c, col)
    ell(c, hx + 40, hy + 14, 32, 22); fill(c, C("a07a58")); c.new_path(); ell(c, hx + 66, hy + 6, 10, 8); fill(c, INK)
    _eye(c, hx + 16, hy - 10, 8, eye, look)


def _bear_tail(c, tx, ty, k, ph): c.new_path(); c.arc(tx + 8, ty + 20, 16, 0, 7); fill(c, C("5a3a28"))


def _bear_extra(c, k):
    c.new_path(); ell(c, 80, -275, 110, 60); fill(c, C("6a4630"))                    # shoulder hump


BEAR = dict(L=400, H=280, bh=185, lw=36, col="6a4630", belly="7a5640", paw=1, head=_bear_head, tail=_bear_tail, extra=_bear_extra, neck=(215, -250), stride=560)


def _lion_head(c, hx, hy, eye, look, t):
    r = random.Random(2)
    for k in range(18):
        a = k / 18 * 2 * math.pi; c.new_path(); c.arc(hx - 8 + math.cos(a) * 54, hy + math.sin(a) * 58, 30, 0, 7); fill(c, C("8a4a1e"))
    c.new_path(); c.arc(hx + 8, hy, 44, 0, 7); fill(c, C("d8a050"))
    ell(c, hx + 46, hy + 16, 26, 20); fill(c, C("f0d8a8")); c.new_path(); c.arc(hx + 66, hy + 8, 8, 0, 7); fill(c, INK)
    _eye(c, hx + 24, hy - 8, 8, eye, look)


def _lion_tail(c, tx, ty, k, ph):
    line(c, [(tx, ty), (tx - 80, ty + 50 + 10 * math.sin(ph)), (tx - 130, ty + 20)], C("d8a050"), 11); c.new_path(); ell(c, tx - 136, ty + 18, 16, 12); fill(c, C("8a4a1e"))


LION = dict(L=380, H=270, bh=135, lw=26, col="d8a050", belly="ecc890", paw=1, head=_lion_head, tail=_lion_tail, neck=(210, -290), neckw=64, stride=600)


def _rhino_head(c, hx, hy, eye, look, t):
    col = C("8a8478")
    _ear(c, hx - 36, hy - 34, 20, 34, col, -.3)
    c.new_path(); c.move_to(hx - 50, hy - 30); c.curve_to(hx + 20, hy - 50, hx + 110, hy - 10, hx + 140, hy + 30); c.line_to(hx + 130, hy + 70)
    c.curve_to(hx + 60, hy + 90, hx - 40, hy + 70, hx - 50, hy - 30); fill(c, col)
    c.new_path(); c.move_to(hx + 100, hy + 10); c.curve_to(hx + 130, hy - 50, hx + 150, hy - 90, hx + 150, hy - 110); c.curve_to(hx + 150, hy - 60, hx + 145, hy, hx + 140, hy + 30); c.close_path(); fill(c, C("e8dcc0"))
    c.new_path(); c.move_to(hx + 50, hy - 20); c.line_to(hx + 66, hy - 60); c.line_to(hx + 78, hy - 14); fill(c, C("e8dcc0"))
    _eye(c, hx + 10, hy - 4, 8, eye, look)


def _rhino_extra(c, k):
    for q in range(4): line(c, [(-140 + q * 90, -390), (-130 + q * 90, -300)], (0, 0, 0, .12), 6)


RHINO = dict(L=540, H=400, bh=270, lw=56, col="8a8478", belly="9a9488", hoof="5a5448", head=_rhino_head, extra=_rhino_extra,
             tail=lambda c, tx, ty, k, ph: line(c, [(tx, ty + 20), (tx - 30, ty + 90)], C("7a7468"), 8), neck=(285, -300), stride=700)


def _skunk_head(c, hx, hy, eye, look, t):
    c.new_path(); c.arc(hx, hy, 26, 0, 7); fill(c, INK); _ear(c, hx - 8, hy - 20, 14, 12, INK)
    c.new_path(); c.move_to(hx + 18, hy - 6); c.line_to(hx + 52, hy + 8); c.line_to(hx + 18, hy + 18); fill(c, INK)
    line(c, [(hx - 10, hy - 26), (hx + 30, hy + 4)], (1, 1, 1), 6); _eye(c, hx + 10, hy - 6, 6, eye, look)


def _skunk_tail(c, tx, ty, k, ph):
    c.new_path(); c.move_to(tx + 10, ty + 10); c.curve_to(tx - 70, ty - 10, tx - 70, ty - 150, tx + 10, ty - 170); c.curve_to(tx - 30, ty - 120, tx - 30, ty - 40, tx + 20, ty + 30); fill(c, INK)
    line(c, [(tx - 20, ty), (tx - 40, ty - 100), (tx, ty - 160)], (1, 1, 1), 10)


SKUNK = dict(L=150, H=80, bh=58, lw=10, col="1e1e24", paw=1, head=_skunk_head, tail=_skunk_tail, extra=lambda c, k: line(c, [(-70, -82), (55, -84)], (1, 1, 1), 10),
             neck=(80, -85), stride=260)


def _dog_head(c, hx, hy, eye, look, t, col="c8a070"):
    col = C(col); c.new_path(); c.arc(hx, hy, 30, 0, 7); fill(c, col)
    ell(c, hx + 28, hy + 8, 22, 15); fill(c, mix(col, (1, 1, 1), .25)); c.new_path(); c.arc(hx + 48, hy + 4, 6, 0, 7); fill(c, INK)
    ell(c, hx - 16, hy - 4, 11, 24, .4); fill(c, mix(col, (0, 0, 0), .25)); _eye(c, hx + 10, hy - 8, 7, eye, look)


DOG = dict(L=210, H=125, bh=75, lw=13, col="c8a070", belly="dcc090", paw=1, head=_dog_head,
           tail=lambda c, tx, ty, k, ph: line(c, [(tx, ty), (tx - 30, ty - 40 - 10 * math.sin(ph * 3)), (tx - 20, ty - 70)], C("c8a070"), 10), neck=(110, -150), stride=360)


def _cat_head(c, hx, hy, eye, look, t, col="8a8a94"):
    col = C(col)
    for sx in (-14, 12): c.new_path(); c.move_to(hx + sx - 10, hy - 16); c.line_to(hx + sx, hy - 42); c.line_to(hx + sx + 10, hy - 16); fill(c, col)
    c.new_path(); c.arc(hx, hy, 26, 0, 7); fill(c, col); c.new_path(); c.move_to(hx + 24, hy + 2); c.line_to(hx + 30, hy + 6); c.line_to(hx + 24, hy + 9); fill(c, C("e8909a"))
    for q in (-1, 1): line(c, [(hx + 22, hy + 8), (hx + 50, hy + 4 + q * 8)], (1, 1, 1, .7), 2)
    _eye(c, hx + 10, hy - 5, 7, eye, look)


def CAT(col="8a8a94"):
    return dict(L=115, H=62, bh=44, lw=8, col=col, paw=1, head=lambda c, hx, hy, e, lk, t: _cat_head(c, hx, hy, e, lk, t, col),
                tail=lambda c, tx, ty, k, ph: line(c, [(tx, ty), (tx - 30, ty - 30), (tx - 20 + 8 * math.sin(ph * 2), ty - 70)], C(col), 8), neck=(62, -82), stride=220)


# ---------------------------------------------------------------- birds
def wing_bird(c, x, y, s=1., f=1, t=0., flap=1., col="6a4a30", head_col=None, beak="f0b040", eye="finn", span=1., glide=0., rider=None, talons=None,
              kind="eagle", look=(0, 0), tuck=0.):
    """big bird in flight, side-ish view. s=1 → body 160 px long, wingspan ~ 520*span px. rider = fn(c, sx, sy) drawn on the back between the wings.
    kind: eagle (white head), condor (black + white collar, bald head), hawk, falcon, pigeon. tuck = wings folded (dive)."""
    col = C(col); dk = mix(col, (0, 0, 0), .3); lt_ = mix(col, (1, 1, 1), .18)
    hc = C(head_col) if head_col else ((1, 1, 1) if kind == "eagle" else C("c87a6a") if kind == "condor" else col)
    fl = math.sin(t * 7 * flap) * (1 - glide) * (1 - tuck); sp = 270 * span * (1 - .7 * tuck)
    c.save(); c.translate(x, y); c.scale(f * s, s)
    def wing(sign, colw, ph_off=0.):
        a = fl * .9 + ph_off; tipy = -sp * .55 * a - 20; c.new_path()
        c.move_to(-30, -10); c.curve_to(-50, tipy * .5 - 10, -90 - sp * .3, tipy - 10, -60 - sp * .25, tipy)
        for k in range(5):                                                # rounded primary feathers (not a saw edge)
            fx = -60 - sp * .25 + k * sp * .1; d = 26 + k * 3 * sign
            c.curve_to(fx + sp * .01, tipy + d + 10, fx + sp * .09, tipy + d + 10, fx + sp * .1, tipy + 6)
        c.curve_to(40, tipy * .4, 50, -10, 40, -6); c.close_path(); fill(c, colw)
    wing(1, dk, .15)                                                       # far wing
    c.new_path(); c.move_to(-80, -6); c.line_to(-150, -24); c.line_to(-160, 10); c.line_to(-150, 22); c.close_path(); fill(c, dk)   # tail
    c.new_path(); ell(c, 0, 0, 92, 34, -.05); fill(c, col)
    if kind == "condor": c.new_path(); ell(c, 66, -8, 26, 22); fill(c, (1, 1, 1))
    c.new_path(); ell(c, 70, -10, 30, 24); fill(c, hc if kind == "eagle" else col)            # neck
    c.new_path(); c.arc(94, -18, 25, 0, 7); fill(c, hc)
    c.new_path(); c.move_to(112, -24); c.curve_to(150, -26, 150, -4, 136, 4); c.line_to(116, -4); c.close_path(); fill(c, C(beak))
    _eye(c, 100, -22, 7, eye, look)
    if talons:
        for k in (-1, 1): line(c, [(10 + k * 16, 26), (16 + k * 16, 60)], C("f0b040"), 7); line(c, [(16 + k * 16, 60), (30 + k * 16, 66)], INK, 4)
    wing(-1, lt_)                                                          # near wing
    if rider: rider(c, -10, -30)                                           # rider sits on top of the near wing root (stays visible)
    c.restore()


def pigeon(c, x, y, s=1., f=1, t=0., sit=True, eye="finn", bob=True):
    """perched pigeon, feet at y (s=1 → 70 px tall)"""
    c.save(); c.translate(x, y - (abs(math.sin(t * 5)) * 3 if bob else 0)); c.scale(f * s, s); g = C("8a90a0")
    line(c, [(-4, 0), (-6, -14)], C("d86a6a"), 4); line(c, [(8, 0), (6, -14)], C("d86a6a"), 4)
    c.new_path(); ell(c, 0, -32, 30, 20, -.2); fill(c, g)
    c.new_path(); c.move_to(-24, -30); c.line_to(-50, -20); c.line_to(-26, -18); fill(c, mix(g, (0, 0, 0), .3))
    c.new_path(); ell(c, -4, -32, 18, 11, -.3); fill(c, mix(g, (0, 0, 0), .15)); line(c, [(-14, -30), (4, -34)], INK, 3); line(c, [(-12, -24), (6, -28)], INK, 3)
    c.new_path(); c.arc(18, -50, 14, 0, 7); fill(c, C("6a7a8a")); c.new_path(); ell(c, 14, -40, 12, 6); fill(c, C("5a9a8a"))
    c.new_path(); c.move_to(30, -52); c.line_to(42, -48); c.line_to(30, -45); fill(c, C("e8b060")); _eye(c, 22, -53, 4, eye)
    c.restore()


def fly_insect(c, x, y, s=1., t=0., eye="finn"):
    c.save(); c.translate(x, y); c.scale(s, s); w = math.sin(t * 60)
    for sd in (-1, 1): c.new_path(); ell(c, sd * 8, -10 - 4 * w, 12, 6, sd * .6); fill(c, (.85, .92, 1), .6)
    c.new_path(); ell(c, 0, 0, 12, 8); fill(c, INK); c.new_path(); c.arc(10, -2, 6, 0, 7); fill(c, C("3a3a44"))
    c.new_path(); c.arc(13, -3, 3.5, 0, 7); fill(c, LIME if eye == "finn" else C("c83a3a")); c.restore()


def parrot(c, x, y, s=1., f=1, t=0., eye="finn"):
    c.save(); c.translate(x, y); c.scale(f * s, s)
    c.new_path(); c.move_to(-10, -20); c.line_to(-30, 50); c.line_to(-14, 50); c.line_to(4, -16); fill(c, C("3a6ad0"))
    c.new_path(); ell(c, 0, -40, 24, 36, .2); fill(c, C("e83a3a")); c.new_path(); ell(c, -6, -34, 14, 26, .3); fill(c, C("f2c63a"))
    c.new_path(); c.arc(10, -78, 20, 0, 7); fill(c, C("e83a3a")); c.new_path(); c.move_to(24, -84); c.curve_to(42, -82, 42, -64, 30, -60); c.line_to(24, -70); fill(c, C("2a2a2e"))
    c.new_path(); ell(c, 14, -80, 8, 7); fill(c, (1, 1, 1)); _eye(c, 14, -80, 4, eye); c.restore()


def goldfish(c, x, y, s=1., f=1, t=0., eye="finn", flop=0.):
    c.save(); c.translate(x, y); c.rotate(flop * math.sin(t * 14) * .5); c.scale(f * s, s); o = C("f08a2c"); w = math.sin(t * 12) * .3
    c.new_path(); c.move_to(-28, 0); c.line_to(-60, -24 + w * 20); c.line_to(-52, 0); c.line_to(-60, 24 + w * 20); c.close_path(); fill(c, mix(o, (1, 1, 1), .2))
    c.new_path(); ell(c, 0, 0, 36, 22); fill(c, o); c.new_path(); c.move_to(-6, -20); c.line_to(6, -34); c.line_to(16, -18); fill(c, mix(o, (1, 1, 1), .2))
    c.new_path(); c.arc(30, 6, 4, 0, 7); fill(c, INK); _eye(c, 18, -4, 7, eye); c.restore()


def chameleon(c, x, y, s=1., f=1, t=0., col="8a9078", eye=None, tongue=0., look=(0, 0)):
    """Mimic: wrinkled old chameleon on a branch at y (s=1 → 150 px long). col changes for the colour-shift beat."""
    c.save(); c.translate(x, y); c.scale(f * s, s); g = C(col); dk = mix(g, (0, 0, 0), .3)
    for lx in (-30, 34): line(c, [(lx, -20), (lx + 10, -4)], dk, 8); line(c, [(lx + 10, -4), (lx + 18, 0)], dk, 6)
    c.new_path(); c.arc(-60, -26, 22, math.pi * .4, math.pi * 2.1); c.set_source_rgb(*g); c.set_line_width(11); c.stroke()          # curled tail
    c.new_path(); c.move_to(-50, -20); c.curve_to(-40, -70, 40, -76, 60, -40); c.curve_to(64, -24, 30, -12, -50, -20); fill(c, g)
    for k in range(6): line(c, [(-36 + k * 16, -56 + abs(k - 2.5) * 3), (-30 + k * 16, -34)], (0, 0, 0, .14), 3)                 # wrinkles
    c.new_path(); c.move_to(40, -58); c.line_to(52, -82); c.line_to(86, -42); c.line_to(60, -24); c.close_path(); fill(c, g)                     # casque head
    c.new_path(); c.arc(64, -46, 14, 0, 7); fill(c, dk); c.new_path(); c.arc(64, -46, 10, 0, 7); fill(c, mix(g, (1, 1, 1), .2))
    c.new_path(); c.arc(66 + look[0] * 3, -46 + look[1] * 3, 4.5, 0, 7); fill(c, INK)
    if eye: glow(c, 64, -46, 30, "c6ff4a", .5)
    if tongue > 0:
        L_ = 120 * tongue; line(c, [(84, -36), (84 + L_, -36 + 10 * tongue)], C("e8707a"), 6); c.new_path(); c.arc(84 + L_, -36 + 10 * tongue, 8, 0, 7); fill(c, C("e8707a"))
    c.restore()


def snake(c, x, y, s=1., f=1, t=0., eye="crane", coil=0., rear=0., col="5a7a3a"):
    """ground snake; rear 0..1 lifts the head into a strike pose; coil wraps (used around legs in a close-up)"""
    c.save(); c.translate(x, y); c.scale(f * s, s); g = C(col); n = 30; pts = []
    for k in range(n + 1):
        q = k / n; px = -260 + q * 300; py = -14 + math.sin(q * 9 - t * 6) * 16 * (1 - q * .4)
        if q > .75: py -= (q - .75) / .25 * 160 * rear; px -= (q - .75) / .25 * 40 * rear
        pts.append((px, py))
    for k in range(n): line(c, [pts[k], pts[k + 1]], g, 26 - k * .35)
    for k in range(0, n, 3): line(c, [(pts[k][0] - 6, pts[k][1] - 6), (pts[k][0] + 6, pts[k][1] - 6)], C("e8d870"), 5)
    hx, hy = pts[-1]; c.new_path(); ell(c, hx + 14, hy, 28, 18); fill(c, g); _eye(c, hx + 18, hy - 6, 5, eye)
    if rear > .5:
        line(c, [(hx + 40, hy + 4), (hx + 60, hy + 2)], C("d83a3a"), 3); line(c, [(hx + 60, hy + 2), (hx + 68, hy - 4)], C("d83a3a"), 3); line(c, [(hx + 60, hy + 2), (hx + 68, hy + 8)], C("d83a3a"), 3)
    c.restore()


def whale(c, x, y, s=1., f=1, t=0., eye="finn", blow=0.):
    """blue whale, side view; s=1 → 1600 px long (use s ≈ 4.5 for true scale next to a ship). y = water line."""
    c.save(); c.translate(x, y); c.scale(f * s, s); b = C("4a6a90"); dk = mix(b, (0, 0, 0), .25)
    fl = math.sin(t * 1.6) * 30
    c.new_path(); c.move_to(-720, -40); c.line_to(-860, -150 + fl); c.line_to(-820, -40); c.line_to(-860, 70 + fl); c.close_path(); fill(c, dk)
    c.new_path(); c.move_to(-740, -40); c.curve_to(-400, -190, 300, -230, 700, -120); c.curve_to(800, -90, 820, 20, 760, 60); c.curve_to(300, 140, -300, 80, -740, -10); c.close_path(); fill(c, b)
    for k in range(9): line(c, [(380 + k * 30, 40 - k * 2), (100 + k * 30, 80 - k * 2)], (0, 0, 0, .15), 6)       # throat grooves
    c.new_path(); c.move_to(160, 40); c.curve_to(120, 140, 30, 190, -20, 200); c.curve_to(40, 120, 80, 60, 120, 30); fill(c, dk)                  # flipper
    c.new_path(); c.move_to(-300, -130); c.line_to(-330, -185); c.line_to(-250, -140); fill(c, dk)
    for k in range(20): c.new_path(); c.arc(-500 + k * 55, -60 + (k % 3) * 25, 9, 0, 7); fill(c, (1, 1, 1, .08))
    _eye(c, 600, -30, 18, eye)
    if blow > 0:
        for k in range(12):
            q = (t * 1.5 + k / 12) % 1; c.new_path(); c.arc(560 + math.sin(k) * 40 * q, -200 - 380 * q, 30 + 60 * q, 0, 7); fill(c, (1, 1, 1), .5 * blow * (1 - q))
    c.restore()


# ---------------------------------------------------------------- objects Finn becomes
def lamp(c, x, y, s=1., on=1., eye=None, t=0., wobble=0.):
    """floor lamp standing at y (s=1 → 400 px)"""
    c.save(); c.translate(x, y); c.rotate(math.sin(t * 20) * .04 * wobble); c.scale(s, s)
    c.new_path(); ell(c, 0, -6, 70, 14); fill(c, C("3a3a40")); line(c, [(0, -10), (0, -330)], C("4a4a52"), 10)
    c.new_path(); c.move_to(-60, -300); c.line_to(60, -300); c.line_to(40, -400); c.line_to(-40, -400); c.close_path(); fill(c, C("e8d8b0"))
    if on: glow(c, 0, -300, 230, "ffe8a0", .35 * on)
    if eye:
        for sd in (-1, 1): _eye(c, sd * 16, -350, 7, "finn")
    c.restore()


def boat(c, x, y, s=1., f=1, t=0., eye="finn", wake=1., kids=0):
    """small motor boat on the water line y (s=1 → 700 px long); kids = number of child heads on board"""
    c.save(); c.translate(x, y + math.sin(t * 3) * 6); c.rotate(math.sin(t * 2.3) * .025); c.scale(f * s, s)
    c.new_path(); c.move_to(-340, -120); c.line_to(300, -120); c.curve_to(360, -110, 370, -80, 340, -40); c.line_to(-300, 0); c.close_path(); fill(c, C("f4f0e8"))
    c.rectangle(-330, -66, 650, 18); fill(c, C("2e5a9a"))
    for k in range(kids):
        kx = -250 + k * 90; c.new_path(); c.arc(kx, -160, 34, 0, 7); fill(c, INK)
        for ex in (-11, 11): c.new_path(); ell(c, kx + ex, -166, 8, 10); fill(c, (1, 1, 1))
        c.new_path(); c.rectangle(kx - 32, -128, 64, 12); fill(c, C("f26a3a"))                                  # life vests
    c.new_path(); rrect(c, -390, -150, 70, 130, 12); fill(c, C("3a3a44"))                                         # outboard motor
    for sd in (-1, 1): _eye(c, 250 + sd * 24, -95, 12, eye)
    if wake:
        for k in range(10):
            q = (t * 2 + k / 10) % 1; c.new_path(); ell(c, -400 - 300 * q, -10 + 10 * math.sin(k), 30 + 40 * q, 10); fill(c, (1, 1, 1), .5 * (1 - q) * wake)
    c.restore()


def puddle_water(c, x, y, s=1., t=0., q=1.):
    """Finn as a body of water: q=1 standing blob → 0 flat puddle (flowing into a drain)"""
    c.save(); c.translate(x, y); c.scale(s, s); b = C("5ab0e0")
    h = 360 * q; w = 120 + 220 * (1 - q)
    c.new_path(); c.move_to(-w, 0)
    for k in range(13):
        a = k / 12; px = -w + 2 * w * a; py = -h * math.sin(a * math.pi) ** .7 - 8 * math.sin(t * 9 + k)
        c.line_to(px, py)
    c.line_to(w, 0); c.close_path(); fill(c, b, .85)
    c.new_path(); ell(c, -w * .3, -h * .6, 18, 40 * q + 4, -.3); fill(c, (1, 1, 1), .45)
    if q > .3:
        for sd in (-1, 1): _eye(c, sd * 22, -h * .78, 9, "finn")
    c.restore()


def flame_lick(c, x, y, w, h, t, seed=1, a=1., hot=1.):
    """one animated flame tongue, base at (x, y)"""
    r = random.Random(seed); ph = r.random() * 6; sw = math.sin(t * 6 + ph) * w * .35
    for k, (col, sc) in enumerate((("d8381e", 1.), ("f27a1e", .72), ("ffd24a", .45), ("fff4c0", .22))):
        if k == 3 and hot < .6: continue
        hh = h * sc * (1 + .12 * math.sin(t * 9 + ph + k)); ww = w * sc
        c.new_path(); c.move_to(x - ww / 2, y); c.curve_to(x - ww * .6, y - hh * .5, x + sw * .5, y - hh * .7, x + sw, y - hh)
        c.curve_to(x + sw * .3 + ww * .2, y - hh * .6, x + ww * .6, y - hh * .4, x + ww / 2, y); c.close_path(); fill(c, C(col), a)


def fire_line(c, x0, x1, y, h, t, seed=1, a=1., gap=70):
    """a row of flames between x0 and x1 (forest fire front) + glow"""
    glow(c, (x0 + x1) / 2, y - h * .4, max(260, (x1 - x0) * .6), "f27a1e", .35 * a)
    r = random.Random(seed); x = x0
    while x < x1:
        flame_lick(c, x, y + r.uniform(-8, 8), gap * r.uniform(1.4, 2.2), h * r.uniform(.6, 1.15), t, seed=int(x), a=a); x += gap * r.uniform(.7, 1.1)


def embers(c, x, y, w, h, t, n=40, seed=6, a=1.):
    r = random.Random(seed)
    for k in range(n):
        q = (t * r.uniform(.2, .5) + r.random()) % 1; ex = x + r.uniform(-w / 2, w / 2) + math.sin(t * 2 + k) * 30; ey = y - h * q
        c.new_path(); c.arc(ex, ey, r.uniform(2, 5), 0, 7); fill(c, C("ffb84a"), a * (1 - q))


def fire_man(c, x, y, s=1., t=0., q=1., face=True):
    """Crane as fire: a burning humanoid (q=1) that loses its shape into a wild flame mass as q→2 (no more face)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -200, 420 * min(q, 2), "f27a1e", .5)
    spread = max(0, q - 1)
    for k in range(18):
        r = random.Random(k); fx = r.uniform(-90, 90) * (1 + spread * 3); fh = r.uniform(220, 420) * (1 + spread * .6)
        flame_lick(c, fx, -r.uniform(0, 60), r.uniform(70, 130) * (1 + spread), fh, t, seed=k)
    if face and spread < .5:                                               # menacing face: slanted brows, glowing slit eyes, jagged mouth
        a = 1 - spread * 2
        for sd in (-1, 1):
            c.new_path(); c.move_to(sd * 10, -292); c.line_to(sd * 48, -312); c.line_to(sd * 46, -296); c.line_to(sd * 14, -282); c.close_path(); fill(c, C("fff4c0"), a)
            line(c, [(sd * 6, -298), (sd * 54, -330)], C("6a1408"), 9)
        c.new_path(); c.move_to(-44, -250)
        for k in range(9): c.line_to(-44 + k * 11, -250 + (12 if k % 2 else 0) + 8 * math.sin(t * 9))
        c.line_to(44, -232); c.line_to(-44, -232); c.close_path(); fill(c, C("3a0a04"), a)
    embers(c, 0, -100, 300, 600, t, 30, a=1)
    c.restore()


def storm_cloud(c, x, y, w, t, q=1., eye="finn", rain=0., light_a=0., drift=0.):
    """Finn as a storm cloud, centre (x, y), width w; q grows it in; faint lime eyes when he is still himself"""
    if q <= 0: return
    r = random.Random(11); ww = w * q
    for k in range(26):
        px = x + r.uniform(-.5, .5) * ww + math.sin(t * .4 + k) * 12 + drift; py = y + r.uniform(-.12, .1) * ww * .5
        rr = r.uniform(.09, .17) * ww; col = mix(C("3a4050"), C("6a7080"), r.random() * .6)
        c.new_path(); c.arc(px, py, rr, 0, 7); fill(c, col, .95)
    for k in range(10):
        px = x + r.uniform(-.4, .4) * ww + drift; c.new_path(); c.arc(px, y - ww * .08, ww * .1, 0, 7); fill(c, C("7a8090"), .5)
    if light_a > 0:
        glow(c, x + drift, y, ww * .5, "c8e0ff", .5 * light_a)
    if eye and q > .4:
        for sd in (-1, 1): _eye(c, x + drift + sd * ww * .07, y - ww * .02, ww * .016, "finn")
    if rain > 0:
        for k in range(int(220 * rain)):
            rx = x + drift + r.uniform(-.48, .48) * ww; ry0 = y + ww * .06; L_ = r.uniform(300, 1400); yy = ry0 + ((t * 1300 + r.random() * L_) % L_)
            line(c, [(rx, yy), (rx - 8, yy + 40)], (.75, .85, 1, .55), 3)


# ---------------------------------------------------------------- the morph effect
def morph(c, q, x, y, h, draw_a, draw_b, t=0., col="c6ff4a", seed=1):
    """q 0→1: shape A squashes/shrinks into a glowing swirl while shape B grows out of it.
    draw_a(c) / draw_b(c) draw each shape at its final world position; (x, y) = feet point, h = height of the bigger shape."""
    q = clamp(q); qa = clamp(q / .55); qb = clamp((q - .4) / .6)
    cy = y - h * .45
    if qa < 1:
        c.save(); c.translate(x, y); sx = 1 + .25 * math.sin(qa * math.pi); sy = 1 - .6 * ease(qa); c.scale(sx * (1 - .4 * qa), sy); c.translate(-x, -y)
        c.push_group(); draw_a(c); c.pop_group_to_source(); c.paint_with_alpha(1 - ease(qa) * .9); c.restore()
    if qb > 0:
        c.save(); c.translate(x, y); k = .25 + .75 * ease(qb) + .08 * math.sin(qb * math.pi); c.scale(k * (1 + .15 * (1 - qb)), k); c.translate(-x, -y)
        c.push_group(); draw_b(c); c.pop_group_to_source(); c.paint_with_alpha(ease(min(1, qb * 1.5))); c.restore()
    e = math.sin(q * math.pi)                                              # swirl + flash, strongest in the middle
    if e > 0.02:
        glow(c, x, cy, h * .9, col, .55 * e)
        r = random.Random(seed)
        for k in range(36):
            a = r.random() * 6.28 + q * 9 + t * 2; rad = h * (.25 + .5 * r.random()) * (1.2 - .5 * e)
            px, py = x + math.cos(a) * rad, cy + math.sin(a) * rad * .8; c.new_path(); c.arc(px, py, 3 + 6 * r.random(), 0, 7); fill(c, C(col), e)
        for k in range(3):
            c.new_path(); c.arc(x, cy, h * (.3 + .2 * k) * (.6 + .6 * q), q * 8 + k * 2, q * 8 + k * 2 + 2.4); c.set_source_rgba(*C(col), .7 * e); c.set_line_width(6); c.stroke()


def morph_q(u, t0, d=.7):
    """morph progress from shot-local time u, starting at t0, lasting d seconds"""
    return clamp((u - t0) / d)

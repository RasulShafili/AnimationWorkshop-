"""stats: cast + the stat-panel HUD + sharp story props. Imported by sh_a/sh_b/sh_c/sh_d.
Panels live in WORLD coordinates (they float above heads and move with the camera); full panels for the focus character,
mini panels (name + LV + HP bar) for crowds. Red state = DANGER (flashing border + header)."""
from rshlib import *
from fcast import BROCK, firework
import ssets  # noqa: registers subway/bridge

# ---------------------------------------------------------------- cast (readable: Jay orange hoodie + spiky hair; Zia teal + goggles;
# Brock biggest, black jacket + red cap; Kai grey hair, blue coverall; Nova white jacket, silver hair)
JAY = Ch("JAY", 350, "f08a2c", "c86a1a", "2c3550", "f2f2f2", "spiky", "6a3a1c", kind="boy", extra={"hoodie": 1})
ZIA = Ch("ZIA", 342, "1ea0a0", "168080", "2b2440", "f4f4f4", "pony", "1e1410", kind="girl", extra={"skirt": "3a4a7a", "goggles": "e8a030"})
KAI = Ch("KAI", 372, "3a5a8a", "2a4a72", "3a5a8a", "3a2a20", "short", "d8d8d8", kind="man", extra={"glasses": 1})
ENGINEER = Ch("ENGINEER", 392, "c8e03a", "a8c02a", "2e3240", "2a2a2e", "short", "3a2416", kind="man", extra={"cap": "f2c63a"})
NOVA = Ch("NOVA", 345, "f2f2f6", "c8c8d0", "1e1e28", "1e1e28", "pony", "e8e8f0", kind="girl", extra={"jacket": 1})
SISB = Ch("SISB", 240, "e86a9a", "c84a7a", "3a3a54", "f4f4f4", "pigtails", "3a2416", sleeves="short", kind="girl", headk=1.3)

HUD_BLUE = (.45, .78, 1.)
GREEN, YELLOW, RED = C("5ae87a"), C("ffd24a"), C("ff4a4a")


def hp_col(v): return GREEN if v >= 60 else YELLOW if v >= 30 else RED


def info(name, lv, hp, st=None, iq=None, luck=None, secret=None, **k):
    d = dict(name=name, lv=lv, hp=hp, str=st, iq=iq, luck=luck, secret=secret); d.update(k); return d


def _bar(c, x, y, w, h, v, col, a=1.):
    c.new_path(); rrect(c, x, y, w, h, h / 2); c.set_source_rgba(1, 1, 1, .12 * a); c.fill()
    if v > 0: c.new_path(); rrect(c, x, y, max(h, w * clamp(v / 100)), h, h / 2); c.set_source_rgba(*col, a); c.fill()


def hud(c, x, ytop, d, s=1., a=1., red=0., rows=99, t=0., mini=False, pop=None, gray=0., deep=0.):
    """glass stat panel above a head. x = head centre x, ytop = top of the head (world). d = info(...).
    rows = how many lines are revealed (0 name, 1 LV, 2 HP, 3 STR, 4 IQ, 5 LUCK, 6 SECRET) for word-by-word reveals.
    red 0..1 = DANGER state (flashes), pop 0..1 = pop-in scale, gray = panel goes grey (unconscious)."""
    if a <= 0: return
    pop = 1 if pop is None else pop
    k = .55 + .45 * pop + .12 * math.sin(pop * math.pi)                         # overshoot pop
    fl = red * (.55 + .45 * (math.sin(t * 14) > 0))                              # flashing
    bob = 4 * s * math.sin(t * 2.2 + x * .01)
    W_ = (170 if mini else 300) * s
    lines_ = []
    st = [("STR", d.get("str")), ("IQ", d.get("iq")), ("LUCK", d.get("luck"))]
    for extra_ in ("speed", "singing", "memory", "danger"):
        if d.get(extra_) is not None: st.append((extra_.upper(), d[extra_]))
    if mini: H_ = 62 * s
    else:
        nst = len([1 for _, v in st if v is not None]) if rows >= 3 else 0
        sec = d.get("secret") if rows >= 6 else None
        font(c, 19 * s); sl = _wrap_(c, sec, W_ - 36 * s) if sec else []
        H_ = (84 + 30 * min(nst, max(0, rows - 2)) + (30 + 24 * len(sl) if sl else 0)) * s
    c.save(); c.translate(x, ytop - 22 * s + bob); c.scale(k, k); c.translate(0, -H_ - 16 * s)
    c.push_group()
    border = mix(HUD_BLUE, RED, red) if not gray else (.6, .6, .62)
    bg = mix((.04, .07, .16), (.25, .02, .04), fl)
    rrect(c, -W_ / 2, 0, W_, H_, 14 * s); c.set_source_rgba(*bg, .82); c.fill_preserve(); c.set_source_rgba(*border, .95); c.set_line_width(2.6 * s); c.stroke()
    rrect(c, -W_ / 2 + 3 * s, 3 * s, W_ - 6 * s, H_ * .4, 12 * s); c.set_source_rgba(1, 1, 1, .05); c.fill()
    c.new_path(); c.move_to(-12 * s, H_); c.line_to(0, H_ + 14 * s); c.line_to(12 * s, H_); c.close_path(); c.set_source_rgba(*border, .95); c.fill()
    px = -W_ / 2 + 16 * s
    if red > .02:                                                               # DANGER header
        font(c, (24 if mini else 30) * s); lb = "⚠ DANGER"; text(c, lb, -tw(c, lb) / 2, 32 * s, mix((1, 1, 1), RED, .3 + .7 * (fl > .5)))
    else:
        nm = d["name"].upper(); fs_ = (19 if mini else 24) * s; font(c, fs_)
        while tw(c, nm) > W_ * .6 and fs_ > 8: fs_ *= .9; font(c, fs_)
        text(c, nm, px, (26 if mini else 30) * s, (1, 1, 1))
        if rows >= 1:
            lv = f"LV {d['lv']}"; font(c, (16 if mini else 20) * s); lw = tw(c, lv) + 16 * s
            c.new_path(); rrect(c, W_ / 2 - lw - 12 * s, (9 if mini else 11) * s, lw, (24 if mini else 26) * s, 8 * s); c.set_source_rgba(*HUD_BLUE, .9); c.fill()
            text(c, lv, W_ / 2 - lw - 4 * s, (27 if mini else 30) * s, (.03, .05, .12))
    if rows >= 2 or mini:                                                        # HP bar
        hp = d["hp"]; y = (38 if mini else 46) * s
        if not mini: font(c, 18 * s); text(c, "HP", px, y + 15 * s, (.85, .9, 1))
        bx = px + (0 if mini else 36 * s); bw = W_ - 32 * s - (0 if mini else 36 * s) - (0 if mini else 58 * s)
        _bar(c, bx, y, bw, (12 if mini else 16) * s, hp, (.6, .6, .62) if gray else hp_col(hp))
        if not mini: font(c, 18 * s); v = f"{int(round(hp))}%"; text(c, v, W_ / 2 - 16 * s - tw(c, v), y + 15 * s, hp_col(hp) if not gray else (.7, .7, .7))
    if not mini:
        y = 84 * s
        for j, (lb, v) in enumerate([q for q in st if q[1] is not None]):
            if rows < 3 + j: break
            font(c, 17 * s); text(c, lb, px, y + 14 * s, (.8, .86, 1))
            _bar(c, px + 74 * s, y + 2 * s, W_ - 32 * s - 74 * s - 46 * s, 12 * s, v, HUD_BLUE if lb != "DANGER" else RED)
            vs = str(int(v)); text(c, vs, W_ / 2 - 16 * s - tw(c, vs), y + 14 * s, (1, 1, 1)); y += 30 * s
        if rows >= 6 and d.get("secret"):
            font(c, 16 * s); text(c, "SECRET", px, y + 18 * s, YELLOW); y += 26 * s
            font(c, 19 * s)
            for ln in _wrap_(c, d["secret"], W_ - 36 * s): text(c, ln, px, y + 16 * s, (1, .95, .8)); y += 24 * s
    c.pop_group_to_source(); c.paint_with_alpha(a * (.6 + .4 * clamp(pop * 2)))
    if red > .02: glow(c, 0, H_ / 2, W_ * .8, "ff3a3a", .18 * fl * a)
    c.restore()


def _wrap_(c, s, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(c, t) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + ([cur] if cur else [])


def hud_on(F_, r, d, **k):
    """panel above a drawn character (r = return value of F.ch)"""
    hud(F_.c, r["head"][0], r["top"] - 6, d, t=F_.t, **k)


# ---------------------------------------------------------------- crowds with panels
GIRLS = ["Mia", "Lucy", "Ana", "Sara", "Ivy", "Nina", "Rosa", "Kim", "Eva", "Zoe", "Yuki", "Amy", "Lena", "Cora", "Gia", "Ida", "Lia", "Maya"]
BOYS = ["Dan", "Omar", "Ravi", "Tom", "Ken", "Leo", "Max", "Ben", "Ali", "Raj", "Sam", "Paul", "Joe", "Ari", "Bo", "Finn", "Hugo", "Jon"]
NAMES = ["Dan", "Mia", "Omar", "Lucy", "Ravi", "Ana", "Tom", "Sara", "Ken", "Ivy", "Leo", "Nina", "Max", "Rosa", "Ben", "Kim", "Ali", "Eva",
         "Raj", "Zoe", "Sam", "Yuki", "Paul", "Amy", "Joe", "Lena", "Ari", "Bo", "Cora", "Finn", "Gia", "Hugo", "Ida", "Jon", "Kai", "Lia"]


def x_info(i):
    r = random.Random(i * 13 + 5); nm = (GIRLS if extra(i).kind == "girl" else BOYS)[i % 18]
    return info(nm, r.randint(12, 64), r.randint(70, 100), r.randint(10, 80), r.randint(60, 130), r.randint(5, 95))


def crowd_people(F_, people, red_fn=None, huds=True, hud_s=.9, mini=True, pop_fn=None, alpha=1.):
    """people = [(id, x, y, pose dict)] drawn far→near (by y); red_fn(id) → 0..1 DANGER; pop_fn(id) → 0..1 pop-in"""
    out = {}
    for i, x, y, p in sorted(people, key=lambda q: q[2]):
        ch = extra(i, 330 + (i * 37) % 40); r = F_.ch(ch, x, y, p, alpha=alpha); out[i] = r
    if huds:
        for i, x, y, p in sorted(people, key=lambda q: q[2]):
            r = out[i]; pp = pop_fn(i) if pop_fn else 1
            if pp > 0: hud(F_.c, r["head"][0], r["top"] - 4, x_info(i), s=hud_s, t=F_.t, mini=mini, red=red_fn(i) if red_fn else 0, pop=pp)
    return out


def idle(F_, i, kind="phone", f=None):
    """small life for an extra: phone scroll / coffee sip / chat gesture / look around (every second something moves)"""
    t = F_.t + i * .77; r = random.Random(i); f = f if f is not None else r.choice((-1, 1))
    if kind == "phone":
        return dict(face=f, ra=(1.15, 1.35 + .08 * math.sin(t * 3)), la=DOWN, look=(f * .6, .5), tilt=.08 * f,
                    hold={"ra": lambda c_, hp, a_: phone_hand(c_, hp, 1.1)})
    if kind == "coffee":
        return dict(face=f, ra=(.35 + .12 * math.sin(t * 1.3), 1.75), la=DOWN, look=(f * .5, .2 * math.sin(t)), hold={"ra": lambda c_, hp, a_: _cup(c_, hp)})
    if kind == "chat":
        return dict(face=f, ra=(.5 + .35 * math.sin(t * 4), 1.3 + .3 * math.sin(t * 3)), la=(.2, .3), talk=1)
    if kind == "look":
        return dict(face=f, look=(math.sin(t * .8), -.2), ra=DOWN, la=DOWN)
    return dict(face=f)


def _cup(c, hp):
    c.new_path(); rrect(c, hp[0] - 10, hp[1] - 30, 20, 30, 4); fill(c, C("f4f0ea")); c.rectangle(hp[0] - 10, hp[1] - 20, 20, 8); fill(c, C("8a5a3a"))


# ---------------------------------------------------------------- story props
def dep_board(c, x, y, s=1., t=0., swing=0., rods=(1, 1), sparks=0., broken=0.):
    """hanging departure board (the thing that falls in c01). x, y = centre of the board; rods go up to the ceiling (y 250)."""
    c.save(); c.translate(x, y); c.rotate(swing)
    w, h = 560 * s, 150 * s
    for k, sd in enumerate((-1, 1)):                                            # hanging rods + bolts at the top
        if rods[k]: line(c, [(sd * w * .36, -h / 2), (sd * w * .36, -h / 2 - 1000)], C("6a7078"), 9 * s)
        elif not broken: line(c, [(sd * w * .36, -h / 2), (sd * w * .36 + 10, -h / 2 - 60 * s)], C("6a7078"), 9 * s)
    c.new_path(); rrect(c, -w / 2, -h / 2, w, h, 12 * s); fill(c, C("23262c")); c.new_path(); rrect(c, -w / 2 + 12 * s, -h / 2 + 12 * s, w - 24 * s, h - 24 * s, 6 * s); fill(c, C("0c0d10"))
    if not broken or broken < .5:
        font(c, 30 * s); text(c, "LINE 3   CITY PARK", -w / 2 + 30 * s, -h / 2 + 56 * s, C("ffb43a"))
        text(c, "2 MIN", w / 2 - 140 * s, -h / 2 + 56 * s, C("ffb43a"))
        font(c, 24 * s); text(c, "LINE 1   AIRPORT       7 MIN", -w / 2 + 30 * s, -h / 2 + 106 * s, C("ffb43a", .8))
    else:
        for k in range(5): line(c, [(-w * .3 + k * 70 * s, -h * .4), (-w * .2 + k * 60 * s, h * .3)], (.6, .65, .7), 3)   # cracked glass
    c.restore()
    if sparks > 0:
        r = random.Random(int(t * 20))
        for k in range(14):
            a = r.uniform(0, math.pi * 2); L = r.uniform(20, 90) * sparks
            sx_ = x - w * .36 + r.uniform(-8, 8); sy = y - h / 2 - r.uniform(0, 30)
            line(c, [(sx_, sy), (sx_ + math.cos(a) * L, sy + abs(math.sin(a)) * L)], (1, .85, .4, sparks), 3)
        glow(c, x - w * .36, y - h / 2, 80, "ffd27a", .5 * sparks)


def bolt_insert(F_, loose=0., sparks=0.):
    """macro insert: ceiling plate with 4 bolts, one turning out and falling, dust"""
    c = F_.dark((.1, .1, .12)); t = F_.t
    _grad_rect(c, 0, 0, W, H, (.22, .23, .26), (.12, .12, .14))
    c.rectangle(0, 0, W, 300); fill(c, C("3a3e46"))
    c.new_path(); rrect(c, 660, 240, 600, 160, 14); fill(c, C("7a8088")); c.new_path(); rrect(c, 660, 240, 600, 30, 14); fill(c, C("9aa0a8"))
    line(c, [(960, 400), (960, 720)], C("6a7078"), 46)                         # the rod going down to the board
    c.new_path(); rrect(c, 420, 700, 1080, 260, 16); fill(c, C("23262c")); c.rectangle(440, 720, 1040, 220); fill(c, C("0c0d10"))
    font(c, 64); text(c, "LINE 3   CITY PARK", 480, 860, C("ffb43a"))
    glow(c, 960, 300, 700, "eef2ff", .12)
    for k, bx in enumerate((720, 840, 1080, 1200)):
        out_ = loose if k == 3 else 0; wob = math.sin(t * 30) * 4 * out_ if k == 3 else 0
        y = 320 + out_ * 90
        if k == 3 and loose > .95:                                              # fallen bolt
            y = 320 + 90 + falling(F_.u, F_.D * .55, 0, 2600) if F_.u > F_.D * .55 else y
        c.save(); c.translate(bx + wob, y); c.rotate(out_ * t * 6)
        c.new_path()
        for j in range(6): a = j / 6 * math.pi * 2; (c.line_to if j else c.move_to)(math.cos(a) * 34, math.sin(a) * 34)
        c.close_path(); fill(c, C("b8bec8")); c.new_path(); c.arc(0, 0, 14, 0, 7); fill(c, C("8a9098")); c.restore()
        if k == 3 and out_ > .1:
            for j in range(int(out_ * 6)): c.rectangle(bx - 10, 360 + j * 14, 20, 6); fill(c, C("c8ced8"))   # thread showing
    if sparks:
        r = random.Random(int(t * 24))
        for k in range(20):
            a = r.uniform(0, math.pi); L = r.uniform(40, 160)
            line(c, [(1200, 360), (1200 + math.cos(a) * L, 360 + math.sin(a) * L)], (1, .85, .4, sparks), 4)
    r = random.Random(7)
    for k in range(40):                                                         # dust trickling
        x = 1150 + r.uniform(-60, 60); y = (r.uniform(0, 800) + t * 300 * r.uniform(.6, 1.2)) % 800 + 380
        c.new_path(); c.arc(x, y, r.uniform(2, 4), 0, 7); fill(c, (.85, .85, .8, .5 * loose))
    return c


def _grad_rect(c, x, y, w, h, top, bot):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.rectangle(x, y, w, h); c.set_source(g); c.fill()


def debris(c, x, y, t, t0, n=18, seed=3, col=(.55, .58, .62)):
    """pieces flying from an impact at shot time t0 (world coords), land on the floor y"""
    if t < t0: return
    r = random.Random(seed); d = t - t0
    for k in range(n):
        vx = r.uniform(-500, 500); vy = r.uniform(-700, -200); px = x + vx * d * (1 - min(d, 1.2) * .4); py = min(y, y + vy * d + 1400 * d * d)
        c.save(); c.translate(px, py); c.rotate(d * r.uniform(-8, 8) if py < y else r.uniform(0, 3)); c.rectangle(-r.uniform(6, 18), -5, r.uniform(12, 34), 10); fill(c, col); c.restore()
    if d < 1.6:
        g = cairo.RadialGradient(x, y - 40, 10, x, y - 40, 260 + 300 * d); g.add_color_stop_rgba(0, .8, .78, .72, .55 * (1 - d / 1.6)); g.add_color_stop_rgba(1, .8, .78, .72, 0)
        c.set_source(g); c.new_path(); c.arc(x, y - 40, 260 + 300 * d, 0, 7); c.fill()


def eye_glow(F_, r, a=1., col="7ad8ff", f=0):
    """Jay's eyes glow faintly when he reads panels: two small cyan halos on the eyes only"""
    if a <= 0: return
    hx, hy = r["head"]; R = r["R"]; ex = hx + R * .34 * f; sp = R * .36 * (1 - .25 * abs(f))
    for sd in (-1, 1): glow(F_.c, ex + sd * sp, hy - R * .02, R * .38, col, .55 * a)


def rewind(F_, a=1.):
    """'3 weeks earlier' rewind look: horizontal VHS lines + blue tint (post overlay)"""
    def fx(c):
        if a <= 0: return
        r = random.Random(int(F_.t * 12))
        c.rectangle(0, 0, W, H); c.set_source_rgba(.2, .3, .6, .18 * a); c.fill()
        for k in range(10):
            y = r.uniform(0, H); c.rectangle(0, y, W, r.uniform(2, 8)); c.set_source_rgba(1, 1, 1, .12 * a); c.fill()
    F_.post.append(fx)


def power_pole(c, x, yf, h=900, t=0., hit=0.):
    """wooden power pole with a crossarm, insulators and a transformer can; wires go off both sides"""
    top = yf - h
    c.rectangle(x - 14, top, 28, h); fill(c, C("5a4030")); c.rectangle(x - 14, top, 8, h); fill(c, C("6a4c3a"))
    c.rectangle(x - 150, top + 40, 300, 18); fill(c, C("4a3424"))
    for dx in (-130, -60, 60, 130): c.new_path(); rrect(c, x + dx - 7, top + 18, 14, 26, 4); fill(c, C("8ad0c8"))
    c.new_path(); rrect(c, x + 18, top + 110, 60, 90, 10); fill(c, C("6a7078")); c.rectangle(x + 18, top + 120, 60, 6); fill(c, C("4a5058"))
    if hit > 0: glow(c, x, top + 40, 260, "bfe4ff", .8 * hit)


def wires(c, pts, sag=60, col="1a1a20", w=4):
    for a, b in zip(pts, pts[1:]):
        c.new_path(); c.move_to(*a); c.curve_to(a[0] + (b[0] - a[0]) * .33, a[1] + sag, a[0] + (b[0] - a[0]) * .66, b[1] + sag, *b)
        c.set_source_rgba(*C(col), 1); c.set_line_width(w); c.stroke()


def house_front(c, x, yf, lit=1., col="6a5a7a", night=True):
    """sharp two-storey house front (Jay's house): roof, door, 4 windows, the upstairs-right window = Jay's room (lit blue)"""
    w, h = 620, 520
    c.rectangle(x - w / 2, yf - h, w, h); fill(c, C(col)); c.rectangle(x - w / 2, yf - h, w, 16); fill(c, mix(C(col), (0, 0, 0), .3))
    c.new_path(); c.move_to(x - w / 2 - 40, yf - h); c.line_to(x, yf - h - 230); c.line_to(x + w / 2 + 40, yf - h); c.close_path(); fill(c, C("3a2e3a"))
    for k in range(10): line(c, [(x - w / 2 - 30 + k * 70, yf - h - 4), (x - w / 2 + 40 + k * 64 * .5, yf - h - 60 - k * 0)], (0, 0, 0, .0), 1)
    c.rectangle(x - 50, yf - 220, 100, 220); fill(c, C("3a2a22")); c.new_path(); c.arc(x + 30, yf - 110, 6, 0, 7); fill(c, C("e8c060"))
    for (wx, wy, on) in ((x - 200, yf - 380, .3), (x + 200, yf - 380, lit), (x - 200, yf - 170, .2), (x + 200, yf - 170, .15)):
        c.rectangle(wx - 70, wy - 70, 140, 140); fill(c, C("e8e4da"))
        col_ = mix((.12, .14, .22), (.55, .75, 1.) if on > .5 else (1, .85, .5), on); c.rectangle(wx - 60, wy - 60, 120, 120); fill(c, col_)
        line(c, [(wx, wy - 60), (wx, wy + 60)], C("e8e4da"), 6); line(c, [(wx - 60, wy), (wx + 60, wy)], C("e8e4da"), 6)
        if on > .5: glow(c, wx, wy, 200, "7aa8ff", .35 * on)
    c.rectangle(x - w / 2 - 20, yf, w + 40, 14); fill(c, C("4a4a52"))


def spark_path(c, pts, q, t, col="9ad8ff"):
    """an electric spark travelling along a polyline (q 0..1), with a glowing trail"""
    if q <= 0: return
    L = [0.]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    d = q * L[-1]; r = random.Random(int(t * 30))
    for k in range(len(pts) - 1):
        if L[k + 1] < d - 260 or L[k] > d: continue
        a, b = pts[k], pts[k + 1]
        u0 = clamp((d - 260 - L[k]) / max(L[k + 1] - L[k], 1)); u1 = clamp((d - L[k]) / max(L[k + 1] - L[k], 1))
        p0 = (lerp(a[0], b[0], u0), lerp(a[1], b[1], u0)); p1 = (lerp(a[0], b[0], u1), lerp(a[1], b[1], u1))
        line(c, [p0, p1], (*C(col), .7), 10); line(c, [p0, p1], (1, 1, 1, .9), 3)
    for k in range(len(pts) - 1):
        if L[k] <= d <= L[k + 1]:
            u = (d - L[k]) / max(L[k + 1] - L[k], 1); hx, hy = lerp(pts[k][0], pts[k + 1][0], u), lerp(pts[k][1], pts[k + 1][1], u)
            glow(c, hx, hy, 90, col, .9)
            for j in range(7): a_ = r.uniform(0, 6.3); line(c, [(hx, hy), (hx + math.cos(a_) * r.uniform(20, 60), hy + math.sin(a_) * r.uniform(20, 60))], (1, 1, 1, .9), 3)
            return hx, hy


def chocolate(c, x, y, s=1., ang=0., bitten=0.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.new_path(); rrect(c, -40, -18, 80, 36, 4); fill(c, C("6a3a20"))
    for k in range(4): line(c, [(-40 + k * 20, -18), (-40 + k * 20, 18)], C("4a2614"), 2)
    c.new_path(); rrect(c, 0, -20, 44, 40, 3); fill(c, C("c83a3a")); font(c, 10); text(c, "CHOCO", 4, 4, (1, 1, 1))
    c.restore()


def pancake(c, x, y, ang=0., s=1.):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.new_path(); ell(c, 0, 0, 46, 12); fill(c, C("e8b060")); c.new_path(); ell(c, 0, -3, 36, 7); fill(c, C("d89a48")); c.restore()


def flowers_dug(c, x, y, t, dig=1.):
    """garden bed: flowers knocked over + flying dirt"""
    c.new_path(); ell(c, x, y, 160, 26); fill(c, C("5a3a22"))
    for k in range(5): c.save(); c.translate(x - 120 + k * 60, y - 6); c.rotate((-.9 if k % 2 else .8) * dig); line(c, [(0, 0), (0, -60)], C("3a8a3a"), 5); c.new_path(); c.arc(0, -64, 14, 0, 7); fill(c, C(["e84a6a", "ffd24a", "8a6ae8"][k % 3])); c.restore()
    r = random.Random(int(t * 10))
    for k in range(14 if dig else 0):
        ph = (t * 2 + k / 14) % 1; c.new_path(); c.arc(x - 40 - ph * 200 * (1 + k % 3 * .3), y - 30 - math.sin(ph * math.pi) * 140, 6, 0, 7); fill(c, C("6a4a2a"))


def train_pass(c, x, t, cars=4):
    """near-track subway train seen from the side (world coords), x = front of the train; tall enough to hide the platform"""
    top, bot = 470, 1330; L = 1250
    for k in range(cars):
        x1 = x - k * (L + 30); x0 = x1 - L
        c.new_path(); rrect(c, x0, top, L, bot - top, 40); fill(c, C("c8ccd4"))
        c.rectangle(x0, top + 90, L, 16); fill(c, C("e84a3a")); c.rectangle(x0, bot - 170, L, 22); fill(c, C("e84a3a"))
        for j in range(5):
            wx = x0 + 60 + j * 240; c.new_path(); rrect(c, wx, top + 150, 190, 230, 18); fill(c, C("2a3a50"))
            for q in range(2):                                              # passenger silhouettes streak by
                c.new_path(); c.arc(wx + 60 + q * 70, top + 260, 26, 0, 7); fill(c, (.1, .1, .14, .8)); c.rectangle(wx + 40 + q * 70, top + 286, 42, 100); fill(c, (.1, .1, .14, .8))
            line(c, [(wx + 20, top + 170), (wx + 120, top + 170)], (1, 1, 1, .35), 6)
        for dx in (L * .3, L * .7): c.new_path(); rrect(c, x0 + dx - 60, top + 140, 120, bot - top - 330, 6); c.set_source_rgb(*C("9aa0a8")); c.set_line_width(5); c.stroke()
        font(c, 50); text(c, "LINE 3", x0 + 40, top + 70, C("2a2a30"))
        for wx in (x0 + 140, x1 - 140): c.new_path(); c.arc(wx, bot - 20, 46, 0, 7); fill(c, C("2a2a30"))
    for k in range(30):                                                     # speed lines
        rr = random.Random(k); y = rr.uniform(top, bot); line(c, [(x + 60, y), (x + 60 + rr.uniform(100, 400), y)], (1, 1, 1, .25), rr.uniform(3, 9))

"""Reusable shot templates for longform25 films (pipeline, 2026-12-03). Copied by pipeline/newfilm.sh.
Every template takes the shot object F and draws a COMPLETE shot or a standard overlay, so a new film's shot file is mostly
one-line calls. Keep project-specific things out of here."""
from shlib import *


def walker(F_, ch, x0, x1, yf, run=False, t0=0., t1=None, h=None, **p):
    """walk/run from x0 to x1 between shot times t0..t1 (feet never slide: phase = distance); stands still outside that range"""
    x, d = walk_x(F_, x0, x1, t0, t1); f = 1 if x1 >= x0 else -1; h = h or ch.h
    moving = t0 <= F_.u <= (F_.D if t1 is None else t1)
    if moving: return F_.ch(ch, x, yf, walk_pose(d, f, h, run=run, **p), h), x
    q = dict(face=f); q.update(p); return F_.ch(ch, x, yf, q, h), x


def stamp(c, txt, a=1., col="ff4a3a", y=140):
    """top-left story stamp ("YEAR 2126", "DAY 3 · 11:40")"""
    if a <= 0: return
    font(c, 64); w = tw(c, txt); c.push_group()
    for k in range(6): c.new_path(); rrect(c, 50 - k * 3, y - 66 - k * 3, w + 60 + k * 6, 92 + k * 6, 20); c.set_source_rgba(0, 0, 0, .1); c.fill()
    text(c, txt, 80, y, C(col)); c.pop_group_to_source(); c.paint_with_alpha(a)


def ticks(c, F_, lid, items, x=360, y=300, dy=74, col="c6ff4a", size=34):
    """check-tags that pop in on their words: items = [(word, label)]"""
    for k, (w, lb) in enumerate(items):
        t0 = tw_(lid, w)
        if F_.t > t0: tag(c, x, y + k * dy, lb, col, fade_in(F_.t, t0), size=size)


def year_counter(F_, y0, y1, t0, t1, x=W / 2, y=150, label="YEAR", size=120, col="ffd24a"):
    """big rolling year number (time-lapse)"""
    q = ease((F_.t - t0) / max(t1 - t0, .01)); v = int(round(y0 + (y1 - y0) * q)); c = F_.c
    font(c, size); s = f"{label} {v}"; w = tw(c, s)
    c.new_path(); rrect(c, x - w / 2 - 40, y - size * .95, w + 80, size * 1.3, 26); c.set_source_rgba(.04, .05, .1, .72); c.fill()
    text(c, s, x - w / 2, y, C(col)); return v


def phone_chat(F_, msgs, top="Messages", batt=None, signal=True, scale=1., bg=(.05, .05, .08)):
    """full-frame phone insert with chat bubbles: msgs = [(time_shown, text, mine?)]"""
    c = F_.dark(bg)
    def scr(c_, x, y, w, h):
        c_.rectangle(x, y, w, h); fill(c_, C("f2f2f6")); c_.rectangle(x, y, w, 120); fill(c_, C("e2e4ea"))
        font(c_, 26); text(c_, top, x + w / 2 - tw(c_, top) / 2, y + 96, C("2a2a34"))
        if batt is not None: font(c_, 20); text(c_, f"{batt}%", x + w - 80, y + 46, C("d83a3a") if batt < 10 else C("2a2a34"))
        if not signal: font(c_, 20); text(c_, "No signal", x + 40, y + 46, C("2a2a34"))
        yy = y + 170
        for t0, msg, mine in msgs:
            if F_.u < t0: continue
            a = fade_in(F_.u, t0, .2); font(c_, 26, False); lines_ = _wrap(c_, msg, w - 140); bh = 40 + 34 * len(lines_)
            bw = max(tw(c_, l_) for l_ in lines_) + 40; bx = x + w - bw - 24 if mine else x + 24
            c_.push_group(); c_.new_path(); rrect(c_, bx, yy, bw, bh, 22); fill(c_, C("3a8af0") if mine else C("dcdee6"))
            for k, l_ in enumerate(lines_): text(c_, l_, bx + 20, yy + 44 + 34 * k, (1, 1, 1) if mine else C("1a1a22"))
            c_.pop_group_to_source(); c_.paint_with_alpha(a); yy += bh + 18
    phone_screen(c, F_.t, scr, scale=scale); return c


def _wrap(c, s, maxw):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(c, t) > maxw and cur: out.append(cur); cur = w
        else: cur = t
    return out + ([cur] if cur else [])


def news(F_, set_name, draw_cast, title, sub, cam=(1200, 700, 1.1), col="d83a3a"):
    """TV news insert: a mini scene inside a TV on a dark backdrop + LIVE lower third"""
    c = F_.dark((.05, .05, .08))
    def scr(c_, x, y, w, h):
        mini_scene(c_, x, y, w, h, set_name, draw_cast, cam)
        c_.rectangle(x, y + h - 120, w, 120); fill(c_, C("15151a")); c_.rectangle(x, y + h - 120, 230, 120); fill(c_, C(col))
        font(c_, 34); text(c_, "LIVE", x + 70, y + h - 48, (1, 1, 1)); font(c_, 40); text(c_, title, x + 260, y + h - 66, (1, 1, 1))
        font(c_, 26, False); text(c_, sub, x + 260, y + h - 24, (.8, .8, .85))
    tv_frame(c, scr); return c


def split(F_, left, right, gap=10):
    """split screen: left/right = (set_name, cam(cx, cy, z), draw_cast)"""
    c = F_.dark((0, 0, 0)); w = (W - gap) / 2
    for k, (sn, cam, fn) in enumerate((left, right)):
        mini_scene(c, k * (w + gap), 0, w, H, sn, fn, (cam[0], cam[1], cam[2] * 2))
    c.rectangle(w, 0, gap, H); fill(c, (1, 1, 1)); return c


def flash(F_, t0, d=.25, col=(1, 1, 1)):
    """white flash overlay at shot time t0"""
    a = clamp(1 - abs(F_.u - t0) / d)
    if a > 0: F_.post.append(lambda c: (c.rectangle(0, 0, W, H), c.set_source_rgba(*col, a), c.fill()))


def shake(F_, amp=12, t0=0., t1=None):
    """camera shake: call right after F.set (moves the whole world layer)"""
    t1 = F_.D if t1 is None else t1
    if t0 <= F_.u <= t1: F_.c.translate(amp * math.sin(F_.t * 47), amp * .6 * math.cos(F_.t * 39))


def tint(F_, col, a):
    """full-frame colour wash (sepia flashback, red alarm, blue underwater)"""
    if a > 0: F_.post.append(lambda c: (c.rectangle(0, 0, W, H), c.set_source_rgba(*col, a), c.fill()))


# ---- added 2026-12-04 after the owner review of parentskid (riders on the saddle, detailed water) ----
def leg_ik(hip, ft, th, sh_, f):
    """(a1, kb) for _leg so the foot lands on ft; knee bends forward (toward facing f)"""
    d = f or 1; dx, dy = (ft[0] - hip[0]) * d, ft[1] - hip[1]
    L = clamp(math.hypot(dx, dy), abs(th - sh_) + 1e-3, th + sh_ - 1e-3)
    base = math.atan2(dx, dy); k = math.acos(clamp((th * th + L * L - sh_ * sh_) / (2 * th * L), -1, 1))
    a1 = base + k                                           # knee in front of the hip-foot line
    kx, ky = math.sin(a1) * th, math.cos(a1) * th
    a2 = math.atan2(dx - kx, dy - ky); return a1, a1 - a2


def ride(F_, ch, x, y, s=1., f=1, expr="happy", look=None, lean=.3, tilt=0., ra=None, la=None, speed=1., p_extra=None):
    """bike + rider ON it (owner 2026-12-04: riders sat inside the bike): hips on the saddle, hands on the bar, feet on the pedals.
    ra/la given = that hand leaves the bar (wave/shout)."""
    ped = F_.t * 9 * speed; c = F_.c; h = 300 * s
    bike(c, x, y, s, f, None, F_.t, tilt, ped)
    c.save(); c.translate(x, y); c.rotate(tilt * f); c.translate(-x, -y)
    L = lambda lx, ly: (x + f * lx * s, y + ly * s)                       # bike-local → world
    hip = L(-25, -140); ry = hip[1] + .2 * h                               # draw_char sit: hip = y - .2 h
    th, sh_ = .19 * h, .185 * h; cx, cy = L(-10, -50)
    feet = [(cx + f * math.cos(ped + k * math.pi) * 22 * s, cy + math.sin(ped + k * math.pi) * 22 * s) for k in (0, 1)]
    p = dict(face=f, sit=1, ll=leg_ik(hip, feet[1], th, sh_, f), rl=leg_ik(hip, feet[0], th, sh_, f), lean=lean * f, expr=expr, noshadow=1,
             la_to=L(34, -150), ra_to=L(30, -152))
    if ra: p.pop("ra_to"); p["ra"] = ra
    if la: p.pop("la_to"); p["la"] = la
    if look: p["look"] = look
    if p_extra: p.update(p_extra)
    r = F_.ch(ch, hip[0], ry, p, h); c.restore(); return r


def _blob(c, x, y, r, col, a=1.):
    c.new_path(); c.arc(x, y, r, 0, 7); c.set_source_rgba(*col[:3], a); c.fill()


def flood_wave(c, x_front, y_base, h, t, f=1, w=3000):
    """detailed wall of flood water moving in direction f (owner 2026-12-04: water scenes need detail):
    dark back body, front body with flow streaks, rolling foam crest, spray thrown forward, debris tumbling, mist at the front"""
    x0 = x_front - f * w; r = random.Random(3)
    def crest(q, amp=1.):                                     # height of the surface at 0..1 along the wave (front = 1)
        front = 1 - .92 * max(0, q - .9) / .1
        return y_base - h * (.62 + .1 * math.sin(q * 17 + t * 5) + .05 * math.sin(q * 41 - t * 9)) * front * amp
    # back body (darker, taller, slower)
    c.new_path(); c.move_to(x0, y_base + 400)
    for k in range(61): q = k / 60; c.line_to(x0 + f * w * q * .97, crest(q, 1.12) - 30)
    c.line_to(x_front - f * 60, y_base + 400); c.close_path(); c.set_source_rgb(*C("2e281e")); c.fill()
    # front body
    pts = [(x0 + f * w * k / 60, crest(k / 60)) for k in range(61)]
    c.new_path(); c.move_to(x0, y_base + 400); [c.line_to(*p) for p in pts]; c.line_to(x_front, y_base + 400); c.close_path()
    g = cairo.LinearGradient(0, y_base - h, 0, y_base + 200); g.add_color_stop_rgb(0, *C("7a6446")); g.add_color_stop_rgb(.45, *C("4e3f2c")); g.add_color_stop_rgb(1, *C("221d16"))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for k in range(70):                                       # flow streaks moving with the water
        sx = x0 + f * ((r.uniform(0, w) + f * t * 420) % w); sy = r.uniform(y_base - h * .7, y_base + 150); L = r.uniform(60, 180)
        line(c, [(sx, sy), (sx - f * L, sy + r.uniform(-6, 6))], (.85, .78, .62, r.uniform(.12, .3)), r.uniform(2, 5))
    for k in range(25):                                       # brown swirls
        sx = x0 + f * ((r.uniform(0, w) + f * t * 300) % w); sy = r.uniform(y_base - h * .5, y_base + 100)
        c.new_path(); c.arc(sx, sy, r.uniform(14, 40), r.uniform(0, 3), r.uniform(3.5, 6)); c.set_source_rgba(.9, .85, .7, .18); c.set_line_width(3); c.stroke()
    c.restore()
    # debris tumbling in the water (planks, barrels, branches, a tyre)
    for k in range(9):
        q = .35 + .6 * ((k * .137 + t * .05) % 1); dx_ = x0 + f * w * q; dy_ = crest(q) + r.uniform(20, 140) + 10 * math.sin(t * 3 + k)
        c.save(); c.translate(dx_, dy_); c.rotate(t * (1.5 + k % 3) * f + k)
        kind = k % 4
        if kind == 0: c.new_path(); rrect(c, -70, -10, 140, 20, 4); fill(c, C("8a6440")); line(c, [(-60, 0), (60, 0)], C("6a4a2a"), 2)
        elif kind == 1: c.new_path(); rrect(c, -26, -34, 52, 68, 10); fill(c, C("b84a2a")); [line(c, [(-26, yy), (26, yy)], C("7a2a1a"), 4) for yy in (-18, 18)]
        elif kind == 2: line(c, [(-80, 0), (0, -8), (70, 6)], C("5a3e24"), 9); line(c, [(0, -8), (30, -40)], C("5a3e24"), 6); _blob(c, 30, -46, 16, C("4a6a34"))
        else: c.new_path(); c.arc(0, 0, 32, 0, 7); c.set_source_rgb(*C("1a1a1e")); c.set_line_width(14); c.stroke()
        c.restore()
    # foam crest: rolling white blobs along the top, thickest at the front lip
    for k in range(90):
        q = .25 + .75 * k / 90; cx_ = x0 + f * w * q; cy_ = crest(q)
        rr = (8 + 26 * q ** 3) * (0.7 + .3 * math.sin(t * 7 + k * 1.7)); _blob(c, cx_, cy_ + 4, rr, (.95, .95, .92), .85)
        if k % 3 == 0: _blob(c, cx_ - f * 10, cy_ + 22, rr * .6, (.82, .8, .74), .6)
    # spray thrown forward and up from the lip, mist at the front
    lx, ly = pts[-4]
    for k in range(60):
        ph = (k * .618 + t * 1.3) % 1; ang = -1.9 + r.uniform(-.6, .7); sp = r.uniform(120, 420)
        px = lx + f * math.cos(ang + math.pi / 2) * sp * ph * 1.2 + f * 30; py = ly + math.sin(ang) * sp * ph + 500 * ph * ph
        _blob(c, px, py, r.uniform(3, 9) * (1 - ph * .6), (1, 1, 1), .8 * (1 - ph))
    g = cairo.RadialGradient(lx, ly + 80, 10, lx, ly + 80, h * 1.1); g.add_color_stop_rgba(0, 1, 1, 1, .35); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.new_path(); c.arc(lx, ly + 80, h * 1.1, 0, 7); c.set_source(g); c.fill()


def water_surface(c, x0, x1, y0, y1, t, top="5aa8b0", bot="1e4a58", reflect=None, seed=1, speed=1.):
    """sharp animated water: depth gradient, mirrored reflection band, moving ripple highlights, sparkles, shore foam line"""
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *C(top)); g.add_color_stop_rgb(1, *C(bot))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    if reflect:                                                 # reflection blobs (trees / houses / sky) wobbling
        for (rx, rw, rh, col) in reflect:
            for j in range(int(rh / 12)):
                yy = y0 + j * 12; wob = 8 * math.sin(t * 2.2 * speed + j * .9 + rx * .01)
                c.rectangle(rx - rw / 2 + wob, yy, rw * (1 - j * 12 / rh * .5), 7); c.set_source_rgba(*C(col), .28 * (1 - j * 12 / rh)); c.fill()
    r = random.Random(seed)
    for k in range(int((x1 - x0) * (y1 - y0) / 9000)):
        bx = r.uniform(x0, x1); by = r.uniform(y0, y1); d = (by - y0) / max(1, y1 - y0); L = 20 + 70 * d
        xx = x0 + (bx - x0 + t * 30 * speed * (1 if k % 2 else -.6)) % (x1 - x0); a = .18 + .3 * (.5 + .5 * math.sin(t * 3 + k))
        line(c, [(xx, by), (xx + L, by)], (1, 1, 1, a * (1 - .5 * d)), 2 + 3 * d)
    for k in range(int((x1 - x0) / 60)):                         # sparkles
        sx = r.uniform(x0, x1); sy = r.uniform(y0, y0 + (y1 - y0) * .5); a = max(0, math.sin(t * 4 + k * 2.1)) ** 6
        if a > .05: c.new_path(); c.move_to(sx - 10, sy); c.line_to(sx + 10, sy); c.move_to(sx, sy - 6); c.line_to(sx, sy + 6); c.set_source_rgba(1, 1, .9, a); c.set_line_width(2.5); c.stroke()
    c.restore()
    for k in range(int((x1 - x0) / 26)):                         # foam line along the near shore / top edge
        fx = x0 + k * 26 + 6 * math.sin(t * 2 + k); _blob(c, fx, y0 + 2 + 3 * math.sin(t * 3 + k * .7), 7 + 3 * math.sin(k * 1.3), (1, 1, 1), .45)


def splash(c, x, y, t, t0, s=1., col=(1, 1, 1)):
    """impact splash at shot time t0: crown of droplets, a white column, expanding rings"""
    u = t - t0
    if u < 0 or u > 2.2: return
    r = random.Random(int(x) + 7)
    if u < .9:
        q = u / .9; c.new_path(); c.move_to(x - 40 * s, y); c.curve_to(x - 30 * s, y - 220 * s * math.sin(math.pi * q), x + 30 * s, y - 220 * s * math.sin(math.pi * q), x + 40 * s, y); c.close_path(); c.set_source_rgba(*col, .8 * (1 - q)); c.fill()
        for k in range(26):
            a = -math.pi * r.uniform(.1, .9); sp = r.uniform(180, 420) * s
            px = x + math.cos(a) * sp * u; py = y + math.sin(a) * sp * u * 1.3 + 700 * s * u * u
            if py < y + 10: _blob(c, px, py, r.uniform(4, 11) * s, col, .9 * (1 - q * .7))
    for k in range(3):
        q = clamp((u - k * .25) / 1.6)
        if 0 < q < 1: c.new_path(); c.save(); c.translate(x, y + 6); c.scale(1, .22); c.arc(0, 0, (40 + 260 * q) * s, 0, 7); c.restore(); c.set_source_rgba(*col, .7 * (1 - q)); c.set_line_width(5 * s); c.stroke()


def mist(c, x, y, w, h, t, a=.35, seed=4):
    r = random.Random(seed)
    for k in range(18):
        mx = x + (r.uniform(-w / 2, w / 2) + t * 25 * (1 if k % 2 else -1)) % w - w / 2; my = y + r.uniform(-h / 2, h / 2) + 10 * math.sin(t + k)
        g = cairo.RadialGradient(mx, my, 0, mx, my, r.uniform(90, 200)); g.add_color_stop_rgba(0, .92, .94, .97, a * r.uniform(.5, 1)); g.add_color_stop_rgba(1, .92, .94, .97, 0)
        c.new_path(); c.arc(mx, my, 200, 0, 7); c.set_source(g); c.fill()


def jets(c, pts, t, power=1., seed=2):
    """water bursting out of crack points: arcing streams + droplets + spray"""
    r = random.Random(seed)
    for k, (x, y) in enumerate(pts):
        L = (90 + 70 * (k % 3)) * power
        for j in range(4):
            wob = 6 * math.sin(t * 14 + j * 2 + k); c.new_path(); c.move_to(x, y)
            c.curve_to(x + L * .5, y - 10 + wob, x + L * .9, y + L * .3, x + L * 1.1, y + L * .9 + wob)
            c.set_source_rgba(.82, .9, .96, .55 - j * .1); c.set_line_width((10 - j * 2) * power); c.stroke()
        for j in range(10):
            ph = (j * .1 + t * 1.7 + k * .3) % 1; px = x + L * 1.2 * ph; py = y + L * 1.1 * ph * ph - 10
            _blob(c, px + r.uniform(-8, 8), py, r.uniform(2.5, 6) * power, (.95, .97, 1), .8 * (1 - ph))


def concrete_chunks(c, cx, cy, t, t0, n=14, seed=9):
    """concrete pieces blasted out of the dam at t0, arcing down"""
    u = t - t0
    if u < 0: return
    r = random.Random(seed)
    for k in range(n):
        a = r.uniform(-2.6, -.5); sp = r.uniform(200, 600); px = cx + math.cos(a) * sp * u; py = cy + math.sin(a) * sp * u + 380 * u * u
        sz = r.uniform(14, 46); c.save(); c.translate(px, py); c.rotate(u * r.uniform(-6, 6))
        c.new_path(); c.move_to(-sz, -sz * .6); c.line_to(sz * .8, -sz * .8); c.line_to(sz, sz * .5); c.line_to(-sz * .4, sz * .8); c.close_path(); fill(c, C("8a9098")); line(c, [(-sz, -sz * .6), (sz * .8, -sz * .8)], C("b8bec6"), 3)
        c.restore()



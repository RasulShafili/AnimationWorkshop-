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

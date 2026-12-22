"""Shot recipes: each draws one whole shot from very few pictures. All sizes are stage px; everything can be overridden.
    from ka_recipes import *
    @KS.shot("ben_talks")
    def _(k): dialogue(k, "ben_talk", "bg_street", who="BEN", mood="day")
The number in brackets = pictures the shot needs besides its plate."""
import math

import ka_act as T
import ka_fx as X
from ka_engine import H, W, clamp, ease, out_back, span


def _live(k, plate, live, depth="flat", **a):
    k.plate(plate, depth=depth, live=live, **a)


def _air(k, air):
    """air = "embers", "dust", "rain", "snow", "petals", several with commas."""
    for a in (air or "").split(","):
        if a:
            getattr(X, a)(k)


def dialogue(k, face, plate, who=None, side=1, h=1130, y=None, mood="neutral", live=None, air="dust", light=None, blur=3., over=1.16,
             listener=None, **put):
    """[1 + eyes 2 + mouths 0-3] One person speaks, waist or chest up. side: 1 right of the middle (bubble left), -1 left.
    listener = a back or shoulder picture in the near corner (over the shoulder)."""
    k.cam(1.03 + .05 * k.q, hand=4, over=over)
    _live(k, plate, live, blur=blur)
    k.put(face, W / 2 + side * 190, y or 1190, h, **{**dict(who=who, blink=True, talk=True, sway=True, breathe=5, light=light), **put})
    if listener:
        k.put(listener, W / 2 - side * 640, 1500, 1500, d=1.7, blur=6, tint=(.45, .43, .5), who="_l")
        k.heads.pop("_l")
    _air(k, air)
    k.grade(mood)


def reaction(k, face, plate, eyes=None, mouth=None, who=None, hit=.12, h=1080, x=960, y=1180, mood="neutral", live=None, lines=True,
             tint=(.75, .75, .82), over=1.2, **put):
    """[1-2] The big face: the camera jumps in at `hit`, the head pops, focus lines. Use after the line that hurts."""
    e = out_back(span(k.t, hit, hit + .22))
    k.cam(1.02 + .10 * e + .03 * k.q, shake=T.shake(k.t, hit, 14, .3), over=over)
    _live(k, plate, live, blur=5, tint=tint)
    sx, sy = T.squash(k.t, hit, .09)
    k.put(face, x, y, h * (.93 + .07 * e), sx=sx, sy=sy, eyes=eyes if k.t >= hit else None, mouth=mouth if k.t >= hit else None,
          **{**dict(who=who, sway=True, breathe=3), **put})
    if lines and k.t >= hit:
        X.speed(k, x, y - h * .62, 1 - .75 * span(k.t, hit + .1, hit + .8), inner=.66)
    k.grade(mood)


def walk_away(k, pics, plate, who=None, h=(640, 560), y=(1000, 930), x=960, mood="neutral", live=None, depth="ground:.56:1.5", air="dust", **put):
    """[2-4] Seen from behind, into the picture: he gets smaller and higher with every step, never slides."""
    k.cam(1.02 + .07 * k.q, over=1.16, dmax=1.5)
    _live(k, plate, live, depth)
    hh = h[0] + (h[1] - h[0]) * k.q
    g = T.gait(k.d, pics, hh, "walk")
    k.put(g["pic"], x, y[0] + (y[1] - y[0]) * k.q + g["dy"], hh, **{**dict(who=who, shadow=dict(len=-.25), sway=None), **put})
    _air(k, air)
    k.grade(mood)


def walk_across(k, pics, plate, who=None, h=560, y=985, x0=None, way=1, kind="walk", faces=1, mood="neutral", live=None, follow=True,
                depth="ground:.6:1.4", air="dust", **put):
    """[2-4] Side view. The body covers exactly the ground its steps cover. follow: the camera goes with it.
    way: 1 to the right, -1 to the left; faces = which way the picture looks."""
    g = T.gait(k.t, pics, h, kind)
    x = (x0 if x0 is not None else W / 2 - way * 420) + way * g["dist"]
    k.cam(1.12, x=clamp((x - W / 2) * (.85 if follow else 0), -280, 280), over=1.45 if follow else 1.16, dmax=1.4)
    _live(k, plate, live, depth)
    p = T.gait(k.d, pics, h, kind)
    k.put(p["pic"], x, y + p["dy"], h, flip=way != faces, **{**dict(who=who, shadow=True, d=1.4), **put})
    if kind == "run":
        X.puff(k, x - way * h * .15, y, k.d - (1 - p["land"]) * .1, size=h * .10, way=-way, dur=.3, d=1.4)
        X.streaks(k, 180 if way > 0 else 0, .7, free=(y - h, y - h * .6))
    _air(k, air)
    k.grade(mood)


def run_at_us(k, pics, plate, h=(430, 760), y=(960, 1180), x=960, back=2, mood="neutral", live=None, depth="ground:.56:1.5", air="embers", **put):
    """[2] A group (or one person) runs towards the camera; the same pictures, small and hazy, fill the field behind."""
    k.cam(1.02 + .08 * k.q, shake=3, over=1.16, dmax=1.5)
    _live(k, plate, live, depth)
    crowd(k, pics, rows=1, n=back, y=(800, 820), h=(215, 240), who=None)
    hh = h[0] + (h[1] - h[0]) * k.q ** 1.3
    g = T.gait(k.d, pics, hh, "run")
    k.put(g["pic"], x, y[0] + (y[1] - y[0]) * k.q ** 1.3 + g["dy"], hh, shadow=dict(len=-.18), **put)
    _air(k, air)
    k.grade(mood)


def crowd(k, pics, rows=3, n=3, y=(790, 1010), h=(200, 420), haze=((40, 36, 60), .45), gait="run", seed=0, who=None, span_=2100, d=None):
    """[2 for a whole crowd] Rows of the same group picture, mirrored, shifted in phase, hazier and smaller at the back.
    Draws only the people: call it between plate() and grade()."""
    r = X.rand(seed, rows, n).random((rows, n, 3))
    for j in range(rows):
        f = j / max(1, rows - 1) if rows > 1 else 0
        for i in range(n):
            hh = (h[0] + (h[1] - h[0]) * f) * (.94 + .12 * r[j][i][0])
            g = T.gait(k.d, pics, hh, gait, phase=2 * r[j][i][1])
            x = W / 2 + span_ * ((i + .5 + .3 * (r[j][i][2] - .5)) / n - .5) + (j % 2) * span_ / n / 2
            tone = .86 + .14 * ((i * 7 + j * 3) % 5) / 4
            k.put(g["pic"], x, y[0] + (y[1] - y[0]) * f + g["dy"], hh, flip=(i + j) % 2 == 1, haze=(haze[0], haze[1] * (1 - f)), tint=(tone,) * 3,
                  shadow=dict(len=-.18, a=.4), who="_c", d=d)
    k.heads.pop("_c", None)


def fly(k, pic, plate, who=None, x=(-300, 1010), y=520, h=760, trail=(255, 90, 170), way=1, faces=1, enter=.7, mood="night", live=None,
        air="embers", mouth=None, **put):
    """[1] Flies in with a light trail, then hovers; cape and hair do the rest (sway zones)."""
    pos = lambda t: (x[0] + (x[1] - x[0]) * ease(t / enter) + 40 * t / k.dur, y + 18 * math.sin(t * 2.6))
    k.cam(1.05 + .05 * k.q, x=-70 + 140 * k.q, over=1.24)
    _live(k, plate, live)
    px, py = pos(k.t)
    for i in range(14):
        k.glow(px - way * (190 + i * 55), py + 50 + 12 * math.sin(k.g * 5 - i * .6), 56 - i * 2.6, trail, .5 * (1 - i / 14))
    k.put(pic, px, py, h, anchor="mid", rot=.03 * math.sin(k.d * 2), flip=way != faces, smear=T.moved(pos, k.d) if k.t < enter else None, mouth=mouth,
          **{**dict(who=who, sway=True, wind=1.3, talk=True), **put})
    X.streaks(k, 180 if way > 0 else 0, .8 * (1 - .6 * ease(k.t / enter)), free=(py - h * .5, py - h * .1))
    _air(k, air)
    k.grade(mood)


def fall(k, pic, plate, who=None, x=940, y0=420, h=760, mood="night", live=None, air="embers", **put):
    """[1] Loses the power: hangs for a moment, then drops, turning; the plate rushes up."""
    u = max(0, k.t - .22)
    k.cam(1.08, y=clamp(-60 + 190 * u, -80, 90), roll=.05 * u, over=1.3)
    _live(k, plate, live)
    pos = lambda t: (x, y0 + 60 * max(0, t - .22) + 260 * max(0, t - .22) ** 2)
    X.streaks(k, -90, min(1, 1.6 * u), n=44)
    k.put(pic, *pos(k.t), h, anchor="mid", rot=.24 * u, smear=T.moved(pos, k.d), **{**dict(who=who, sway=True, wind=1.8), **put})
    _air(k, air)
    k.grade(mood)


def fight(k, a, b, plate, hit=.55, ground=1010, ha=700, hb=700, point=(1130, 560), way=1, faces=(1, 1), hurt=None, mood="danger", live=None,
          power=(255, 236, 150), depth="ground:.6:1.4", who=(None, None)):
    """[2-3] a winds up, shoots across, hits b at `hit`: hit stop, impact frame, star, sparks, shake; b flies off stretched.
    hurt = b's picture after the hit. way: 1 = a attacks to the right."""
    kt = T.hit_stop(k.d, hit, .10)
    k.cam(1.05 + .10 * ease(span(k.t, hit, hit + .12)), x=way * 60 * span(k.t, 0, hit), shake=T.shake(k.t, hit, 34), over=1.24, dmax=1.4)
    _live(k, plate, live, depth)
    start = point[0] - way * 860

    def pa(t):
        q = T.anticipate(t, hit - .42, .42) if t < hit else 1 + .10 * ease((t - hit) / .5)
        return start + (point[0] - way * 330 - start) * q, ground - ha * .5

    def pb(t):
        u = max(0, t - hit)
        return point[0] + way * (250 + 1250 * u), ground - hb * .52 - 520 * u + 900 * u * u
    after = k.d >= hit
    X.streaks(k, 180 if way > 0 else 0, .9 if hit - .2 < k.t < hit + .3 else 0)
    v = T.moved(pb, kt)
    sx, sy = T.stretch(*v) if after else (1, 1)
    k.put(hurt if hurt and after else b, *pb(kt), hb, anchor="mid", flip=faces[1] == way, rot=way * .9 * max(0, kt - hit), sx=sx, sy=sy, smear=v,
          sway=True, who=who[1] or "b")
    va = T.moved(pa, kt)
    sx, sy = T.stretch(*va)
    k.put(a, *pa(kt), ha, anchor="mid", flip=faces[0] != way, sx=sx, sy=sy, smear=va, sway=True, who=who[0] or "a")
    X.burst(k, *point, hit, 380, power)
    X.shockwave(k, *point, hit, 1000)
    X.sparks(k, *point, hit, 34, 1300, power)
    X.impact(k, hit, 4)
    k.grade(mood)


def reveal(k, plate, start=(0, 0, 1.9), mood="neutral", live=None, depth="flat", air="dust", rows=None, sign=(960, 470, 1240, 560), at=.55, rays=None, front=None):
    """[0] Starts close on a detail (x, y from the middle, zoom), pulls back to the whole place. rows = text that lights up on a
    board (sign = x, y, w, h). front = a near, dark, blurred picture at the frame edge for depth."""
    e = ease(k.t / (k.dur * .75))
    k.cam(start[2] + (1.0 - start[2]) * e, x=start[0] * (1 - e), y=start[1] * (1 - e), over=1.08)
    _live(k, plate, live, depth)
    if rows:
        on = 0 if k.t < at else 1 if k.t > at + .4 or int(k.t * 15) % 3 else .15
        if on:
            k.glow(sign[0], sign[1], sign[2] * .55, (0, 120, 150), .22 * on)
            X.sign(k, rows, sign[0], sign[1], box=sign[2:], on=on)
    if rays:
        X.rays(k, *rays)
    if front:
        k.put(front, 330, 1420, 1100, d=1.8, blur=7, tint=(.18, .17, .24), who="_f")
        k.heads.pop("_f")
    _air(k, air)
    k.grade(mood)


def step(k, up, down, plate, hit=.45, x=960, y=1010, h=1130, mood="fire", live="fire", ring=(255, 190, 90)):
    """[2] Insert: a foot comes down; ring, dust and shake at the hit (a power, or a decision)."""
    on = k.t >= hit
    k.cam(1.03 + .05 * k.q, shake=T.shake(k.t, hit, 22), over=1.16)
    _live(k, plate, live)
    if on and ring:
        X.ring(k, x, y - 40, 90 + 760 * ease((k.t - hit) / .3), col=ring)
    k.put(down if on else up, x, y - (0 if on else 46 * (1 - ease(k.t / hit))), h, ref=up, shadow=dict(len=-.1))
    X.puff(k, x, y - 6, hit, 130, n=22)
    if on and ring:
        X.speed(k, x, y, 1 - (k.t - hit) / .35, inner=.7)
    k.grade(mood)

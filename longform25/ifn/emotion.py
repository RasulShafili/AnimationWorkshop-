"""Emotion transitions + hand props for the IFNation rig (engine sprint step 4, 2026-12-10).

EMOTIONS never snap. Use `arc(t, [(t0, emo), (t1, emo2), ...])` → face params for time t:
- every change gets a cover blink (eyes shut .12 s centred on the switch) + a small head beat,
- `take=True` on an entry (or emo in TAKES) adds a cartoon take: .10 s squash down, .15 s pop up, eyes wide,
- crying/laughing entries add their own loops (shaking shoulders / bounce).
Merge the result into an acting pose: A.merge(A.slump(1), E.arc(t, keys)).

PROPS in hands: draw the character, take r = draw_char(...), then `held(c, ch, r, "r", "hammer", Hs, angle)`.
The prop is drawn at the hand, then the mitten is redrawn on top so the hand grips it.
Props: hammer, cash (fan of bills), bill, coin, cup, necklace (dangling), notice (paper), jar (coin jar), bell,
calculator, phone_flat. All sizes are in units of the holder's height Hs (real scale for a kid of 329 px).
"""
import math
import random
import ifnlib as I
from ifnlib import C, rrect, fill_line, ell, clamp

TAKES = {"shock", "scared"}
LOOPS = {"cry": (3.6, "shake"), "laughcry": (4.2, "bounce"), "laugh": (4.2, "bounce")}


def _bump(u, w):
    """0→1→0 bump of half-width w centred on u=0."""
    return clamp(1 - abs(u) / w) if w > 0 else 0.


def arc(t, keys, Hs=None):
    """keys: list of (time, emo) or (time, emo, {extra face params}) sorted by time. Returns face params."""
    cur = keys[0]
    for k in keys:
        if t >= k[0]:
            cur = k
    emo = cur[1]
    p = {"emo": emo}
    if len(cur) > 2:
        p.update(cur[2])
    blink = 0.
    for k in keys[1:]:
        u = t - k[0]
        blink = max(blink, _bump(u, .06) if abs(u) < .06 else 0.)
        if 0 <= u < .35:                                  # head beat after any change
            p["head_x"] = p.get("head_x", 0.) + .012 * math.sin(u / .35 * math.pi)
            p["shrug"] = p.get("shrug", 0.) + .010 * math.sin(u / .35 * math.pi)
        if (k[1] in TAKES or (len(k) > 2 and k[2].get("take"))) and 0 <= u < .25:
            if u < .10:
                p["root_y"] = p.get("root_y", 0.) + .035 * math.sin(u / .10 * math.pi / 2)
            else:
                p["root_y"] = p.get("root_y", 0.) + .035 * math.cos((u - .10) / .15 * math.pi / 2) - .02 * math.sin((u - .10) / .15 * math.pi)
    p.pop("take", None)
    if blink:
        p["blink"] = max(p.get("blink", 0.), blink)
    if emo in LOOPS:
        f, kind = LOOPS[emo]
        w = math.sin(math.tau * f * (t - cur[0]))
        if kind == "shake":
            p["shrug"] = p.get("shrug", 0.) + .006 * w
            p["head_x"] = p.get("head_x", 0.) + .003 * w
            p.setdefault("mouth", .55 + .3 * abs(w))
        else:
            p["bob"] = p.get("bob", 0.) - 3 * abs(w)
            p.setdefault("mouth", .6 + .4 * abs(w))
    return p


def blink_track(t, seed=0, every=3.4):
    """Natural idle blinks (call for anyone on screen; arc() adds change blinks on top)."""
    rnd = random.Random(seed)
    s = rnd.uniform(0, every)
    while s < t + 1:
        if abs(t - s) < .07:
            return _bump(t - s, .07)
        s += every * rnd.uniform(.6, 1.4)
    return 0.


# ------------------------------------------------------------------------------------------- props

def _ln(c, col, w):
    c.set_line_width(w); c.set_source_rgb(*C(col)); c.stroke()


def _fl(c, fill, line="2a2630", w=.006):
    fill_line(c, C(fill), w, C(line))


PROP_SCALE = 1.35   # cartoon readability over strict real size


def prop(c, kind, x, y, Hs, angle=0., seed=0, scale=PROP_SCALE):
    """Draw a prop whose grip point is at (x, y). angle rotates it (radians, 0 = upright/handle down)."""
    c.save(); c.translate(x, y); c.rotate(angle); c.scale(Hs * scale, Hs * scale)
    w = .006
    if kind == "hammer":
        rrect(c, -.011, -.20, .022, .23, .008); _fl(c, "a9764f")            # handle (grip near bottom)
        rrect(c, -.055, -.245, .11, .05, .012); _fl(c, "7b7a86")             # steel head
        rrect(c, .035, -.243, .025, .046, .006); _fl(c, "5f5e6a")
    elif kind in ("cash", "bill"):
        n = 5 if kind == "cash" else 1
        for i in range(n):
            a = (i - (n - 1) / 2) * .22
            c.save(); c.rotate(a)
            rrect(c, -.03, -.135, .06, .12, .006); _fl(c, "8fc98a", "3d6b45")
            ell(c, 0, -.075, .014, .02); _fl(c, "b9e2b1", "3d6b45", .003)
            c.restore()
    elif kind == "coin":
        ell(c, 0, -.02, .022, .022); _fl(c, "d48a4a", "7a4a22")
        ell(c, -.006, -.026, .007, .007); c.set_source_rgba(1, .9, .7, .7); c.fill()
    elif kind == "cup":
        c.move_to(-.033, -.10); c.line_to(.033, -.10); c.line_to(.025, .005); c.line_to(-.025, .005); c.close_path()
        _fl(c, "fff1c4", "8c7a5a")
        rrect(c, -.036, -.112, .072, .014, .004); _fl(c, "f2e2b0", "8c7a5a")
    elif kind == "necklace":
        c.move_to(-.02, 0); c.curve_to(-.05, .09, .05, .09, .02, 0); _ln(c, "e8c45a", .006)
        ell(c, 0, .085, .016, .022); _fl(c, "bfe9ff", "4f7d99")
        c.move_to(-.006, .075); c.line_to(.005, .07); c.set_source_rgba(1, 1, 1, .9); c.set_line_width(.003); c.stroke()
    elif kind == "notice":
        c.save(); c.rotate(-.1)
        rrect(c, -.05, -.13, .10, .13, .004); _fl(c, "fbf8f0", "8a8580")
        rrect(c, -.04, -.12, .08, .025, .003); _fl(c, "e3556a", "a23a4a", .003)
        for i in range(4):
            c.rectangle(-.038, -.08 + i * .018, .07 - .015 * (i % 2), .005); c.set_source_rgb(*C("b8b3ad")); c.fill()
        c.restore()
    elif kind == "jar":
        rrect(c, -.05, -.13, .10, .135, .02); _fl(c, "d8eef4", "6f8f99")
        rnd = random.Random(seed)
        for _ in range(16):
            ell(c, rnd.uniform(-.035, .035), rnd.uniform(-.05, -.005), .012, .006); _fl(c, "d48a4a", "7a4a22", .002)
        rrect(c, -.054, -.145, .108, .022, .006); _fl(c, "c9a227", "7a6420")
    elif kind == "bell":
        c.move_to(-.035, -.01); c.curve_to(-.035, -.09, .035, -.09, .035, -.01); c.close_path(); _fl(c, "e8c45a", "8a6d1c")
        ell(c, 0, -.075, .008, .008); _fl(c, "c79c2b", "8a6d1c", .003)
    elif kind == "calculator":
        rrect(c, -.04, -.11, .08, .11, .008); _fl(c, "3f4452")
        rrect(c, -.03, -.10, .06, .025, .003); _fl(c, "b9d8a0", "2a2630", .003)
        for i in range(3):
            for j in range(3):
                rrect(c, -.028 + i * .02, -.065 + j * .02, .015, .013, .003); _fl(c, "e7e3dc", "2a2630", .002)
    elif kind == "phone_flat":
        rrect(c, -.025, -.09, .05, .09, .008); _fl(c, "26262c")
        rrect(c, -.02, -.084, .04, .076, .005); _fl(c, "8fd0ff", "26262c", .002)
    c.restore()


def held(c, ch, r, side, kind, Hs, angle=0., seed=0, grip=True, scale=PROP_SCALE):
    """Prop in one hand of a drawn character (r = draw_char result). Redraws the mitten so it grips."""
    hx, hy = r["hands"][side]
    prop(c, kind, hx, hy, Hs, angle, seed, scale)
    I._mitten(c, ch, hx, hy, Hs, angle, grip)
    return hx, hy

"""Acting in time: blinks, lips from the voice, gaits, squash, hit stop. Pure functions of time (same in every process)."""
import math

from ka_engine import FPS, clamp, ease, rand

STEP = {"walk": .40, "run": .82, "sneak": .28}              # ground covered by one step, parts of the figure's height


# ------------------------------------------------------------------ blink
def blink(t, dur, seed=0):
    """0 open, 1 half, 2 closed. Every 2.2-4.4 s, 5 frames long; none in the first and last 10 frames of a shot; a shot
    longer than 2 s has at least one."""
    r = rand(seed, 77)
    at = .55 + 1.1 * r.random() if dur > 2 else dur * (.5 + .2 * r.random())
    while at < min(dur - .5, t + .01):
        n = round((t - at) * FPS)
        if at > .33 and 0 <= n < 5:
            return (1, 2, 2, 2, 1)[n]
        if r.random() < .18:                                 # now and then a double blink
            at += .27
        else:
            at += 2.2 + 2.2 * r.random()
    return 0


# ------------------------------------------------------------------ lips
def syllables(word):
    """Vowel sounds of a word → list of (part of the word, opening 1 half | 2 open | 3 round)."""
    w = "".join(c for c in word.lower() if c.isalpha())
    if len(w) > 3 and w.endswith("e") and w[-2] not in "aeiouy":
        w = w[:-1]
    out, prev = [], False
    for i, c in enumerate(w):
        v = c in "aeiouy" and not (c == "y" and i == 0)
        if v and not prev:
            two = w[i:i + 2]
            out.append(((i + .5) / len(w), 3 if c in "ou" and two not in ("ou", "ow") else 2 if c == "a" or two in ("ou", "ow", "ea", "ee") else 1))
        prev = v
    return out or [(.5, 1)]


def lips(t, words, env=None, t0=0.):
    """0 closed, 1 half, 2 open, 3 round, for film time t. words = [[start, end, word], …] of the line (out/words.json);
    env = loudness per frame from t0 (out/env.json): a silent moment closes the mouth, a loud one opens it wider."""
    t = int(t * FPS + 1e-4) // 2 * 2 / FPS                   # on twos
    for a, b, w in words or ():
        if a - .02 <= t < b:
            if w[:1].lower() in "mbp" and t < a + .06:
                return 0
            syl = syllables(w)
            q = (t - a) / max(.05, b - a)
            c, shape = min(syl, key=lambda s: abs(s[0] - q))
            half = .5 / max(1, len(syl))
            x = abs(q - c) / half
            m = shape if x < .72 or b - a < .16 else (1 if x < 1.05 else 0)
            if env:
                e = env[min(len(env) - 1, max(0, round((t - t0) * FPS)))]
                if e < .10:
                    return 0
                if e > .62 and m == 1:
                    m = 2
                if e < .26 and m == 2:
                    m = 1
            return m
    return 0


# ------------------------------------------------------------------ gaits
def gait(t, pics, h, kind="run", rate=None, phase=0.):
    """One step per picture change (2 pictures = both halves of the cycle; 4 = a, pass, c, pass).
    → dict(pic, dy: lift of the body in px, dist: ground covered in px, land: 0..1 right after a foot came down).
    A figure that walks across must move by `dist` (or the plate under it): never slide it by another number."""
    rate = rate or {"walk": 1.9, "run": 3.4, "sneak": 1.3}[kind]                   # steps per second
    per = 1 if len(pics) < 4 else len(pics) // 2
    s = t * rate + phase
    pic = pics[int(s * per) % len(pics)]
    f = s % 1
    lift = {"walk": .012, "run": .045, "sneak": .008}[kind] * h
    f2 = int(f * FPS / rate / 2) * 2 * rate / FPS                                  # the lift changes on twos too
    return dict(pic=pic, dy=-lift * abs(math.sin(math.pi * f2)), dist=t * rate * STEP[kind] * h, land=max(0., 1 - f * 4), step=int(s))


# ------------------------------------------------------------------ squash, hits
def squash(t, hit, amt=.16, dur=.34):
    """(sx, sy) after something lands or is hit at `hit`: flat for two drawings, stretched, settled."""
    u = (int(t * FPS) // 2 * 2 / FPS - hit) / dur
    if not 0 <= u < 1:
        return 1., 1.
    k = amt * math.exp(-3.4 * u) * math.cos(9.5 * u)
    return 1 + k * .8, 1 - k


def stretch(vx, vy, k=.0045, top=.35):
    """(sx, sy) of a fast body moving vx, vy px per drawing."""
    v = min(top, k * math.hypot(vx, vy))
    return (1 + v, 1 - v * .6) if abs(vx) > abs(vy) else (1 - v * .6, 1 + v)


def hit_stop(t, hit, hold=.10):
    """Shot time with a freeze of `hold` seconds at the hit: use the result for the poses, the real t for sparks and shake."""
    return t if t < hit else hit if t < hit + hold else t - hold


def shake(t, hit, px=26, dur=.38):
    """Shake for K.cam(shake=…): full at the hit, gone after dur."""
    return px * max(0., 1 - (t - hit) / dur) ** 2 if t >= hit else 0.


def moved(pos, t, on=2):
    """Way since the last drawing: smear=moved(lambda t: (x(t), y(t)), k.d)."""
    a, b = pos(t), pos(max(0., t - on / FPS))
    return a[0] - b[0], a[1] - b[1]


def arc(t, dur, a, b, top):
    """Point of a jump or throw from a to b that rises `top` px above the straight line."""
    q = clamp(t / dur)
    return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q - 4 * top * q * (1 - q)


def anticipate(t, t0, dur, back=.12):
    """0..1 move that first pulls back by `back`, then shoots past and settles."""
    q = clamp((t - t0) / dur)
    if q < .28:
        return -back * ease(q / .28)
    q = (q - .28) / .72
    return -back + (1 + back) * (1 - (1 - q) ** 3 * (1 - q * 1.2))

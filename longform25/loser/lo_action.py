"""loser ACTION GRAMMAR (pattern copied from learnall la_action, loC1 2026-12-20): anticipation → strike → IMPACT
(1 white flash frame + radial speed lines + burst + 8-frame shake) → hold. Big hits get a slow-motion window.
Every LOSS = THUMP (lo_fx.thump rings from Ben's chest + thump_cam bump + props rattle).

Shot modules fill these at import (HITS.update({...}) etc.) — each chapter module owns its own action names:
  HITS[action]   = [(fraction of the shot, power 0..1, kind)]  kind dust|spray|spark|glass|fruit|debris|none
  SLOWMO[action] = (fraction of the hit, seconds before/after, factor)  — painters read k.su (remapped time)
  THUMPS[action] = [fraction of the shot, ...]                        — the heartbeat thump(s) in that shot
  (any fraction may be NEGATIVE = -seconds from the shot start, for cuts that start on a word cue)
Pure data + math: no cairo import (audio_cfg may import this)."""
import math

FPS = 30
SHAKE_FRAMES = 8

HITS = {}
SLOWMO = {}
THUMPS = {}


def _at(f, dur):
    """fraction of the shot, or (negative) -seconds from the shot start (loC1: cuts start on a word cue)."""
    return f * dur if f >= 0 else -f


def hits(action, dur):
    return [(_at(f, dur), pw, kind) for f, pw, kind in HITS.get(action, [])]


def thumps(action, dur):
    return [_at(f, dur) for f in THUMPS.get(action, [])]


def slowmo(action, u, dur):
    if action not in SLOWMO:
        return u
    f, w, k = SLOWMO[action]
    a, b = _at(f, dur) - w, _at(f, dur) + w
    if u <= a:
        return u
    if u <= b:
        return a + (u - a) * k
    return a + (b - a) * k + (u - b)


def shake(action, u, dur, amp=16.):
    dx = dy = 0.
    for uh, pw, _ in hits(action, dur):
        age = u - uh
        if 0 <= age < SHAKE_FRAMES / FPS:
            f = age * FPS
            e = (1 - f / SHAKE_FRAMES) ** 2 * amp * (.4 + pw)
            dx += e * math.sin(f * 2.9 + uh * 7)
            dy += e * math.cos(f * 3.7 + uh * 5)
    return dx, dy


def audio_cues(action, frac_shift=.035):
    """whoosh before each hit, the hit, a stomp for big ones; a 'thump' (low heartbeat) for every loss."""
    out = []
    for f, pw, kind in HITS.get(action, []):
        out.append(("whoosh", max(0., f - frac_shift), .35))
        out.append(("hit" if kind != "spray" else "splash", f, .5))
        if pw >= .8:
            out.append(("stomp", f, .8))
    for f in THUMPS.get(action, []):
        out.append(("thump", f, .9))
    return out

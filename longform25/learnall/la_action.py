"""learnall ACTION GRAMMAR (copied pattern from ninjavalley nv_action, laC 2026-12-19): anticipation → strike →
Owner 2026-12-18: more training + action with kung-fu-movie energy (our own look). Grammar per hit:
anticipation pose → fast strike (2–4 frames) → IMPACT FRAME (1 white flash frame + radial speed lines +
dust/petal burst + 8-frame camera shake) → hold. Big hits get a slow-motion window around the impact.

HITS[action] = [(fraction of the shot, power 0..1, burst kind), …]
  power ≥ .8 = big hit (bigger shake, stronger flash, low boom in the audio).
  kind: petal | dust | spray | snow | spark | none   (the world-space burst drawn by the painter)
Painters read the hit times from here (KT.hit_u / KT.impact), shots.move applies the shake, shots.overlay draws the
screen flash + speed lines, audio_cfg turns every hit into whoosh (just before) + hit (+ stomp for big ones).
Pure data: no cairo import (audio_cfg imports this)."""
import math

FPS = 30
SHAKE_FRAMES = 8

HITS = {             # action → [(fraction of the shot, power 0..1, kind)], kind dust|spray|spark|glass|fruit|debris|none
    "omar_kick": [(.45, .4, "dust"), (.68, .6, "none")],
    "catch_boy": [(.24, .6, "dust")],
    "kyle_can": [(.45, .35, "none")],
    "pond_splash": [(.15, .6, "none")],
    "bolt_mast": [(.22, 1.0, "spark")],
    "spark_lines": [(.12, .6, "spark"), (.55, .8, "spark")],
    "van_slide": [(.62, 1.0, "fruit")],
    "show_off_fist": [(.35, .4, "spark")],
    "beam_breaks": [(.3, .9, "debris")],
    "overload_shatter": [(.26, 1.0, "glass")],
    "bus_slides": [(.7, .8, "spark")],
    "hold_bus": [(.06, .6, "dust")],
}
# slow-motion windows: action → (fraction of the hit, seconds of real time before/after that play slowed, factor)
SLOWMO = {}          # action → (fraction of the hit, seconds before/after, factor)


def hits(action, dur):
    """[(u_hit seconds, power, kind)] for a shot of `dur` seconds."""
    return [(f * dur, pw, kind) for f, pw, kind in HITS.get(action, [])]


def slowmo(action, u, dur):
    """Remapped move time for a shot with a slow-motion window: real time before the window, slowed inside it,
    real speed after (continuous). Without a window → u."""
    if action not in SLOWMO:
        return u
    f, w, k = SLOWMO[action]
    a, b = f * dur - w, f * dur + w
    if u <= a:
        return u
    if u <= b:
        return a + (u - a) * k
    return a + (b - a) * k + (u - b)


def shake(action, u, dur, amp=16.):
    """(dx, dy) camera offset in screen px: 8-frame decaying shake after every hit (power-scaled)."""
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
    """whoosh just before each hit, the hit itself, a low stomp/boom for big hits, splash/snow/dust flavour."""
    out = []
    for f, pw, kind in HITS.get(action, []):
        out.append(("whoosh", max(0., f - frac_shift), .35))
        out.append(("hit" if kind != "spray" else "splash", f, .5))
        if pw >= .8:
            out.append(("stomp", f, .8))
    return out

"""v2 C3 ACTION PASS — action grammar data shared by the picture (nv_kit / shots) and the sound (audio_cfg).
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

HITS = {
    # c03 valley training (fractions measured on the v2 timeline, tools_c/shotdur.py)
    "petal_catch": [(.22, .35, "petal")],
    "bamboo_jump": [(.27, .35, "dust"), (.58, .45, "dust")],
    "spar_morning": [(.07, .5, "petal"), (.20, .6, "spray"), (.39, .5, "petal"), (.52, .6, "spray"),
                     (.72, .5, "petal"), (.85, .7, "spray")],
    "spar_splash": [(.30, .8, "petal"), (.72, .7, "spray")],
    "spar_tally": [(.10, .35, "petal"), (.31, .45, "spray"), (.62, .35, "petal"), (.83, .45, "spray")],
    "boulder_steps": [(.265, .55, "dust"), (.51, .55, "dust"), (.75, .6, "dust")],
    "boulder_bigger": [(.45, .75, "dust")],
    "boulder_two": [(.62, .95, "dust")],
    "staff_fight": [(.18, .55, "spark"), (.40, .55, "spark"), (.62, .6, "spark"), (.84, .65, "spark")],
    "the_block": [(.42, 1.0, "spark")],
    "jun_smiles_sweep": [(.40, .7, "petal"), (.70, .7, "spray")],
    "waterfall_split": [(.40, 1.0, "spray")],
    "water_run": [(.15, .3, "spray"), (.45, .3, "spray"), (.75, .3, "spray")],
    "boulder_lift": [(.55, .6, "snow")],
    "hair_cut": [(.45, .5, "petal")],
    # c04 / c05 / c07 town (set by the painters' move timing)
    "truck_stop": [(.40, 1.0, "dust")],
    "asphalt_crack": [(.12, .45, "dust")],
    "catch_person": [(.47, .6, "dust")],                 # c04_n9_03 1.6 s, catch at u .75
    "block_and_fall": [(.15, .9, "spark")],              # c05_n5_02 4.1 s, forearm meets Leo's wrist at u .62
    "lantern_hop": [(.60, .3, "none")],                  # c07_n8_01: a landing on a lantern top (slow-mo window)
    "cart_stop": [(.32, .8, "dust")],                    # c07_n8_02: hands meet the cart
    # c06 mountain montage
    "ice_punch": [(.50, 1.0, "snow")],
    "peak_run": [(.80, .8, "snow")],
    "storm_fight": [(.25, .6, "snow"), (.52, .7, "snow"), (.80, .85, "snow")],
}

# slow-motion windows: action → (fraction of the hit, seconds of real time before/after that play slowed, factor)
SLOWMO = {"waterfall_split": (.40, .45, .30), "truck_stop": (.40, .50, .30), "the_block": (.42, .45, .28),
          "spar_splash": (.30, .35, .35), "ice_punch": (.50, .40, .30), "block_and_fall": (.15, .30, .30),
          "lantern_hop": (.60, .12, .35)}                 # centred on a foot CONTACT, not mid-air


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

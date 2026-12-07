#!/usr/bin/env python3
"""timecoin: voice + place beds from each shot's set, SFX cued from script words, quiet ORIGINAL plucked score + Max's 'violin' aura theme, −14 LUFS → out/audio.wav"""
import sys, os, json, numpy as np
D = "/home/rasul/Desktop/Animations/longform25/timecoin"
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform/ai-takeover/tools"); sys.path.insert(0, D)
from audio_lib import Mix, SR, hz, lp, bp, hp
import core
from core import F as _F
from shlib import tw_, wi
core.load_shots()
G = json.load(open(f"{D}/out/global.json")); TOTAL = G["total"]; LN = {l["id"]: l for l in G["lines"]}
m = Mix(int(TOTAL * 30) + 60, seed=17); N = m.N; t = m.t
for l in G["lines"]:
    if os.path.exists(f"{D}/vo16/{l['id']}.wav"): m.voice(f"{D}/vo16/{l['id']}.wav", l["t0"] * 30, 1.0)
W = lambda lid, word, n=1, d=0.0: tw_(lid, word, n) + d
A = lambda lid, d=0.0: LN[lid]["t0"] + d
B = lambda lid, d=0.0: LN[lid]["t1"] + d
rr = np.random.default_rng(5); nz = lambda: m.noise(N)
# ---------------------------------------------------------------- which set each shot uses → ambience beds
_orig = _F.set; _seen = {}
def _rec(self, name, *a, **k): _seen["n"] = name; return _orig(self, name, *a, **k)
_F.set = _rec
SH = []
for k, (st, fn, nm) in enumerate(core.SHOTS):
    en = core.SHOTS[k + 1][0] if k + 1 < len(core.SHOTS) else TOTAL; _seen["n"] = "dark"
    try: fn(_F(st + .01, st, en))
    except Exception as e: print("shot", nm, e)
    SH.append((st, en, _seen["n"]))
_F.set = _orig
KIND = {"bedroom": "room", "bedroom_night": "night", "bathroom": "room", "kitchen": "room", "street": "out", "school_gate": "out", "field": "out",
        "hallway": "hall", "classroom": "hall", "cafeteria": "hall", "gym": "crowd", "stage": "crowd", "dark": None,
        "lab": "hall", "lab_dark": "hall", "museum_old": "hall", "museum_2026": "hall", "office": "room", "elevator": "room", "hideout": "night", "ruins_dark": "night",
        "attic": "night", "home26": "room", "home26_new": "room", "town96": "out", "class96": "hall", "quarry": "out", "quarry_low": "out", "watertower": "out", "river": "out",
        "skatehill": "out", "deadmans": "out", "radio": "room", "radio_night": "room", "tunnel": None, "dam_inside": None, "mayor_office": "room", "garage": "room",
        "town_night": None, "town_night_lit": None, "hill_night": None, "dam_night": None, "valley_lake": "out",
        "hill_road": None, "street_rain": None, "busstop_storm": None, "batting_cage": "night", "city_street": "out", "tv_studio": "room", "esports": "crowd",
        "park": "crowd", "park_queue": "crowd", "subway": "hall", "bridge": "crowd", "gym_empty": "hall", "village": "out", "noodle_shop": "room", "desert": "out",
        "india_street": "out", "airport": "hall", "sky_high": "out", "booth": "room", "living_room": "room", "kitchen_night": "room", "hospital": "room", "hill_city": "out", "reptile_house": "hall", "gym_class": "hall", "old_town": "out", "sea_day": "out", "harbor": "out",
        "factory_in": "hall", "crane_lab": "hall", "museum": "hall", "plaza": "crowd", "bank": "hall", "control_room": "room", "basement": "room", "contest_hall": "crowd", "vance_lab": "room", "tower_stage": "crowd", "tower_ext": "night", "broadcast": "room", "mirror_bath": "room", "car_night": "night", "stadium_dark": "crowd", "stadium_lit": "crowd", "city_dark": None, "city_lit": "night", "forest_edge": "out", "forest": "out", "forest_fire": None, "camp_lake": "night", "street_night": "night", "corner_shop": "room", "grandma_flat": "room", "bank_lobby": "hall", "vault": "hall", "tower_roof": None, "tower_dusk": None, "june_room": "night", "school_front": "out", "dust_street": "out", "limo_street": "out", "nursery": "room", "playground": "out"}
def curve(kind):
    tt, v = [0.0], [0.0]
    for a, b, s in SH:
        on = 1.0 if KIND.get(s) == kind else 0.0; tt += [a + .02, b - .02]; v += [on, on]
    return np.interp(t, tt, v)
out = lambda: bp(nz(), 120, 1100) * .5 + bp(nz(), 2500, 7000) * .1
m.bed(out(), curve("out"), .026, .25, out()); room = lambda: lp(nz(), 380); m.bed(room(), curve("room"), .02, .25, room())
night = lambda: lp(nz(), 300); m.bed(night(), curve("night"), .018, .25, night())
hall = lambda: bp(nz(), 200, 1500) * (.75 + .25 * np.sin(2 * np.pi * .4 * t)); m.bed(hall(), curve("hall"), .016, .3, hall())
crowdb = lambda: bp(nz(), 250, 2000) * (.8 + .2 * np.sin(2 * np.pi * .7 * t)); m.bed(crowdb(), curve("crowd"), .022, .3, crowdb())
eo, en_ = curve("out"), curve("night")
for k in range(int(TOTAL * 1.2)):                              # birds outside, crickets at night
    q = rr.random() * TOTAL; i = min(N - 1, int(q * SR))
    if rr.random() < eo[i] * .5: m.chime(q, 93 + rr.integers(0, 8), .007 + .005 * rr.random())
    if rr.random() < en_[i] * .8: n = int(.12 * SR); s = np.arange(n) / SR; m.place(q, np.sin(2 * np.pi * 4300 * s) * (np.sin(2 * np.pi * 40 * s) > 0) * np.exp(-s * 12), .006, rr.random() - .5, .2)
# ---------------------------------------------------------------- atoms
def pop(t0, g_=.2, up=True):
    n = int(.25 * SR); s = np.arange(n) / SR; f0 = 900 if up else 500; m.place(t0, np.sin(2 * np.pi * np.cumsum(f0 + (1200 if up else -300) * s / .25) / SR) * np.exp(-s * 18) * .8, g_, 0, .4)
def swish(t0, g_=.07, d=.7): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 400, 2600) * np.sin(np.pi * s / d) ** 1.5, g_, 0, .3)
def boing(t0, g_=.14): n = int(.7 * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(150 + 90 * np.sin(2 * np.pi * 9 * s) * np.exp(-s * 4)) / SR) * np.exp(-s * 4), g_, 0, .2)
def click(t0, g_=.13): n = int(.05 * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 1500, 6000) * np.exp(-s * 120), g_)
def rumble(a, b, g_=.2, lo=25, hi_=140, up=.6):
    n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), lo, hi_) * np.minimum(1, s / up) * np.minimum(1, (b - a - s) / .5), g_, 0, .2)
def crunch(t0, g_=.25): n = int(.5 * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 200, 2500) * np.exp(-s * 9) * (1 + np.sin(2 * np.pi * 40 * s)), g_, 0, .3); m.thump(t0, g_)
def leaves(t0, g_=.12, d=1.2): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 1500, 7000) * np.exp(-s * 3) * (.6 + .4 * np.sin(2 * np.pi * 23 * s)), g_, 0, .3)
def horn(t0, g_=.10, d=.32): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, (np.sign(np.sin(2 * np.pi * 330 * s)) * .5 + np.sign(np.sin(2 * np.pi * 415 * s)) * .5) * np.minimum(1, s / .01) * np.minimum(1, (d - s) / .02), g_, 0, .2)
def squeal(t0, g_=.05, d=1.0): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(2400 + 300 * np.sin(2 * np.pi * 13 * s)) / SR) * np.sin(np.pi * s / d), g_, 0, .3)
def gurgle(a, b, g_=.08):
    q = a; k = 0
    while q < b: pop(q, g_ * (.5 + .5 * rr.random()), k % 2 == 0); q += .09 + .10 * rr.random(); k += 1
def radiohiss(a, b, g_=.03): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 900, 2600) * (.6 + .4 * np.sin(2 * np.pi * 3 * s)) * np.minimum(1, s / .1) * np.minimum(1, (b - a - s) / .1), g_)
def bark(t0, g_=.06): n = int(.18 * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 300, 1800) * np.exp(-s * 18) + np.sin(2 * np.pi * np.cumsum(420 - 300 * s) / SR) * np.exp(-s * 14) * .5, g_, rr.random() - .5, .3)
def crowd(a, b, g_=.05, cheer=False): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 250, 2200 if not cheer else 4000) * (.7 + .3 * np.sin(2 * np.pi * 1.3 * s)) * np.minimum(1, s / .3) * np.minimum(1, (b - a - s) / .4), g_, 0, .4)
def splash(t0, g_=.12, d=.8): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 300, 6000) * np.exp(-s * 5) * (1 - np.exp(-s * 90)), g_, rr.random() - .5, .3)
def heart(t0, g_=.4): m.thump(t0, g_, 50); m.thump(t0 + .22, g_ * .7, 50)
def creak(t0, g_=.05, d=1.2): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(180 + 120 * np.sin(2 * np.pi * .8 * s) + 30 * (np.sin(2 * np.pi * 37 * s) > .6)) / SR) * np.sin(np.pi * s / d) * .8, g_, 0, .4)
def mower(a, b, g_=.05): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, np.sign(np.sin(2 * np.pi * 70 * s)) * .4 * np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .3), g_, .3, .2)
def buzz(a, b, g_=.02): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, np.sin(2 * np.pi * (210 + 30 * np.sin(2 * np.pi * 3 * s)) * s) * np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .2), g_, .2, .2)
def clink(t0, g_=.06): [m.chime(t0 + .06 * k, 100 + 3 * k, g_) for k in range(3)]
# ---------------------------------------------------------------- cues
def siren(a, b, g_=.03): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, np.sin(2 * np.pi * np.cumsum(700 + 250 * np.sign(np.sin(2 * np.pi * 1.4 * s))) / SR) * np.minimum(1, s / .4) * np.minimum(1, (b - a - s) / .4), g_, .3, .5)
def gavel_(t0, g_=.3): m.thump(t0, g_, 140); click(t0, .2)
def door_bang(t0): crunch(t0, .45); m.thump(t0, .5, 45); [m.place(t0 + .05 + .07 * k, bp(m.noise(int(.08 * SR)), 1200, 5000) * np.exp(-np.arange(int(.08 * SR)) / SR * 50), .05, rr.random() - .5) for k in range(8)]
def cans_(t0): [m.place(t0 + .08 * k, np.sin(2 * np.pi * (900 + 500 * k) * np.arange(int(.3 * SR)) / SR) * np.exp(-np.arange(int(.3 * SR)) / SR * 12) * .4 + bp(m.noise(int(.3 * SR)), 2000, 8000) * np.exp(-np.arange(int(.3 * SR)) / SR * 20), .12, rr.random() - .5) for k in range(5)]
def cry(a, b, g_=.05):
    q = a
    while q < b: n = int(.7 * SR); s = np.arange(n) / SR; m.place(q, np.sin(2 * np.pi * np.cumsum(520 + 120 * np.sin(np.pi * s / .7) + 30 * np.sin(2 * np.pi * 7 * s)) / SR) * np.sin(np.pi * s / .7) * .6, g_, 0, .2); q += .9
def tick(a, b, g_=.05, step=1.0):
    q = a
    while q < b: click(q, g_); q += step
def ding(t0, g_=.05, note=88): m.chime(t0, note, g_); m.chime(t0 + .12, note + 7, g_ * .8)
def notif(t0, g_=.05): m.chime(t0, 91, g_); m.chime(t0 + .09, 96, g_)
def clank(t0, g_=.12): [m.place(t0 + .01 * k, np.sin(2 * np.pi * f * np.arange(int(.4 * SR)) / SR) * np.exp(-np.arange(int(.4 * SR)) / SR * 9), g_ * .5, 0, .2) for k, f in enumerate((620, 1340, 2210))]; m.thump(t0, g_ * 1.5, 90)
def typing(a, b, g_=.05):
    q = a
    while q < b: click(q, g_ * (.6 + .4 * rr.random())); q += .07 + .06 * rr.random()
def strum(t0, g_=.05, root=55): [m._mus(t0 + .02 * k, pluck(hz(root + iv), 1.2), g_, .1) for k, iv in enumerate((0, 7, 12, 16, 19))]
def kaching(t0, g_=.06): click(t0, .1); m.chime(t0 + .05, 100, g_); m.chime(t0 + .12, 105, g_)
def ring(a, b, g_=.04):
    q = a
    while q < b: [m.chime(q + .07 * k, 98 + (k % 2) * 4, g_) for k in range(5)]; q += 1.0
def run_steps(a, b, g_=.08, step=.28):
    q = a
    while q < b: m.step(q, g_); q += step
def rain(a, b, g_=.04): n = int((b - a) * SR); s_ = np.arange(n) / SR; m.place(a, bp(m.noise(n), 1500, 8000) * np.minimum(1, s_ / .3) * np.minimum(1, (b - a - s_) / .3), g_, 0, .4)
def whisper(a, b, g_=.03): n = int((b - a) * SR); s_ = np.arange(n) / SR; m.place(a, bp(m.noise(n), 2500, 7000) * (.5 + .5 * np.sin(2 * np.pi * 4 * s_)) * np.minimum(1, s_ / .2) * np.minimum(1, (b - a - s_) / .2), g_, rr.random() - .5, .3)
def pluck(f, d=.5): n = int(d * SR); s = np.arange(n) / SR; return sum(a * np.sin(2 * np.pi * f * k * s) * np.exp(-s * (6 + 3 * k)) for k, a in ((1, 1), (2, .35), (3, .15))) * np.minimum(1, s / .004)
def violin(a, b, g_=.035, mel=(76, 79, 81, 83, 81, 79, 76, 74, 76, 72, 74, 76), step=.62):
    """Max's aura theme: a soft bowed line (original)"""
    q = a; k = 0
    while q < b - .3:
        d = step * (2 if k % 4 == 3 else 1); n = int(d * SR); s = np.arange(n) / SR; f = hz(mel[k % len(mel)]) * (1 + .006 * np.sin(2 * np.pi * 5.5 * s) * np.minimum(1, s / .25))
        ph = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(ph * h) / h ** 1.3 for h in range(1, 7)); y = lp(y, 3500) * np.minimum(1, s / .12) * np.minimum(1, (d - s) / .15)
        m._mus(q, y * .5, g_, .15); q += d; k += 1
def offkey(a, b, g_=.03, seed=1):
    """terrible singing: wobbly sine notes a semitone off, with cracks"""
    r = np.random.default_rng(seed); q = a
    while q < b - .2:
        d = .35 + .3 * r.random(); n = int(d * SR); s = np.arange(n) / SR; f0 = hz(62 + r.integers(-4, 6) + .5) * (1 + .03 * np.sin(2 * np.pi * 6 * s))
        if r.random() < .3: f0 = f0 * np.where(s > d * .6, 1.5, 1.0)
        y = np.sin(2 * np.pi * np.cumsum(f0) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f0) / SR); m.place(q, y * np.minimum(1, s / .04) * np.minimum(1, (d - s) / .05) * .5, g_, rr.random() * .4 - .2, .25); q += d + .05
def laugh(a, b, g_=.05): crowd(a, b, g_, True)
def glass(t0, g_=.12): [m.place(t0 + .015 * k, bp(m.noise(int(.25 * SR)), 2500, 9000) * np.exp(-np.arange(int(.25 * SR)) / SR * (14 + k)), g_ * (1 - k * .1), rr.random() - .5, .3) for k in range(6)]
def drain(a, b, g_=.05): n = int((b - a) * SR); s = np.arange(n) / SR; f = 900 * np.exp(-s / (b - a) * 2.5); m.place(a, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .3) * .5, g_, 0, .4)
def hiss(a, b, g_=.04, rev=False):
    n = int((b - a) * SR); s = np.arange(n) / SR; e = np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .3); y = bp(m.noise(n), 1500, 8000) * e
    m.place(a, y[::-1] if rev else y, g_, 0, .3)
def whistle(t0, g_=.05): n = int(.6 * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(2600 + 200 * (np.sin(2 * np.pi * 30 * s) > 0)) / SR) * np.minimum(1, s / .02) * np.minimum(1, (.6 - s) / .05) * .5, g_, 0, .3)
def howl(t0, g_=.05, d=1.6): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(500 + 300 * np.sin(np.pi * s / d)) / SR) * np.sin(np.pi * s / d) * .6, g_, .3, .5)
def stamp(t0, g_=.25): m.thump(t0, g_, 70); click(t0, .1)
def meow(t0, g_=.04): n = int(.45 * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(700 + 500 * np.sin(np.pi * s / .45)) / SR) * np.sin(np.pi * s / .45) * .5, g_, .2, .3)
def bell(t0, g_=.05): [m.chime(t0 + .18 * k, 96, g_) for k in range(2)]
def engine(a, b, g_=.04, down=True): n = int((b - a) * SR); s = np.arange(n) / SR; f = (90 - 50 * s / (b - a)) if down else 70 + 0 * s; m.place(a, np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .3 * np.minimum(1, s / .3) * np.minimum(1, (b - a - s) / .4), g_, -.3, .2)
def steps(a, b, g_=.06, step=.42): run_steps(a, b, g_, step)
# ================= parentskid cues (words must exist in lines.py)
def pedal(a, b, g_=.03): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 2000, 7000) * (.5 + .5 * (np.sin(2 * np.pi * 7 * s) > .7)) * np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .2), g_, 0, .3)
def skate(a, b, g_=.05): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 150, 900) * (.8 + .2 * np.sin(2 * np.pi * 3 * s)) * np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .2), g_, 0, .3)
def rocket(t0, g_=.05): n = int(.6 * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 1500, 7000) * np.minimum(1, s / .05) * (1 - s / .6), g_, rr.random() - .5, .3); m.thump(t0 + .62, g_ * 3, 60); glass(t0 + .7, g_ * .8)
def tape(t0, g_=.08): click(t0, .12); n = int(1.2 * SR); s = np.arange(n) / SR; m.place(t0 + .1, bp(m.noise(n), 800, 3000) * .3 * np.minimum(1, s / .1) * np.minimum(1, (1.2 - s) / .2), g_ * .4)
def drip(a, b, g_=.04):
    q = a
    while q < b: m.chime(q, 96 + rr.integers(0, 5), g_ * (.5 + .5 * rr.random())); q += .35 + .4 * rr.random()
# ---------------------------------------------------------------- reaction atoms
def slowmo(t0, g_=.12, d=1.4):                                   # pitch-dropping whoosh into the slow world
    n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 80, 900) * np.exp(-s * 1.2) * np.minimum(1, s / .05), g_, 0, .6); m.thump(t0, g_ * 1.5, 38)
def speedup(t0, g_=.1, d=.8): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 300, 5000) * (s / d) ** 2, g_, 0, .4)
def thunder(t0, g_=.35): m.hit(t0, g_ * .6); rumble(t0, t0 + 3.5, g_, 18, 160, .05); crunch(t0, g_ * .5)
def brake(t0, g_=.06, d=1.4): squeal(t0, g_, d); rumble(t0, t0 + d, .08, 30, 200, .1)
def ball(t0, g_=.07): swish(t0, g_, .35)
def catch_(t0, g_=.2): m.thump(t0, g_, 110); click(t0, .08)
def bat_crack(t0, g_=.25): click(t0, .3); m.thump(t0, g_, 160); glass(t0, .03)
def chain(a, b, g_=.05, step=.12): tick(a, b, g_, step)
def beep(t0, g_=.04, note=96): m.chime(t0, note, g_)
def wind(a, b, g_=.05): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 150, 1200) * (.6 + .4 * np.sin(2 * np.pi * .3 * s)) * np.minimum(1, s / .5) * np.minimum(1, (b - a - s) / .5), g_, 0, .4)
# ---------------------------------------------------------------- cues (words checked by shlib.wi)
def train(a, b, g_=.12): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, (bp(m.noise(n), 60, 600) + .3 * bp(m.noise(n), 2000, 6000) * (np.sin(2 * np.pi * 6 * s) > .5)) * np.minimum(1, s / .1) * np.minimum(1, (b - a - s) / .8), g_, -.3, .4)
def popin(a, n=6, g_=.03, step=.12): [pop(a + step * k, g_, True) for k in range(n)]
def alarm(a, b, g_=.03): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, np.sin(2 * np.pi * 880 * s) * (np.sin(2 * np.pi * 3 * s) > 0) * .4 * np.minimum(1, s / .1) * np.minimum(1, (b - a - s) / .2), g_, 0, .3)
def zap(t0, g_=.15, d=1.0): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, (bp(m.noise(n), 2000, 9000) * (np.sin(2 * np.pi * 60 * s) > 0)) * np.exp(-s * 2.5), g_, 0, .3)
def levelup(t0, g_=.05): [m.chime(t0 + .09 * k, 84 + iv, g_) for k, iv in enumerate((0, 4, 7, 12, 16))]
def snap(t0, g_=.35): n = int(.6 * SR); s = np.arange(n) / SR; m.place(t0, np.sin(2 * np.pi * np.cumsum(1800 * np.exp(-s * 6)) / SR) * np.exp(-s * 5), g_ * .5, 0, .3); click(t0, .4); m.thump(t0, g_, 80)
# ================= seeiq cues (words checked by shlib.wi)
def tagpop(t0, g_=.035): m.chime(t0, 96, g_); click(t0, .04)
def flicker(a, b, g_=.03): [click(a + .09 * k, g_ * 2) for k in range(int((b - a) / .09))]
def countup(a, b, n=8, g_=.03, base=84): [m.chime(a + (b - a) * k / n, base + k, g_) for k in range(n)]
def countdown(a, b, n=6, g_=.03, base=92): [m.chime(a + (b - a) * k / n, base - k, g_) for k in range(n)]
# ================= timecoin cues (words checked by shlib.wi)
def flow(a, b, g_=.05):                                           # gold time stream: shimmering rising whoosh + sparkle
    n = int((b - a) * SR); s = np.arange(n) / SR; e = np.minimum(1, s / .3) * np.minimum(1, (b - a - s) / .4)
    m.place(a, bp(m.noise(n), 900, 5000) * (.7 + .3 * np.sin(2 * np.pi * 5 * s)) * e, g_ * .5, 0, .4)
    q = a
    while q < b - .1: m.chime(q, 96 + rr.integers(0, 10), g_ * .25); q += .07 + .08 * rr.random()
def shimmer(t0, g_=.05, d=1.6, up=True):                          # age morph: gliding bell cluster
    for k in range(10): m.chime(t0 + d * k / 10, (84 + k * 2) if up else (104 - k * 2), g_ * (.6 + .4 * rr.random()))
    hiss(t0, t0 + d, g_ * .5)
def gate(t0, g_=.035): m.chime(t0, 91, g_); m.chime(t0 + .1, 86, g_ * .8); click(t0, .05)   # soft Tap Gate chime (no harsh beep)
def dust(t0, g_=.06, d=1.0): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 2500, 9000) * np.exp(-s * 3) * (.5 + .5 * (np.sin(2 * np.pi * 31 * s) > .3)), g_, rr.random() - .5, .3)
def phone_ring(a, b, g_=.035): ring(a, b, g_)
# c01 cold open
shimmer(W("c01_n1", "ring"), .03, 1.0); kaching(W("c01_n1", "coffee,"), .03); gate(W("c01_n1", "bus")); gate(W("c01_n1", "pizza"))
flow(W("c01_n2", "gold"), W("c01_n2", "seconds", 1, .5), .05); shimmer(W("c01_n2", "seconds"), .05, 1.4, False); m.hit(W("c01_n2", "screaming"), .12)
flow(W("c01_n3", "buys"), W("c01_n3", "wrinkles"), .04); shimmer(W("c01_n3", "melt"), .05, 1.4); laugh(W("c01_n3", "laughing."), B("c01_n3", .4), .02)
steps(A("c01_hale1"), B("c01_hale1"), .04, .45)
wind(A("c01_n4"), B("c01_n5"), .05); crowd(W("c01_n4", "Ten"), W("c01_n4", "ring"), .05); heart(W("c01_n4", "minute,"), .3)
m.whoosh(A("c01_n5"), .9, .07); m.hit(W("c01_n5", "you."), .2); tape(W("c01_n5", "Three"), .05)
# c02 the morning money died
m.chime(A("c02_n1", .2), 84, .02); dust(W("c02_n1", "crumbles"), .07, 1.4)
dust(W("c02_n2", "Dust."), .05); m.thump(W("c02_n2", "Dust."), .1, 70); radiohiss(W("c02_n2", "TV"), B("c02_news1"), .01)
m.chime(A("c02_news1"), 84, .035); m.chime(A("c02_news1", .15), 88, .035); shimmer(W("c02_news1", "ring"), .03, 1.0)
tick(W("c02_n3", "Sixty"), B("c02_n3", .8), .04, 1.0); heart(W("c02_n3", "Second"), .25)
# c03 kids are rich
bell(A("c03_n1", .1), .03); crowd(A("c03_n1"), W("c03_n1", "Milk,"), .02); gate(W("c03_n1", "beeps.")); shimmer(W("c03_n1", "drops"), .02, .6, False)
m.whoosh(W("c03_n2", "kids."), .7, .05); levelup(W("c03_n2", "kids."), .04)
kaching(W("c03_amir1", "car!"), .04)
crowd(A("c03_n3"), W("c03_n3", "Twelve"), .05, True); engine(W("c03_n3", "limousines"), W("c03_n3", "Grown"), .04, False); horn(W("c03_n3", "class."), .05)
crowd(W("c03_n3", "Grown"), B("c03_n3"), .025); m.hit(W("c03_n4", "four"), .1)
# c04 grandma
steps(A("c04_n1"), W("c04_n1", "nurse"), .04, .5); bell(W("c04_n1", "Rose."), .025); heart(W("c04_n1", "wrist."), .25)
click(W("c04_n2", "fridge"), .08); buzz(W("c04_n2", "fridge"), W("c04_n2", "milk"), .012)
clink(W("c04_rose1", "jar."), .03)
steps(A("c04_n3"), W("c04_n3", "Patel,"), .04, .5); tick(W("c04_n3", "Patel,"), W("c04_n3", "bakery,"), .03, .8); horn(W("c04_n3", "limousines,"), .04)
# c05 Minute Bank
m.whoosh(A("c05_n1"), 1.0, .07); crowd(W("c05_n1", "Minute"), B("c05_n1"), .03); clank(W("c05_n1", "Hale,"), .04)
kaching(W("c05_n2", "console."), .04); kaching(W("c05_n2", "phone."), .04); engine(W("c05_n2", "scooter."), W("c05_n2", "line"), .04, False); crowd(W("c05_n2", "line"), B("c05_n2"), .04)
crowd(A("c05_hale2"), B("c05_hale2"), .02, True)
flow(W("c05_n3", "sells"), W("c05_n3", "chair."), .04); shimmer(W("c05_n3", "jaw"), .03, 1.2, False)
shimmer(W("c05_n4", "younger."), .03, 1.4); wind(A("c05_n4"), B("c05_n4"), .03)
# c06 the rule nobody saw
shimmer(W("c06_n1", "older"), .03, 1.0, False); shimmer(W("c06_n1", "younger"), .03, 1.0)
bell(A("c06_n2", .1), .03); engine(W("c06_n2", "car."), W("c06_n2", "comes"), .04, False); creak(W("c06_n2", "back,"), .04); laugh(W("c06_n2", "far."), B("c06_n2", .8), .02)
click(W("c06_june1", "Look."), .1); [gate(W("c06_june1", "gate", 1, .25 * k), .02) for k in range(4)]
[click(W("c06_n3", "string.", 1, -1.6 + .2 * k), .05) for k in range(6)]
# c07 the price of grandma
phone_ring(A("c07_n1"), W("c07_n1", "Grandma"), .035); m.hit(W("c07_n1", "fallen."), .15); alarm(W("c07_n1", "hospital,"), B("c07_n1"), .008)
[m.chime(W("c07_n1", "hospital,", 1, k * 1.0), 96, .012) for k in range(5)]; heart(W("c07_n1", "weeks."), .3)
m.thump(W("c07_n2", "press"), .15, 80); flow(W("c07_n2", "Ten"), W("c07_n2", "jumps"), .07); levelup(W("c07_n2", "jumps"), .04)
shimmer(W("c07_n3", "grey"), .04, 1.5); shimmer(W("c07_n3", "mirror,"), .04, 1.4, False)
# c08 the plan
m.chime(W("c08_n1", "news"), 84, .035); m.chime(W("c08_n1", "news", 1, .15), 88, .035); crowd(W("c08_n1", "Tomorrow"), B("c08_n1"), .03)
crowd(A("c08_hale3"), B("c08_hale3"), .03, True); bell(W("c08_hale3", "twelve"), .03)
m.thump(W("c08_june2", "Eight"), .15, 60); heart(W("c08_june2", "die."), .25)
typing(A("c08_n2"), W("c08_n2", "gates"), .04); click(W("c08_n2", "master"), .05); m.whoosh(W("c08_n2", "reverses."), .8, .06)
boing(W("c08_amir2", "Cool."), .04)
# c09 into the tower
steps(A("c09_n1"), B("c09_n1"), .05, .45); bell(W("c09_n1", "Minute"), .025); crowd(W("c09_n1", "Minute"), B("c09_n1"), .015)
m.chime(A("c09_n2"), 96, .03); flow(W("c09_n2", "Inside,"), B("c09_n2"), .03); rumble(W("c09_n2", "storm."), B("c09_n2"), .08)
click(W("c09_n3", "plugs"), .1); typing(W("c09_n3", "laptop"), W("c09_n3", "Amir"), .04); crunch(W("c09_n3", "machine."), .25); m.thump(W("c09_n3", "machine."), .3, 60)
[m.step(W("c09_n3", "climb", 1, .3 * k), .06) for k in range(6)]; wind(W("c09_n3", "roof,"), B("c09_milo2", .5), .05)
# c10 noon
bell(A("c10_n1"), .05); bell(A("c10_n1", .5), .04); crowd(W("c10_n1", "Shops"), B("c10_n1"), .04); horn(W("c10_n1", "Cairo,"), .04)
m.thump(W("c10_n2", "slam"), .45, 60); click(W("c10_n2", "enter."), .15); rumble(W("c10_n2", "shakes."), B("c10_n3"), .25)
wind(A("c10_n2"), B("c10_n5"), .06); flow(A("c10_n3"), B("c10_n3"), .09)
countdown(W("c10_n3", "Fifty"), W("c10_n3", "Thirty."), 6, .04); shimmer(W("c10_n3", "grey."), .05, 1.6, False); creak(W("c10_n3", "bends."), .05)
flow(A("c10_june3"), B("c10_june3"), .06)
m.whoosh(A("c10_n4"), 1.3, .12); glass(W("c10_n4", "cracks,"), .2); m.hit(W("c10_n4", "cracks,"), .4); m.thump(W("c10_n4", "cracks,"), .6, 45)
[glass(W("c10_n4", "cracks,", 1, .15 * k), .08) for k in range(1, 5)]; flow(W("c10_n4", "storm"), B("c10_n5"), .08)
shimmer(W("c10_n5", "boy", 2), .04, 1.2); shimmer(W("c10_n5", "Grandparents"), .04, 1.4); crowd(W("c10_n5", "Grandparents"), W("c10_n5", "middle"), .05, True)
countup(W("c10_n5", "Fifty."), W("c10_n5", "Ninety."), 6, .035, 72); shimmer(W("c10_n5", "Seventy."), .04, 1.6, False)
m.hit(W("c10_hale5", "mine."), .15)
# c11 after
wind(A("c11_n1"), B("c11_n1"), .03); m.chime(W("c11_n1", "young"), 84, .03); shimmer(W("c11_n1", "young"), .02, 1.0)
crowd(A("c11_n2"), B("c11_n2"), .025); gate(W("c11_n2", "share")); stamp(W("c11_n2", "law"), .12); levelup(W("c11_n2", "five"), .03)
cry(W("c11_n3", "born."), W("c11_n3", "nurse"), .02); m.thump(W("c11_n3", "drops"), .3, 70); heart(W("c11_n3", "chart."), .3)
shimmer(W("c11_n4", "symbol"), .04, 1.6); m.hit(W("c11_n4", "Infinity."), .25)
click(W("c11_n5", "subscribe,"), .05)

# ---------------------------------------------------------------- score (original, quiet plucked line + pad; mood per chapter)
def pad(ch, a, b, gg): n = int((b - a) * SR); s = np.arange(n) / SR; m._mus(a, lp(sum(np.sin(2 * np.pi * hz(q) * s) for q in ch), 1100) * np.minimum(1, s) * np.minimum(1, b - a - s), gg)
MOODS = {"play": ([64, 67, 71, 72, 71, 67, 69, 71, 64, 67, 72, 74, 72, 71, 69, 67], [[52, 59, 64], [48, 55, 60], [45, 52, 57], [47, 54, 59]], .30),
         "tense": ([57, 60, 64, 60, 59, 62, 65, 62, 57, 60, 64, 69, 68, 64, 62, 59], [[45, 52, 57], [46, 53, 58], [45, 52, 57], [44, 51, 56]], .32),
         "calm": ([67, 71, 74, 71, 66, 69, 72, 69, 64, 67, 71, 76, 74, 71, 67, 66], [[43, 50, 55], [42, 49, 54], [40, 47, 52], [47, 54, 59]], .46),
         "warm": ([72, 76, 79, 77, 76, 72, 74, 76, 77, 74, 72, 69, 71, 72, 74, 76], [[48, 55, 60], [53, 60, 65], [50, 57, 62], [43, 50, 55]], .42)}
CH = sorted({l["ch"] for l in G["lines"]}); c0 = lambda c: min(l["t0"] for l in G["lines"] if l["ch"] == c) - .3; c1 = lambda c: max(l["t1"] for l in G["lines"] if l["ch"] == c) + .5
MOOD = {"c01": "tense", "c02": "calm", "c03": "play", "c04": "warm", "c05": "play", "c06": "tense", "c07": "calm", "c08": "tense", "c09": "tense", "c10": "tense", "c11": "warm"}
for cid, mood in [(c, MOOD[c]) for c in CH if c in MOOD]:
    a = c0(cid) + .2; b = c1(cid) - .2; mel, chs, step = MOODS[mood]; k = 0; q = a
    while q < b - .3:
        if k % 2 == 0 or mood == "play": m._mus(q, pluck(hz(mel[k % 16])), .022, .2 * (-1) ** k)
        if k % 4 == 0: m._mus(q, pluck(hz(chs[(k // 8) % 4][0]), .7), .022)
        q += step; k += 1
    q = a; i = 0
    while q < b - .5: pad(chs[i % 4], q, min(b, q + step * 8), .017); q += step * 8; i += 1
m.render(f"{D}/out/audio.wav"); print("TOTAL", round(TOTAL, 1))

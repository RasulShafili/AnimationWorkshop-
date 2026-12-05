#!/usr/bin/env python3
"""shift: voice + place beds from each shot's set, SFX cued from script words, quiet ORIGINAL plucked score + Max's 'violin' aura theme, −14 LUFS → out/audio.wav"""
import sys, os, json, numpy as np
D = "/home/rasul/Desktop/Animations/longform25/shift"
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
        "factory_in": "hall", "crane_lab": "hall", "forest_edge": "out", "forest": "out", "forest_fire": None, "camp_lake": "night", "street_night": "night"}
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
# c01 cold open — runaway bus
engine(0, W("c01_n1", "bottom"), .07, True); brake(0, .05, 2.2); rumble(0, W("c01_n1", "bottom"), .12, 25, 160, .05)
[squeal(W("c01_n1", "brakes.", 1, .8 * k), .03, .7) for k in range(3)]; [click(W("c01_n1", "brakes.", 1, .12 * k), .08) for k in range(6)]
m.hit(W("c01_n1", "screaming."), .08); bark(W("c01_n1", "dog."), .05); bark(W("c01_n1", "dog.", 1, .35), .04)
m.chime(W("c01_n2", "lamp"), 84, .02); pop(W("c01_n2", "you."), .05, True)
m.whoosh(W("c01_n3", "dive."), 1.0, .12); zap(W("c01_n3", "wings"), .06, .8); m.chime(W("c01_n3", "legs,"), 91, .03); m.thump(W("c01_n3", "ground"), .25, 70)
run_steps(W("c01_n3", "ground"), W("c01_n4", "ten"), .07, .13); m.whoosh(W("c01_n3", "pass"), .8, .12); engine(W("c01_n3", "seventy"), W("c01_n4", "ten"), .05, True)
skate(W("c01_n4", "stop,"), W("c01_n4", "stop,", 1, .7), .08); zap(W("c01_n4", "grow."), .08, 1.6); [m.thump(W("c01_n4", w), .35, 45) for w in ("bigger.", "heavier.", "tons.")]
rumble(W("c01_n4", "grow."), W("c01_n4", "elephant."), .1, 20, 120, .3); horn(W("c01_n4", "elephant.", 1, .3), .08, .5)
engine(W("c01_n4", "elephant.", 1, -1.5), W("c01_n5", "slams"), .08, True); squeal(W("c01_n5", "bus", 1, -.6), .06, 1.0)
crunch(W("c01_n5", "slams"), .7); m.hit(W("c01_n5", "slams"), .5); m.thump(W("c01_n5", "slams"), .9, 40); glass(W("c01_n5", "slams", 1, .1), .12)
rumble(W("c01_n5", "slide"), W("c01_n5", "stops,"), .22, 25, 300, .05); [crunch(W("c01_n5", "back,", k + 1), .2) for k in range(3)]
m.thump(W("c01_n5", "stops,"), .4, 50); heart(W("c01_n5", "step"), .3)
crowd(W("c01_n6", "fifty"), B("c01_n6", .5), .05); [click(W("c01_n6", "phones", 1, .15 * k), .07) for k in range(10)]
zap(W("c01_n6", "fly,"), .05, .6); buzz(W("c01_n6", "fly,", 1, .5), W("c01_n6", "gone.", 1, .8), .03); m.whoosh(W("c01_n6", "gone."), .6, .06)
m.hit(A("c01_n7"), .12); rumble(A("c01_n7"), B("c01_n7"), .06, 30, 160, .5); crowd(W("c01_n7", "save"), W("c01_n7", "friend"), .03)
hiss(W("c01_n7", "monster."), W("c01_n7", "monster.", 1, 1.0), .06, True); thunder(W("c01_n7", "erase"), .25); rain(W("c01_n7", "erase"), B("c01_n7", .6), .05)
m.whoosh(A("c01_n8"), 1.0, .1); run_steps(A("c01_n8", .3), W("c01_n8", "tag."), .05, .2); crunch(W("c01_n8", "tag."), .12); m.hit(W("c01_n8", "how"), .2)
# c02 zoo + first shift
steps(A("c02_n1"), W("c02_n1", "smallest"), .04, .3); m.thump(W("c02_n1", "smallest", 1, .4), .12, 90); click(W("c02_n1", "smallest", 1, .9), .06)
drip(A("c02_n2"), B("c02_n4"), .015); steps(A("c02_n2"), W("c02_n2", "last"), .03, .45); creak(W("c02_keeper1", "mimic."), .03)
creak(A("c02_n3"), .04, .6); swish(W("c02_n3", "climbs"), .04); pop(W("c02_n3", "licks"), .08, True); zap(W("c02_n3", "licks", 1, .2), .04, .6)
m.chime(W("c02_n3", "changes"), 84, .03); m.chime(W("c02_n3", "your", 2), 88, .03); m.hit(W("c02_n4", "smiling."), .08)
heart(W("c02_n5", "tingling."), .15); heart(W("c02_n5", "tingling.", 1, .9), .12); zap(W("c02_n5", "clench"), .05, .8)
zap(A("c02_n6", .4), .08, 2.0); swish(W("c02_n6", "pajamas"), .06); meow(W("c02_n6", "cat."), .03)
# c03 chaos at home
hiss(A("c03_n1"), A("c03_n1", .9), .05); m.whoosh(W("c03_n1", "window."), .5, .06); meow(W("c03_n1", "meow."), .05)
zap(W("c03_n2", "back."), .05, .5); [zap(W("c03_n2", w), .06, .4) for w in ("dog.", "parrot.", "goldfish,")]; bark(W("c03_n2", "dog.", 1, .3), .05)
m.whoosh(W("c03_n2", "parrot.", 1, .2), .5, .05); [m.thump(W("c03_n2", "goldfish,", 1, .3 + .35 * k), .1, 120) for k in range(6)]
[m.thump(A("c03_n3", .3 + .55 * k), .08, 120) for k in range(5)]; zap(W("c03_n3", "back,"), .06, .5); splash(W("c03_n3", "back,", 1, .1), .15)
steps(A("c03_n4", .6), W("c03_n4", "panic,"), .05, .45); creak(W("c03_n4", "comes"), .05, .8); zap(W("c03_n4", "lamp."), .07, .5)
m.chime(W("c03_mom1", "two"), 76, .02); pop(W("c03_lily1", "dessert."), .06, True)
# c04 Tank, skunk, gym
steps(A("c04_n1"), W("c04_n1", "biggest"), .04, .4); swish(W("c04_n1", "lunch"), .05); m.thump(W("c04_tank1", "trash"), .15, 80)
zap(W("c04_n2", "grabs", 1, .9), .07, .5); hiss(W("c04_n2", "skunk."), B("c04_n2", .4), .04); gurgle(W("c04_n3", "smells"), W("c04_n3", "smells", 1, 1.4), .05)
run_steps(A("c04_n3", .3), W("c04_n3", "home"), .05, .25); m.chime(W("c04_n3", "week."), 70, .02)
[click(W("c04_n4", "rope", 1, .25 * k), .07) for k in range(6)]; boing(W("c04_n4", "jump"), .1); m.thump(W("c04_n4", "legs."), .15, 70); whistle(W("c04_n4", "notices."), .03)
# c05 Maya, horse, eagle, rules
m.thump(W("c05_maya1", "finn."), .08, 90); zap(W("c05_n2", "horse."), .07, .8); horn(W("c05_n2", "horse.", 1, .9), .0)
run_steps(A("c05_n3"), W("c05_n3", "bigger."), .12, .2); zap(W("c05_n3", "legs"), .07, 1.0); m.whoosh(W("c05_n3", "eagle"), 1.2, .1)
wind(W("c05_n3", "fly"), B("c05_maya2"), .05); laugh(A("c05_maya2"), A("c05_maya2", 1.0), .03)
typing(A("c05_n4", .5), W("c05_n4", "rule"), .03) if "typing" in dir() else None; [m.thump(W("c05_n4", w), .06, 120) for w in ("one.", "two.")]
stamp(A("c05_n5", .3), .25); stamp(A("c05_n5", .9), .25)
# c06 hero montage
crackle = lambda a, b, g_: [m.place(a + rr.random() * (b - a), bp(m.noise(int(.03 * SR)), 1500, 6000) * np.exp(-np.arange(int(.03 * SR)) / SR * 90), g_, rr.random() - .5, .2) for _ in range(int((b - a) * 40))]
crackle(W("c06_n1", "apartment"), B("c06_n2"), .05); rumble(W("c06_n1", "apartment"), B("c06_n2"), .06, 25, 140, .5); siren(W("c06_n1", "fire."), B("c06_n2"), .02)
cry(A("c06_n2"), W("c06_n2", "ladder"), .03); clank(W("c06_n2", "ladder"), .08); m.whoosh(W("c06_n2", "condor"), 1.2, .12); [m.whoosh(W("c06_n2", "carry", 1, .9 * k), .8, .06) for k in range(3)]
gurgle(A("c06_n3"), W("c06_n3", "boat,"), .08); zap(W("c06_n3", "boat,"), .06, .5); engine(W("c06_n3", "motor"), B("c06_n3"), .06, False)
m.chime(A("c06_news1"), 84, .03); m.chime(A("c06_news1", .15), 88, .03); crowd(W("c06_news1", "shifter."), B("c06_news1"), .02)
wind(A("c06_n4"), W("c06_n4", "whale."), .04); splash(W("c06_n4", "whale."), .2, 1.2); horn(W("c06_n4", "whale.", 1, .8), .05, .9); crowd(W("c06_n4", "cheering"), W("c06_n4", "shirt"), .06, True)
notif(A("c06_crane1"), .05); m.hit(W("c06_n5", "no."), .2)
# c07 the trap
notif(A("c07_n1"), .06); notif(A("c07_n1", .8), .05); m.whoosh(W("c07_n1", "fly"), .8, .07); door_bang(W("c07_n1", "slam"))
m.thump(W("c07_n2", "steel"), .7, 40); clank(W("c07_n2", "steel", 1, .05), .2); crunch(W("c07_n2", "steel"), .3); steps(W("c07_n2", "crane"), B("c07_n2"), .05, .5)
[clank(W("c07_crane2", w), .05) for w in ("bars.", "fit.")]; zap(W("c07_n3", "melts"), .06, .8); splash(W("c07_n3", "splashes"), .15); drain(W("c07_n3", "pours"), B("c07_n3", .5), .06)
splash(A("c07_n4", .1), .2); m.hit(W("c07_n4", "tail."), .12); laugh(A("c07_crane3"), B("c07_crane3"), .02)
# c08 too long an eagle
wind(A("c08_n1"), B("c08_n1"), .05); [m.chime(W("c08_n1", "hours", 1, .6 * k), 70, .015) for k in range(6)]; stamp(W("c08_n1", "broken."), .3)
m.thump(W("c08_n2", "land,"), .15, 70); run_steps(W("c08_n2", "maya"), W("c08_n2", "you", 2), .05, .3); m.hit(W("c08_n2", "name."), .1)
m.whoosh(W("c08_n3", "wings"), 1.0, .08); whistle(W("c08_n3", "whistle."), .07); whistle(W("c08_n3", "whistle.", 1, .7), .05)
zap(A("c08_n4"), .05, .8); swish(A("c08_n4", .3), .05); heart(W("c08_n4", "shaking."), .2); heart(W("c08_n4", "remember."), .15)
drip(A("c08_n5"), B("c08_n5"), .03); m.chime(W("c08_n5", "color."), 66, .02)
# c09 framed
[notif(A("c09_n1", .18 * k), .04) for k in range(14)]; m.hit(W("c09_n1", "finn."), .15)
m.chime(A("c09_news2"), 84, .03); radiohiss(A("c09_news2"), B("c09_news2"), .01) if "radiohiss" in dir() else None
crunch(W("c09_news2", "bear"), .3); m.thump(W("c09_news2", "vault."), .4, 50); alarm(W("c09_news2", "vault."), B("c09_news2"), .02) if "alarm" in dir() else None
m.hit(W("c09_n2", "wearing"), .2); siren(A("c09_n3"), W("c09_n3", "crying."), .04); cry(W("c09_n3", "crying."), W("c09_n3", "screen"), .03)
m.thump(W("c09_maya4", "find"), .12, 90); creak(A("c09_n4", .5), .05); swish(W("c09_n4", "pulls"), .06); steps(W("c09_n4", "forest."), B("c09_n4", .4), .05, .45)
# c10 the duel
leaves(A("c10_n1"), .05, 2); zap(W("c10_n1", "grizzly"), .06, .7); howl(W("c10_n1", "bear."), .03, 1.2); rumble(W("c10_n1", "bear."), B("c10_n1"), .1, 25, 120, .3)
zap(W("c10_n2", "wolf."), .05, .4); howl(W("c10_n2", "wolf.", 1, .3), .04, .8); zap(W("c10_n2", "lion."), .05, .4); m.hit(W("c10_n2", "lion.", 1, .4), .15)
zap(W("c10_n2", "rhino,"), .06, .4); run_steps(W("c10_n2", "rhino,"), W("c10_n2", "knock"), .15, .2); [snap(W("c10_n2", "trees.", 1, -.6 + .35 * k), .25) for k in range(3)]
zap(W("c10_n2", "snake"), .05, .4); hiss(W("c10_n2", "wraps"), B("c10_n2"), .04)
zap(W("c10_n3", "hawk"), .05, .4); m.whoosh(W("c10_n3", "sky."), 1.0, .1); m.whoosh(W("c10_n3", "faster"), .6, .12)
[snap(W("c10_n3", "crash", 1, .12 * k), .15) for k in range(3)]; m.thump(W("c10_n3", "trees,"), .5, 50); heart(W("c10_n3", "bleeding,"), .25)
steps(A("c10_crane4"), A("c10_crane4", 1.4), .05, .5); rumble(W("c10_crane4", "watch,"), B("c10_crane4"), .05, 30, 120, .5)
crackle(W("c10_n4", "fire."), B("c10_n6"), .07); m.hit(W("c10_n4", "fire."), .4); rumble(W("c10_n4", "fire."), B("c10_n6"), .12, 20, 200, .4)
laugh(A("c10_n5"), W("c10_n5", "roar"), .04); hiss(W("c10_n5", "roar"), W("c10_n5", "roar", 1, 1.5), .08); m.thump(W("c10_n5", "hunger."), .3, 40)
wind(A("c10_n6"), W("c10_n6", "lily"), .06); crickets_end = W("c10_n6", "lily")
# c11 fire vs rain
ring(A("c11_lily2", -.3), A("c11_lily2"), .03); crackle(A("c11_n1"), B("c11_n1"), .04); crowd(A("c11_n1"), W("c11_n1", "road"), .04)
[m.thump(W("c11_n1", w), .1, 80) for w in ("road", "planes", "ten")]; heart(W("c11_maya5", "no."), .2); heart(W("c11_finn1", "promise"), .2)
run_steps(A("c11_n2"), W("c11_n2", "jump."), .1, .26); m.whoosh(W("c11_n2", "jump."), 1.0, .14); zap(W("c11_n2", "eagle,"), .06, .5); wind(W("c11_n2", "growing,"), B("c11_n3"), .08)
rumble(A("c11_n3"), B("c11_n3"), .1, 18, 100, .5); thunder(A("c11_n4"), .45); rain(W("c11_n4", "rain"), B("c11_n5"), .1)
hiss(W("c11_n4", "hisses."), W("c11_n4", "screams."), .08, True); m.hit(W("c11_n4", "screams."), .15); thunder(W("c11_n4", "kids", 1, .5), .2)
crowd(W("c11_n4", "kids"), W("c11_n4", "hisses."), .05, True); hiss(W("c11_n5", "flames"), W("c11_n5", "man."), .05); splash(W("c11_n5", "mud,"), .15)
rain(A("c11_n5", 1), B("c12_n3"), .05); wind(A("c11_n6"), B("c11_n6"), .07)
# c12 the way back
crowd(A("c12_lily3"), B("c12_lily3"), .02); whistle(W("c12_n2", "whistles"), .08); whistle(W("c12_n2", "whistles", 1, .6), .06)
m.chime(W("c12_n2", "me."), 84, .04); m.chime(W("c12_n2", "finn."), 91, .05); wind(A("c12_n3"), W("c12_n3", "falls"), .08)
m.whoosh(W("c12_n3", "falls"), .7, .12); splash(W("c12_n3", "splash."), .5, 1.5); m.thump(W("c12_n3", "splash."), .3, 60); crowd(W("c12_n3", "splash.", 1, .5), B("c12_maya6"), .05, True)
# c13 home
siren(A("c13_n1"), W("c13_n1", "filmed"), .02); m.chime(W("c13_n1", "filmed"), 84, .03); boing(W("c13_n1", "pancake."), .1)
m.chime(W("c13_n2", "own."), 79, .03); creak(W("c13_n3", "tonight,"), .03)
# c14 sting + CTA
m.chime(A("c14_n1"), 88, .02); laugh(A("c14_n1", 1.5), B("c14_n1"), .02); pop(W("c14_lily4", "licked"), .06, True)
swish(A("c14_n2", .1), .06); zap(W("c14_n2", "sneezes."), .07, .5); meow(W("c14_n2", "cats"), .05); meow(W("c14_n2", "bed.", 1, .2), .04)
pop(W("c14_n3", "subscribe,"), .1, True); notif(W("c14_n3", "two."), .04)
# ---------------------------------------------------------------- score (original, quiet plucked line + pad; mood per chapter)
def pad(ch, a, b, gg): n = int((b - a) * SR); s = np.arange(n) / SR; m._mus(a, lp(sum(np.sin(2 * np.pi * hz(q) * s) for q in ch), 1100) * np.minimum(1, s) * np.minimum(1, b - a - s), gg)
MOODS = {"play": ([64, 67, 71, 72, 71, 67, 69, 71, 64, 67, 72, 74, 72, 71, 69, 67], [[52, 59, 64], [48, 55, 60], [45, 52, 57], [47, 54, 59]], .30),
         "tense": ([57, 60, 64, 60, 59, 62, 65, 62, 57, 60, 64, 69, 68, 64, 62, 59], [[45, 52, 57], [46, 53, 58], [45, 52, 57], [44, 51, 56]], .32),
         "calm": ([67, 71, 74, 71, 66, 69, 72, 69, 64, 67, 71, 76, 74, 71, 67, 66], [[43, 50, 55], [42, 49, 54], [40, 47, 52], [47, 54, 59]], .46),
         "warm": ([72, 76, 79, 77, 76, 72, 74, 76, 77, 74, 72, 69, 71, 72, 74, 76], [[48, 55, 60], [53, 60, 65], [50, 57, 62], [43, 50, 55]], .42)}
CH = sorted({l["ch"] for l in G["lines"]}); c0 = lambda c: min(l["t0"] for l in G["lines"] if l["ch"] == c) - .3; c1 = lambda c: max(l["t1"] for l in G["lines"] if l["ch"] == c) + .5
MOOD = {"c01": "tense", "c02": "calm", "c03": "play", "c04": "play", "c05": "warm", "c06": "play", "c07": "tense", "c08": "calm", "c09": "tense", "c10": "tense", "c11": "tense", "c12": "warm", "c13": "warm", "c14": "tense"}
for cid, mood in [(c, MOOD[c]) for c in CH if c in MOOD]:
    a = c0(cid) + .2; b = c1(cid) - .2; mel, chs, step = MOODS[mood]; k = 0; q = a
    while q < b - .3:
        if k % 2 == 0 or mood == "play": m._mus(q, pluck(hz(mel[k % 16])), .022, .2 * (-1) ** k)
        if k % 4 == 0: m._mus(q, pluck(hz(chs[(k // 8) % 4][0]), .7), .022)
        q += step; k += 1
    q = a; i = 0
    while q < b - .5: pad(chs[i % 4], q, min(b, q + step * 8), .017); q += step * 8; i += 1
m.render(f"{D}/out/audio.wav"); print("TOTAL", round(TOTAL, 1))

#!/usr/bin/env python3
"""reaction: voice + place beds from each shot's set, SFX cued from script words, quiet ORIGINAL plucked score + Max's 'violin' aura theme, −14 LUFS → out/audio.wav"""
import sys, os, json, numpy as np
D = "/home/rasul/Desktop/Animations/longform25/reaction"
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform/ai-takeover/tools"); sys.path.insert(0, D)
from audio_lib import Mix, SR, hz, lp, bp, hp
import core
from core import F as _F
from shlib import tw_, wi
core.load_shots()
G = json.load(open(f"{D}/out/global.json")); TOTAL = G["total"]; LN = {l["id"]: l for l in G["lines"]}
m = Mix(int(TOTAL * 30) + 60, seed=17); N = m.N; t = m.t
for l in G["lines"]: m.voice(f"{D}/vo16/{l['id']}.wav", l["t0"] * 30, 1.0)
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
        "park": "crowd", "park_queue": "crowd", "sky_high": "out", "booth": "room", "living_room": "room", "kitchen_night": "room", "hospital": "room"}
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
# c01 cold open
rain(A("c01_n1"), W("c01_n2", "except"), .06); engine(A("c01_n1"), W("c01_n2", "except"), .06, False); horn(W("c01_n1", "girl"), .1, .6); brake(W("c01_n1", "everyone"), .05, 1.2)
crowd(W("c01_n1", "everyone"), W("c01_n2", "except"), .05, True)
slowmo(W("c01_n2", "except"), .14); heart(W("c01_n2", "bus")); heart(W("c01_n2", "moving.")); m.chime(W("c01_n2", "glass"), 96, .04); m.chime(W("c01_n2", "beads."), 99, .03)
steps(W("c01_n2", "walk"), W("c01_n2", "sidewalk."), .04, .6); m.hit(W("c01_n3", "ten"), .12)
speedup(A("c01_max1", -.8)); m.whoosh(A("c01_max1", -.1), 1.2, .2, 60, 3000); rain(A("c01_max1"), B("c01_max1"), .06)
crunch(W("c01_n4", "clumsiest"), .15); m.hit(W("c01_n4", "how"), .16)
# c02 clumsy
crunch(W("c02_n1", "dropped"), .12); glass(W("c02_n1", "spider"), .05)
crowd(A("c02_n2"), B("c02_n2"), .02, True); m.thump(W("c02_n2", "first."), .3, 90); boing(W("c02_n2", "face."), .12)
crunch(W("c02_n2", "science"), .2); [clank(W("c02_n2", "fair.", d=.15 * k), .05) for k in range(3)]
ball(W("c02_tyler1", "catch!")); m.thump(W("c02_n3", "did"), .3, 90); laugh(W("c02_n3", "tyler."), W("c02_n3", "everything."), .03)
ding(W("c02_n4", "omar,"), .03)
# c03 lightning
rain(A("c03_n1"), B("c03_n2"), .07); wind(A("c03_n1"), B("c03_n2"), .07)
thunder(W("c03_n2", "white."), .3); thunder(W("c03_n2", "lightning"), .5); m.hit(W("c03_n2", "silent."), .1)
beep(A("c03_n3", .3), .02, 88); beep(A("c03_n3", 1.3), .02, 88); beep(A("c03_n3", 2.3), .02, 88); m.chime(W("c03_n3", "pattern"), 84, .04)
# c04 slow world
buzz(A("c04_n1"), B("c04_n1"), .025); slowmo(W("c04_n1", "count"), .08)
glass(W("c04_n2", "drops"), .04); catch_(W("c04_n2", "catch")); catch_(W("c04_n2", "fork.")); catch_(W("c04_n2", "egg")); ding(W("c04_mom1", "max?"), .02)
heart(W("c04_n3", "brain")); tick(W("c04_n4", "math"), B("c04_max2"), .03, 1.6)
# c05 dodgeball
crowd(A("c05_n1"), B("c05_n1"), .04, True); whistle(W("c05_n1", "dodgeball."), .05); ball(W("c05_n1", "throws"), .1)
slowmo(A("c05_n2"), .08); catch_(W("c05_n2", "catch")); m.hit(W("c05_n2", "quiet."), .05)
crowd(A("c05_tyler2"), B("c05_n4"), .04, True); [ball(W("c05_n3", "six", d=.1 * k), .05) for k in range(6)]
catch_(W("c05_n3", "catch")); ball(W("c05_n3", "throw")); m.thump(W("c05_n3", "back."), .25, 90); [m.thump(W("c05_n3", "another.", 1, .6 * k), .2, 90) for k in range(3)]
ball(W("c05_n4", "throw")); catch_(W("c05_n4", "behind")); click(W("c05_n4", "tap"), .1)
notif(W("c05_n5", "filmed"), .04); [notif(W("c05_n5", "two", 1, .35 * k), .03) for k in range(5)]; crowd(W("c05_n5", "million"), B("c05_n5"), .03, True)
# c06 skills
typing(W("c06_n1", "finish"), B("c06_omar2"), .03); [beep(W("c06_n1", "highest", 1, .25 * k), .02, 90 + k) for k in range(6)]
[bat_crack(W("c06_n2", "hit", 1, .9 * k)) for k in range(4)]; [ball(W("c06_n2", "at", 1, .9 * k), .05) for k in range(3)]
slowmo(W("c06_n2", "for"), .06); bat_crack(W("c06_n2", "bubble.", 1, .3), .3)
whistle(A("c06_coach1"), .03); m.chime(W("c06_coach1", "saturday."), 88, .04)
crunch(W("c06_n3", "sandwiches"), .06); heart(W("c06_n3", "headache,"), .3)
# c07 city hero
creak(W("c07_n1", "slides"), .04, .8); slowmo(A("c07_n2"), .1); crunch(W("c07_n2", "explodes"), .3); glass(W("c07_n2", "explodes"), .08)
engine(A("c07_n3"), B("c07_n4"), .05, False); run_steps(W("c07_n3", "start"), W("c07_n3", "sees"), .07, .22); brake(W("c07_n4", "brakes,"), .08, 1.2)
m.chime(W("c07_n4", "laughs."), 96, .04); notif(W("c07_n4", "filmed"), .04)
ding(A("c07_news1"), .04); m.hit(W("c07_news1", "fastest"), .08)
# c08 fame
crowd(A("c08_n1"), W("c08_n1", "racing"), .03, True); engine(W("c08_n1", "simulator,"), B("c08_n1"), .04, False); ding(W("c08_n1", "seconds."), .04)
kaching(W("c08_n2", "million"), .06); crowd(W("c08_n2", "million"), W("c08_n2", "shoe"), .04, True); click(W("c08_n2", "billboards."), .1)
[beep(W("c08_n3", "flashes", 1, .2 * k), .03, 92 + (k % 3) * 2) for k in range(8)]
heart(W("c08_doctor1", "scared,")); m.hit(W("c08_doctor2", "costs"), .08); heart(W("c08_doctor2", "life"))
# c09 the cost
tick(A("c09_n1"), B("c09_n1"), .035, 1.0); crowd(A("c09_n2"), B("c09_n2"), .02); m.hit(W("c09_n2", "hates"), .06)
typing(A("c09_n3"), W("c09_n3", "lunch"), .025); ring(W("c09_n3", "phone"), W("c09_n3", "phone", 1, 1.2), .02); m.chime(W("c09_n3", "birthday."), 72, .04)
door_bang(W("c09_n4", "door")); tick(W("c09_n4", "silence"), B("c09_n4", 1.0), .03, 1.6)
# c10 Sky Loop
crowd(A("c10_n1"), B("c10_tyler3"), .04, True); chain(A("c10_n1", 1.0), W("c10_n1", "forty"), .02, .14); m.whoosh(W("c10_n1", "forty"), 1.0, .08)
[(m.whoosh(W("c10_n2", "every", 1, 2.2 * k), .8, .08), clank(W("c10_n2", "every", 1, 2.2 * k + .4), .04)) for k in range(2)]
heart(W("c10_n3", "count.")); heart(W("c10_n3", "two")); m.hit(W("c10_n3", "breaks."), .12)
laugh(A("c10_n4"), W("c10_n4", "train"), .04); chain(W("c10_n4", "train"), B("c10_n4", 4.0), .04, .14)
# c11 rescue
run_steps(A("c11_n1"), W("c11_n1", "emergency"), .08, .22); glass(W("c11_n1", "break"), .15); click(W("c11_n1", "hit"), .3); m.thump(W("c11_n1", "hit"), .3, 70)
brake(A("c11_n2"), .05, 1.5); clank(W("c11_n2", "jolt"), .2); crunch(W("c11_n2", "breaks"), .3); m.hit(W("c11_n2", "breaks"), .2)
rumble(A("c11_n3"), W("c11_n3", "clack."), .1, 40, 300, .2); clank(W("c11_n3", "clack."), .35); crowd(W("c11_n3", "omar"), B("c11_omar4"), .05)
wind(A("c11_n4"), B("c11_n7"), .04); [clank(W("c11_n4", "climb", 1, .5 * k), .02) for k in range(5)]; heart(W("c11_n4", "slip."), .4)
slowmo(A("c11_n5"), .2, 2.5); heart(W("c11_n5", "stops."), .5); heart(W("c11_n5", "falling,"), .45); heart(W("c11_n5", "hoodie."), .45)
heart(W("c11_n6", "time.")); heart(W("c11_n6", "angle.")); catch_(W("c11_n6", "wrist."), .35)
speedup(A("c11_n7", -.6), .12); m.hit(A("c11_n7"), .15); siren(W("c11_n7", "fire"), B("c11_n7"), .04); m.hit(W("c11_n7", "black."), .15)
# c12 hospital
[beep(A("c12_n1", 1.0 * k), .015, 88) for k in range(6)]; m.chime(W("c12_max5", "seconds."), 84, .04)
crowd(W("c12_n2", "friends,"), B("c12_n2"), .015); click(W("c12_n3", "letter."), .08); steps(W("c12_n3", "tyler"), B("c12_n3"), .05, .4)
m.chime(W("c12_tyler4", "thanks."), 88, .04)
# c13 cliffhanger
typing(A("c13_n1"), B("c13_n1"), .025); ding(W("c13_n2", "report"), .03); thunder(W("c13_n2", "friday."), .2)
m.hit(W("c13_omar6", "coming?"), .12); rain(A("c13_n3"), B("c13_n3", 1.0), .05); thunder(W("c13_n3", "subscribe,"), .3)
# ---------------------------------------------------------------- score (original, quiet plucked line + pad; mood per chapter)
def pad(ch, a, b, gg): n = int((b - a) * SR); s = np.arange(n) / SR; m._mus(a, lp(sum(np.sin(2 * np.pi * hz(q) * s) for q in ch), 1100) * np.minimum(1, s) * np.minimum(1, b - a - s), gg)
MOODS = {"play": ([64, 67, 71, 72, 71, 67, 69, 71, 64, 67, 72, 74, 72, 71, 69, 67], [[52, 59, 64], [48, 55, 60], [45, 52, 57], [47, 54, 59]], .30),
         "tense": ([57, 60, 64, 60, 59, 62, 65, 62, 57, 60, 64, 69, 68, 64, 62, 59], [[45, 52, 57], [46, 53, 58], [45, 52, 57], [44, 51, 56]], .32),
         "calm": ([67, 71, 74, 71, 66, 69, 72, 69, 64, 67, 71, 76, 74, 71, 67, 66], [[43, 50, 55], [42, 49, 54], [40, 47, 52], [47, 54, 59]], .46),
         "warm": ([72, 76, 79, 77, 76, 72, 74, 76, 77, 74, 72, 69, 71, 72, 74, 76], [[48, 55, 60], [53, 60, 65], [50, 57, 62], [43, 50, 55]], .42)}
CH = sorted({l["ch"] for l in G["lines"]}); c0 = lambda c: min(l["t0"] for l in G["lines"] if l["ch"] == c) - .3; c1 = lambda c: max(l["t1"] for l in G["lines"] if l["ch"] == c) + .5
for cid, mood in [("c01", "tense"), ("c02", "play"), ("c03", "tense"), ("c04", "play"), ("c05", "play"), ("c06", "play"), ("c07", "warm"), ("c08", "warm"), ("c09", "calm"), ("c10", "tense"), ("c11", "tense"), ("c12", "warm"), ("c13", "calm")]:
    a = c0(cid) + .2; b = c1(cid) - .2; mel, chs, step = MOODS[mood]; k = 0; q = a
    while q < b - .3:
        if k % 2 == 0 or mood == "play": m._mus(q, pluck(hz(mel[k % 16])), .022, .2 * (-1) ** k)
        if k % 4 == 0: m._mus(q, pluck(hz(chs[(k // 8) % 4][0]), .7), .022)
        q += step; k += 1
    q = a; i = 0
    while q < b - .5: pad(chs[i % 4], q, min(b, q + step * 8), .017); q += step * 8; i += 1
m.render(f"{D}/out/audio.wav"); print("TOTAL", round(TOTAL, 1))

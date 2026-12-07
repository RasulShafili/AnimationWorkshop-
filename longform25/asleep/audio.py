#!/usr/bin/env python3
"""asleep: voice + place beds from each shot's set, SFX cued from script words, quiet ORIGINAL plucked score + Max's 'violin' aura theme, −14 LUFS → out/audio.wav"""
import sys, os, json, numpy as np
D = "/home/rasul/Desktop/Animations/longform25/asleep"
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
        "factory_in": "hall", "crane_lab": "hall", "museum": "hall", "plaza": "crowd", "bank": "hall", "control_room": "room", "basement": "room", "contest_hall": "crowd", "vance_lab": "room", "tower_stage": "crowd", "tower_ext": "night", "broadcast": "room", "mirror_bath": "room", "car_night": "night", "stadium_dark": "crowd", "stadium_lit": "crowd", "city_dark": None, "city_lit": "night", "forest_edge": "out", "forest": "out", "forest_fire": None, "camp_lake": "night", "street_night": "night", "corner_shop": "room", "grandma_flat": "room", "bank_lobby": "hall", "vault": "hall", "tower_roof": None, "tower_dusk": None, "june_room": "night", "school_front": "out", "dust_street": "out", "limo_street": "out", "nursery": "room", "playground": "out", "highway_night": "night", "icecream_shop": "room", "cockpit": "room", "sky_night": None, "main_street": "night", "market_night": "night", "bus_station": "hall", "zoo_street": "night", "river_night": "night", "roofs_night": "night", "island_dawn": "out", "living_night": "room", "hilltop": "night"}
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
# ================= asleep cues (words checked by shlib.wi)
def humd(a, b, g_=.03):                                            # THE HUM: low beating drone from every speaker
    n = int((b - a) * SR); s = np.arange(n) / SR; e = np.minimum(1, s / .6) * np.minimum(1, (b - a - s) / .6)
    m.place(a, (np.sin(2 * np.pi * 98 * s) + .6 * np.sin(2 * np.pi * 98.7 * s) + .25 * np.sin(2 * np.pi * 196 * s)) * .35 * e, g_, 0, .3)
def snore(a, b, g_=.03, per=2.6):
    q = a
    while q < b - 1.0:
        n = int(1.0 * SR); s = np.arange(n) / SR; m.place(q, lp(m.noise(n), 260) * np.sin(np.pi * s) ** 2 * (1 + .5 * np.sin(2 * np.pi * 30 * s)), g_, rr.random() - .5, .3); q += per
def growl(t0, g_=.10, d=1.4): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, lp(m.noise(n), 300) * (1 + .7 * np.sin(2 * np.pi * 28 * s)) * np.sin(np.pi * s / d), g_, -.2, .4)
def sneeze(t0, g_=.12): whisper(t0, t0 + .5, .03); n = int(.25 * SR); s = np.arange(n) / SR; m.place(t0 + .55, bp(m.noise(n), 600, 5000) * np.exp(-s * 14), g_, 0, .3)
def plane_d(a, b, g_=.04): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, lp(m.noise(n), 220) * np.minimum(1, s / .5) * np.minimum(1, (b - a - s) / .5), g_, 0, .4)
def beeps(t0, n=3, g_=.035, note=98): [m.chime(t0 + .3 * k, note, g_) for k in range(n)]
def scoop(t0, n=5, g_=.03): [pop(t0 + .22 * k, g_, True) for k in range(n)]
# c01 cold open
m.whoosh(A("c01_n1"), .9, .06); snore(W("c01_n1", "taxi"), B("c01_n1"), .02); horn(W("c01_n1", "green"), .0); wind(A("c01_n1"), B("c01_n1"), .02)
plane_d(A("c01_n2"), W("c01_n2", "forty"), .05); snore(W("c01_n2", "passengers"), W("c01_n2", "forty"), .025); beeps(W("c01_n2", "forty"), 4, .03); heart(W("c01_n2", "dad."), .3)
run_steps(A("c01_n3"), B("c01_leo1"), .07, .26); beeps(W("c01_n3", "percent."), 2, .04, 92)
beeps(W("c01_leo1", "alive."), 2, .03, 92)
m.hit(W("c01_n4", "you."), .15); m.hit(W("c01_n4", "wrong."), .25); humd(W("c01_n4", "somebody"), B("c01_n4"), .03); heart(W("c01_n4", "waiting"), .3)
# c02 7:02 PM
tape(A("c02_n1"), .06); plane_d(W("c02_n1", "afternoon,"), W("c02_n1", "promised"), .03)
clink(W("c02_n2", "potatoes."), .03); [m.chime(W("c02_n2", "gaming,", 1, .12 * k), 84 + 3 * k, .02) for k in range(5)]
ring(W("c02_n3", "phone"), W("c02_n3", "tv"), .03); humd(W("c02_n3", "hum."), B("c02_n4"), .05); [m.chime(W("c02_n3", "winning.", 1, .1 * k), 88 + 4 * k, .025) for k in range(4)]
steps(A("c02_n4"), W("c02_n4", "mom"), .05, .45); snore(W("c02_n4", "mom"), B("c02_n5"), .03, 3.0); m.thump(W("c02_n4", "mashed"), .1, 90)
[bark(W("c02_n5", "pickle,", 1, .35 * k), .07) for k in range(5)]; humd(A("c02_n5"), B("c02_n5"), .03)
# c03 the headphones
door_bang(A("c03_n1")); snore(W("c03_n1", "mail"), B("c03_n1"), .025); humd(W("c03_n1", "radio"), B("c03_n1"), .04)
humd(W("c03_n2", "pull"), W("c03_n2", "slap"), .07); heart(W("c03_n2", "knees"), .35); m.thump(W("c03_n2", "slap"), .3, 120); click(W("c03_n2", "slap"), .2)
beeps(W("c03_n3", "eighty"), 1, .04); tick(W("c03_n3", "clock"), B("c03_n3", .6), .04, .5)
# c04 the fun hour
levelup(A("c04_n1", .2), .03); pedal(W("c04_n1", "bike"), W("c04_n1", "build"), .04); m.whoosh(W("c04_n1", "highway."), .9, .05)
scoop(W("c04_n1", "sundae"), 6); click(W("c04_n1", "note."), .1)
steps(W("c04_n2", "walk"), W("c04_n2", "score"), .05, .45); m.thump(W("c04_n2", "score"), .3, 120); swish(W("c04_n2", "goal"), .08, .5)
m.hit(A("c04_leo4"), .1); wind(W("c04_leo4", "crowd"), B("c04_leo4", .8), .03)
m.chime(W("c04_n3", "news"), 84, .03); m.chime(W("c04_n3", "news", 1, .15), 88, .03); snore(W("c04_n3", "anchor"), W("c04_n3", "map."), .03)
tagpop(W("c04_n3", "london,")); tagpop(W("c04_n3", "tokyo,")); humd(W("c04_n3", "every"), B("c04_n3"), .03)
# c05 dad
alarm(W("c05_n1", "red"), W("c05_n1", "stomach"), .008); heart(W("c05_n1", "dad."), .4); m.hit(W("c05_n1", "dad."), .15)
notif(W("c05_n2", "open")); plane_d(W("c05_n2", "flight"), B("c05_n2"), .03); tick(W("c05_n2", "fuel"), B("c05_n2", .5), .04, .5)
ring(A("c05_n3"), W("c05_n3", "video"), .035); click(W("c05_n3", "video"), .08); snore(W("c05_n3", "dad,"), B("c05_n3"), .015)
m.hit(W("c05_n4", "entire"), .2); wind(A("c05_n4"), B("c05_n4"), .03)
# c06 the heist
steps(A("c06_n1"), W("c06_n1", "moving."), .04, .5); engine(W("c06_n1", "moving."), W("c06_n1", "stops"), .05, False); brake(W("c06_n1", "stops"), .03, .9)
m.thump(W("c06_n2", "jump"), .2, 90); steps(W("c06_n2", "jump"), W("c06_n2", "gold"), .06, .3); clank(W("c06_n2", "gold"), .05); clank(W("c06_n2", "gold", 1, .8), .04)
m.thump(W("c06_n3", "steps"), .15, 90); m.hit(W("c06_n3", "victor"), .15)
stamp(W("c06_crane1", "banks"), .1); stamp(W("c06_crane1", "museum."), .1); stamp(W("c06_crane1", "airport"), .1)
m.hit(W("c06_n4", "accident."), .2); heart(W("c06_n4", "somebody"), .3); sneeze(W("c06_n4", "sneeze.", 1, -.5), .14)
run_steps(W("c06_crane2", "get"), B("c06_crane2", .6), .07, .25)
# c07 Nora
run_steps(A("c07_n1"), W("c07_n1", "hand"), .08, .25); crunch(W("c07_n1", "jump"), .12); m.whoosh(W("c07_n1", "grabs"), .5, .07); m.thump(W("c07_n1", "station."), .2, 80)
m.chime(W("c07_n2", "nora."), 88, .03); humd(W("c07_n2", "hum"), B("c07_n2"), .02)
typing(A("c07_nora1"), B("c07_nora1"), .04)
typing(A("c07_n3"), W("c07_n3", "hum"), .03); humd(W("c07_n3", "hum"), W("c07_n3", "master"), .03); m.chime(W("c07_n3", "tower,"), 96, .03)
typing(A("c07_nora2"), W("c07_nora2", "deal?"), .04); m.thump(W("c07_nora2", "deal?", 1, .2), .15, 140)
tick(W("c07_n4", "ten"), B("c07_n4"), .04, .5)
# c08 the city
engine(W("c08_n1", "fire"), W("c08_n1", "ladder"), .04, False); creak(W("c08_n1", "ladder"), .06, 1.6); wind(W("c08_n1", "roof."), B("c08_n1", .5), .04)
wind(A("c08_n2"), W("c08_n2", "zoo."), .05); snore(W("c08_n2", "driver"), W("c08_n2", "zoo."), .02); creak(W("c08_n2", "gate"), .05)
leaves(W("c08_n3", "giraffe"), .06, 1.5); [m.step(W("c08_n3", "penguins", 1, .18 * k), .025) for k in range(10)]; growl(W("c08_n3", "lion"), .12)
heart(A("c08_leo6"), .3); growl(W("c08_leo6", "pickle!"), .1, 1.0)
run_steps(A("c08_n4"), W("c08_n4", "end"), .08, .24); growl(W("c08_n4", "lion"), .1); m.thump(W("c08_n4", "end"), .25, 70)
m.thump(W("c08_n4", "throws"), .15, 120); swish(W("c08_n4", "throws"), .07); growl(W("c08_n4", "forgets"), .06, .8)
m.chime(W("c08_n5", "smiles,"), 79, .03); m.chime(W("c08_n5", "smiles,", 1, .2), 86, .03)
# c09 the tower
wind(A("c09_n1"), B("c09_n1"), .05)
m.chime(W("c09_n2", "fish"), 91, .02); growl(W("c09_n2", "lion."), .14); crowd(W("c09_n2", "scream"), W("c09_n2", "follows"), .05); run_steps(W("c09_n2", "scream"), B("c09_n2"), .07, .22)
creak(A("c09_n3"), .04); humd(W("c09_n3", "broadcasting."), B("c09_n6"), .05)
steps(A("c09_crane3"), W("c09_crane3", "late."), .05, .5)
beeps(W("c09_n4", "beep."), 2, .05, 92); heart(W("c09_n4", "understand"), .35)
run_steps(W("c09_n5", "run"), W("c09_n5", "grabs"), .08, .22); pop(W("c09_n5", "pull"), .12); m.thump(W("c09_n5", "falls"), .35, 70)
beeps(W("c09_n6", "one"), 1, .04, 90); m.chime(W("c09_n6", "zero."), 80, .04); m.whoosh(W("c09_n6", "hum"), 1.2, .06); humd(W("c09_n6", "hum"), B("c09_n7"), .09)
m.thump(W("c09_n7", "fall"), .2, 70)
# c10 Nora alone
humd(A("c10_n1"), W("c10_n2", "rips"), .05); heart(W("c10_n1", "feel"), .25); buzz(W("c10_n1", "shakes"), B("c10_n1"), .03)
creak(W("c10_n2", "pulls."), .05, 1.0); crunch(W("c10_n2", "rips"), .35); zap(W("c10_n2", "rips"), .1, .8); m.hit(W("c10_n2", "rips"), .3)
snore(A("c10_n3"), W("c10_n3", "flight"), .04, 2.2); beeps(W("c10_n3", "thirty"), 3, .03)
splash(W("c10_n4", "pours"), .12, 1.2); m.hit(W("c10_n4", "screaming."), .2)
typing(A("c10_nora3"), B("c10_nora3"), .04)
alarm(W("c10_leo8", "alarm"), B("c10_leo8"), .02)
# c11 the alarm
click(W("c11_n1", "plug"), .12); [ding(W("c11_n1", w), .03) for w in ("country.", "phone.", "tv.", "maximum.")]; click(W("c11_n1", "send."), .2)
ring(W("c11_n1", "eight"), B("c11_n1", 2.0), .05); alarm(W("c11_n1", "eight"), B("c11_n1", 2.0), .03); crowd(W("c11_n1", "ringing"), B("c11_n1", 1.5), .03)
m.thump(W("c11_n2", "head"), .3, 140); boing(W("c11_n2", "head"), .05); alarm(W("c11_n2", "fuel"), W("c11_n2", "turns"), .015); plane_d(W("c11_n2", "turns"), B("c11_n2"), .05)
crowd(W("c11_n3", "ninety"), W("c11_n3", "ivy"), .06); m.thump(W("c11_n3", "lifts"), .05, 120)
siren(W("c11_n4", "policeman"), B("c11_n4", .5), .03); clank(W("c11_n4", "handcuffed"), .04)
# c12 after
rumble(W("c12_n1", "lands"), W("c12_n1", "minutes", 2), .15); ring(W("c12_n1", "calls"), W("c12_n1", "runway."), .03); [bark(W("c12_n1", "pickle", 1, .35 * k), .06) for k in range(3)]
crowd(A("c12_n2"), W("c12_n2", "pickle"), .04, True); crunch(W("c12_n2", "eats"), .12)
engine(A("c12_n3"), B("c12_crane4"), .03, False); laugh(W("c12_n3", "laughs."), B("c12_n3", .6), .015)
m.hit(W("c12_crane4", "again."), .2); humd(W("c12_crane4", "somebody"), B("c12_crane4"), .03)
tape(W("c12_n4", "slows"), .06); humd(W("c12_n4", "voice."), B("c12_n4"), .06); m.hit(W("c12_n4", "complete."), .3)
click(W("c12_n5", "subscribe,"), .05); humd(W("c12_n5", "test"), B("c12_n5", 1.0), .03)

# ---------------------------------------------------------------- score (original, quiet plucked line + pad; mood per chapter)
def pad(ch, a, b, gg): n = int((b - a) * SR); s = np.arange(n) / SR; m._mus(a, lp(sum(np.sin(2 * np.pi * hz(q) * s) for q in ch), 1100) * np.minimum(1, s) * np.minimum(1, b - a - s), gg)
MOODS = {"play": ([64, 67, 71, 72, 71, 67, 69, 71, 64, 67, 72, 74, 72, 71, 69, 67], [[52, 59, 64], [48, 55, 60], [45, 52, 57], [47, 54, 59]], .30),
         "tense": ([57, 60, 64, 60, 59, 62, 65, 62, 57, 60, 64, 69, 68, 64, 62, 59], [[45, 52, 57], [46, 53, 58], [45, 52, 57], [44, 51, 56]], .32),
         "calm": ([67, 71, 74, 71, 66, 69, 72, 69, 64, 67, 71, 76, 74, 71, 67, 66], [[43, 50, 55], [42, 49, 54], [40, 47, 52], [47, 54, 59]], .46),
         "warm": ([72, 76, 79, 77, 76, 72, 74, 76, 77, 74, 72, 69, 71, 72, 74, 76], [[48, 55, 60], [53, 60, 65], [50, 57, 62], [43, 50, 55]], .42)}
CH = sorted({l["ch"] for l in G["lines"]}); c0 = lambda c: min(l["t0"] for l in G["lines"] if l["ch"] == c) - .3; c1 = lambda c: max(l["t1"] for l in G["lines"] if l["ch"] == c) + .5
MOOD = {"c01": "tense", "c02": "calm", "c03": "tense", "c04": "play", "c05": "calm", "c06": "tense", "c07": "play", "c08": "play", "c09": "tense", "c10": "tense", "c11": "warm", "c12": "warm"}
for cid, mood in [(c, MOOD[c]) for c in CH if c in MOOD]:
    a = c0(cid) + .2; b = c1(cid) - .2; mel, chs, step = MOODS[mood]; k = 0; q = a
    while q < b - .3:
        if k % 2 == 0 or mood == "play": m._mus(q, pluck(hz(mel[k % 16])), .022, .2 * (-1) ** k)
        if k % 4 == 0: m._mus(q, pluck(hz(chs[(k // 8) % 4][0]), .7), .022)
        q += step; k += 1
    q = a; i = 0
    while q < b - .5: pad(chs[i % 4], q, min(b, q + step * 8), .017); q += step * 8; i += 1
m.render(f"{D}/out/audio.wav"); print("TOTAL", round(TOTAL, 1))

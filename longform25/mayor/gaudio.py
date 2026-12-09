#!/usr/bin/env python3
"""invisible audio: voice (constant) + beds from each shot's set + SFX cued from script words + light ORIGINAL plucked score
per chapter mood (bed well under the voice, IFNation stems) → out/audio.wav"""
import sys, os, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/home/rasul/Desktop/Animations/longform/ai-takeover/tools"); sys.path.insert(0, D)
from audio_lib import Mix, SR, hz, lp, bp, hp
import gcore as gc
gc.load_shots(); G = gc.G; TOTAL = G["total"]; LN = gc.LN
m = Mix(int(TOTAL * 30) + 60, seed=21); N = m.N; t = m.t; rr = np.random.default_rng(5); nz = lambda: m.noise(N)
for l in G["lines"]:
    if os.path.exists(f"{D}/vo16/{l['id']}.wav"): m.voice(f"{D}/vo16/{l['id']}.wav", l["t0"] * 30, 1.0)
W = lambda lid, word=None, n=1, d=0.: gc.tw(lid, word, n) + d
A = lambda lid, d=0.: LN[lid]["t0"] + d
B = lambda lid, d=0.: LN[lid]["t1"] + d
# ---- beds from shot sets
KIND = {"kitchen_base": "room", "park_living": "room", "park_living_tv": "room", "park_living_tv_clean": "room", "leo_room": "room",
        "guest_room": "room", "maple_museum": "room", "bedroom": "room", "hospital": "room", "bedroom_night": "night",
        "kitchen_night_base": "night", "museum_night": "night", "leo_window_night": "night", "park_living_night": "night",
        "hallway": "hall", "school_gate": "out", "maple_street_day": "out", "news_street": "out", "street": "out",
        "maple_street_night_blank": "crowd", "lawn_at_night": "crowd"}
SH = []
for k, (st, s_, nm) in enumerate(gc.SHOTS):
    en = gc.SHOTS[k + 1][0] if k + 1 < len(gc.SHOTS) else TOTAL; s = s_["set"]
    SH.append((st, en, KIND.get(s, "room") if isinstance(s, str) else ("crowd" if s else None)))
def curve(kind):
    tt, v = [0.], [0.]
    for a, b, s in SH: on = 1. if s == kind else 0.; tt += [a + .02, b - .02]; v += [on, on]
    return np.interp(t, tt, v)
out = lambda: bp(nz(), 120, 1100) * .5 + bp(nz(), 2500, 7000) * .1
m.bed(out(), curve("out"), .022, .25, out()); room = lambda: lp(nz(), 380); m.bed(room(), curve("room"), .016, .25, room())
night = lambda: lp(nz(), 300); m.bed(night(), curve("night"), .014, .25, night())
hall = lambda: bp(nz(), 200, 1500) * (.75 + .25 * np.sin(2 * np.pi * .4 * t)); m.bed(hall(), curve("hall"), .014, .3, hall())
crowdb = lambda: bp(nz(), 250, 2400) * (.8 + .2 * np.sin(2 * np.pi * .7 * t)); m.bed(crowdb(), curve("crowd"), .03, .3, crowdb())
eo, en_ = curve("out"), curve("night")
for k in range(int(TOTAL * 1.2)):
    q = rr.random() * TOTAL; i = min(N - 1, int(q * SR))
    if rr.random() < eo[i] * .5: m.chime(q, 93 + rr.integers(0, 8), .006 + .004 * rr.random())
    if rr.random() < en_[i] * .7: n = int(.12 * SR); s = np.arange(n) / SR; m.place(q, np.sin(2 * np.pi * 4300 * s) * (np.sin(2 * np.pi * 40 * s) > 0) * np.exp(-s * 12), .005, rr.random() - .5, .2)
# ---- atoms
def click(t0, g_=.13): n = int(.05 * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 1500, 6000) * np.exp(-s * 120), g_)
def crowd(a, b, g_=.05, cheer=False):
    if b - a < .5: print("  crowd too short", round(a, 2), round(b, 2)); b = a + 1.5
    n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 250, 2200 if not cheer else 4000) * (.7 + .3 * np.sin(2 * np.pi * 1.3 * s)) * np.minimum(1, s / .3) * np.minimum(1, (b - a - s) / .4), g_, 0, .4)
def laugh(a, b, g_=.05): crowd(a, b, g_, True)
def steps(a, b, g_=.06, step=.3):
    q = a
    while q < b: m.step(q, g_); q += step
def ding(t0, g_=.05, note=88): m.chime(t0, note, g_); m.chime(t0 + .12, note + 7, g_ * .8)
def notif(t0, g_=.05): m.chime(t0, 91, g_); m.chime(t0 + .09, 96, g_)
def kaching(t0, g_=.06): click(t0, .1); m.chime(t0 + .05, 100, g_); m.chime(t0 + .12, 105, g_)
def tick(a, b, g_=.04, step=1.):
    q = a
    while q < b: click(q, g_); q += step
def shimmer(t0, g_=.05): [m.chime(t0 + .05 * k, 84 + (k * 5) % 24, g_ * (1 - k / 14)) for k in range(12)]
def hiss(a, b, g_=.04): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, bp(m.noise(n), 1500, 8000) * np.minimum(1, s / .2) * np.minimum(1, (b - a - s) / .3), g_, 0, .3)
def alarm(a, b, g_=.03):
    q = a
    while q < b: n = int(.25 * SR); s = np.arange(n) / SR; m.place(q, np.sign(np.sin(2 * np.pi * 3100 * s)) * .3, g_, 0, .1); q += .5
def engine(a, b, g_=.04): n = int((b - a) * SR); s = np.arange(n) / SR; m.place(a, np.sign(np.sin(2 * np.pi * 70 * s)) * .3 * np.minimum(1, s / .3) * np.minimum(1, (b - a - s) / .3), g_, .3, .2)
def blow(t0, g_=.06, d=.9): n = int(d * SR); s = np.arange(n) / SR; m.place(t0, bp(m.noise(n), 300, 2500) * np.sin(np.pi * s / d), g_, 0, .2)
def heart(t0, g_=.3): m.thump(t0, g_, 50); m.thump(t0 + .22, g_ * .7, 50)
def knit(a, b, g_=.03):
    q = a
    while q < b: click(q, g_); click(q + .18, g_ * .7); q += .7
# ---- cues (invisible)
[click(W("c01_n1", w), .1) for w in ("One", "plate")]; click(W("c01_n1", "One", 2), .1); click(W("c01_n1", "One", 3), .1)
steps(A("c01_n2"), W("c01_n2", "Well,"), .05, .35); m.whoosh(W("c01_n2", "jump"), .4, .05); m.thump(W("c01_n2", "wags."), .1, 160)
click(W("c02_n2", "spoon"), .1); m.whoosh(W("c02_n2", "floating."), .5, .04)
[click(W("c02_n3", "playing", 1, .14 * k), .06) for k in range(10)]; steps(W("c02_n3", "walks"), W("c02_n3", "He"), .04, .4)
m.thump(W("c02_n7", "drops"), .2, 120); click(W("c02_n7", "drops", 1, .06), .15)
m.whoosh(W("c02_n8", "ceiling"), .5, .05)
[m.thump(W("c02_n9", "basketball", 1, .45 * k), .1, 150) for k in range(4)]; m.whoosh(W("c02_n9", "opens"), .7, .03); m.thump(W("c02_n9", "closes"), .2, 110)
shimmer(W("c02_n11", "compliment."), .03); heart(W("c02_n13", "Nobody"), .2)
m.whoosh(W("c03_n2", "floating"), .6, .05); notif(W("c03_n2", "posts"), .04)
[notif(W("c03_n3", "four", 1, .25 * k), .03) for k in range(6)]; engine(W("c03_n3", "news"), B("c03_n3", .5), .02); crowd(W("c03_n3", "news"), B("c03_n3"), .03)
click(W("c03_n4", "stops"), .1)
m.chime(W("c03_n6", "note"), 60, .07); m.chime(W("c03_n6", "Two"), 60, .05); crowd(W("c03_n6", "Two"), B("c03_n6"), .05, True)
[click(W("c03_n7", "spell", 1, .2 * k), .08) for k in range(5)]; ding(W("c03_n7", "pizza", 2), .04); crowd(W("c03_n7", "loses"), B("c03_n7", .8), .05, True)
kaching(W("c03_n8", "sell"), .04); kaching(W("c03_n8", "forty"), .05)
steps(A("c03_n11"), W("c03_n11", "Nine"), .05, .35); tick(W("c03_n12", "machine"), W("c03_n12", "Because"), .03, .5)
heart(W("c03_n13", "hurt."), .3)
[m.thump(W("c04_n1", "shake", 1, .1 * k), .12, 100) for k in range(5)]
m.whoosh(W("c04_n2", "falls."), .6, .07); m.hit(W("c04_n2", "down."), .12); m.thump(W("c04_n2", "down."), .4, 70); heart(W("c04_n2", "sound"), .25)
[notif(W("c04_n4", "morning,", 1, .3 * k), .03) for k in range(3)]
notif(W("c05_n2", "find"), .04); [click(W("c05_n3", "film", 1, .25 * k), .08) for k in range(4)]; m.thump(W("c05_n3", "egged."), .15, 150)
[m.thump(W("c05_n5", "knocks", 1, .25 * k), .2, 180) for k in range(3)]
kaching(W("c06_n2", "Twenty"), .04); steps(A("c06_n3"), W("c06_n3", "One"), .04, .4); m.thump(W("c06_n4", "door", 2), .15, 110)
click(W("c06_n5", "coupon"), .1); heart(W("c06_mia1", "brother."), .2)
[click(W("c07_n2", "Four", 1, .3 * k), .08) for k in range(4)]; click(W("c07_n2", "puts"), .12)
crowd(W("c07_n3", "sings"), W("c07_n3", "Nobody"), .04, True)
crowd(A("c08_n2"), B("c08_host1"), .07); tick(W("c08_n2", "giant"), B("c08_n2"), .03, 1.); crowd(A("c08_host1"), B("c08_host1", .6), .08, True)
tick(A("c08_n5"), B("c08_crowd1"), .05, 1.); crowd(A("c08_crowd1"), B("c08_crowd1"), .1, True); heart(W("c08_n6", "hands"), .25)
steps(W("c08_n6", "walk"), W("c08_n6", "lights."), .06, .35); m.whoosh(W("c08_n6", "lights."), .6, .05)
crowd(A("c08_theo1"), B("c08_n9"), .08, True); click(W("c08_n10", "crayon."), .1); shimmer(W("c08_n10", "Giant"), .06)
m.thump(W("c08_n12", "drops"), .2, 130); click(W("c08_n12", "glasses"), .1)
m.chime(W("c08_n13", "zero."), 72, .05); m.chime(W("c08_n13", "zero.", 1, .4), 84, .04)
crowd(W("c09_n3", "famous"), W("c09_n3", "The"), .03); [m.thump(W("c09_n4", "knocks", 1, .25 * k), .15, 180) for k in range(3)]
[click(W("c10_n1", "One", 1 + k), .1) for k in range(4)]; ding(W("c10_n1", "fifth."), .04)
# ---- score: light plucked cartoon underscore, one mood per chapter (original)
def pluck(f, d=.5): n = int(d * SR); s = np.arange(n) / SR; return sum(a * np.sin(2 * np.pi * f * k * s) * np.exp(-s * (6 + 3 * k)) for k, a in ((1, 1), (2, .35), (3, .15))) * np.minimum(1, s / .004)
def pad(ch, a, b, gg): n = int((b - a) * SR); s = np.arange(n) / SR; m._mus(a, lp(sum(np.sin(2 * np.pi * hz(q) * s) for q in ch), 1100) * np.minimum(1, s) * np.minimum(1, b - a - s), gg)
MOODS = {"play": ([65, 69, 72, 74, 72, 69, 70, 72, 65, 69, 74, 77, 76, 74, 72, 69], [[53, 60, 65], [50, 57, 62], [46, 53, 58], [48, 55, 60]], .25),
         "tense": ([62, 65, 69, 65, 64, 67, 70, 67, 62, 65, 69, 74, 73, 69, 67, 64], [[50, 57, 62], [46, 53, 58], [50, 57, 62], [49, 56, 61]], .34),
         "sad": ([69, 72, 76, 72, 67, 71, 74, 71, 65, 69, 72, 77, 76, 72, 69, 67], [[45, 52, 57], [43, 50, 55], [41, 48, 53], [40, 47, 52]], .5),
         "warm": ([72, 76, 79, 77, 76, 72, 74, 76, 77, 74, 72, 69, 71, 72, 74, 76], [[48, 55, 60], [53, 60, 65], [50, 57, 62], [43, 50, 55]], .42)}
MOOD = {"c01": "warm", "c02": "play", "c03": "play", "c04": "tense", "c05": "tense", "c06": "sad", "c07": "sad", "c08": "tense", "c09": "warm", "c10": "warm"}
GAIN = {"play": .02, "tense": .014, "sad": .016, "warm": .018}
CH = sorted({l["ch"] for l in G["lines"]}); c0 = lambda c: min(l["t0"] for l in G["lines"] if l["ch"] == c) - .3; c1 = lambda c: max(l["t1"] for l in G["lines"] if l["ch"] == c) + .5
for cid in CH:
    mood = MOOD[cid]; a = c0(cid) + .2; b = c1(cid) - .2; mel, chs, step = MOODS[mood]; k = 0; q = a; g = GAIN[mood]
    if cid == "c08": b = W("c08_n6", "hands") - .2                          # music stops when Leo lifts his hands → warm from Mia
    while q < b - .3:
        if k % 2 == 0 or mood == "play": m._mus(q, pluck(hz(mel[k % 16])), g, .2 * (-1) ** k)
        if k % 4 == 0: m._mus(q, pluck(hz(chs[(k // 8) % 4][0]), .7), g)
        q += step; k += 1
    q = a; i = 0
    while q < b - .5: pad(chs[i % 4], q, min(b, q + step * 8), g * .8); q += step * 8; i += 1
a = A("c08_mia1"); b = B("c08_n13", 1); mel, chs, step = MOODS["warm"]; q = a; k = 0
while q < b: m._mus(q, pluck(hz(mel[k % 16])), .02, 0); q += step; k += 1
m.render(f"{D}/out/audio.wav"); print("TOTAL", round(TOTAL, 1))

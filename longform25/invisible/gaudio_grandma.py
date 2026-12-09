#!/usr/bin/env python3
"""grandma audio: voice (constant) + place beds from each shot's set + SFX cued from script words + light ORIGINAL plucked score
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
KIND = {"kitchen": "room", "living_room": "room", "bedroom": "room", "bedroom_night": "night", "hospital": "room", "white_d": None,
        "classroom": "hall", "hallway": "hall", "cafeteria": "hall", "street": "out", "school_gate": "out", "park": "out", "street_night": "night",
        "tv_studio": "room", "stadium_x": "crowd"}
SH = []
for k, (st, s_, nm) in enumerate(gc.SHOTS):
    en = gc.SHOTS[k + 1][0] if k + 1 < len(gc.SHOTS) else TOTAL; s = s_["set"]
    SH.append((st, en, KIND.get(s, "crowd") if isinstance(s, str) else ("crowd" if s else None)))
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
# ---- cues
blow(W("c02_n4", "blows."), .08); ding(W("c02_n4", "Every"), .03, 84); alarm(W("c02_n3", "smoke"), B("c02_n3"), .025)
m.thump(W("c02_n5", "drops"), .3, 120); click(W("c02_n5", "drops", 1, .05), .2)
laugh(W("c01_n2", "explodes."), B("c01_n2", -1.5), .06); m.thump(W("c01_n2", "falls"), .2, 90); m.whoosh(W("c01_n2", "slide"), .5, .05)
shimmer(W("c01_n3", "Brand"), .04)
knit(W("c02_n1", "knits."), B("c02_n1"), .03)
steps(A("c03_n1", 1.0), W("c03_n1", "Then"), .06, .22); engine(W("c03_n1", "beats"), B("c03_n1"), .03); m.whoosh(W("c03_n1", "cartwheel."), .5, .06)
[notif(W("c03_n3", "eleven", 1, .3 * k), .03) for k in range(4)]
m.thump(W("c03_n7", "pudding", 1), .15, 140); ding(W("c03_n7", "sorry."), .02, 76)
click(W("c03_n8", "bobby"), .12); m.thump(W("c03_n8", "opens"), .25, 90); [m.thump(W("c03_n9", "Free", 1, .12 * k), .08, 160) for k in range(6)]
steps(W("c03_n9", "tag"), W("c03_n9", "Grandma"), .05, .2); shimmer(W("c03_n10", "magic."), .03)
laugh(W("c04_n1", "cartwheel"), W("c04_n1", "It", 2), .02); [notif(W("c04_n1", "two", 1, .25 * k), .03) for k in range(6)]
engine(A("c04_n2"), W("c04_n2", "A"), .025); [click(W("c04_n2", "reporter", 1, .3 * k), .05) for k in range(4)]
ding(W("c04_n3", "high."), .03, 70)
[kaching(W("c04_n6", "eleven", 1, .25 * k), .03) for k in range(4)]; crowd(A("c04_n6"), W("c04_n6", "By"), .04)
[kaching(W("c04_n8", "nine", 1, .2 * k), .03) for k in range(5)]
heart(W("c04_n9", "laughing."), .25)
hiss(A("c05_n1"), B("c05_pell1"), .012); heart(W("c05_n2", "Nothing"), .2)
[click(W("c06_n1", "delete", 1, .4 * k), .08) for k in range(4)]; click(W("c06_n1", "TV."), .2)
engine(W("c06_n2", "bus."), B("c06_n2", .5), .03); click(W("c06_n4", "book"), .15); kaching(W("c06_n4", "One"), .05); crowd(W("c06_n4", "Forty"), B("c06_n4"), .04, True)
m.thump(W("c06_n5", "closes"), .25, 110); knit(W("c06_n5", "Click."), B("c06_n5", 1.5), .04)
heart(W("c07_ruby3", "down."), .25); tick(A("c07_n3"), B("c07_n3"), .03, 1.)
m.hit(W("c07_n5", "lie."), .08); m.thump(W("c07_mom1", "show."), .1, 100)
laugh(W("c07_n6", "laughs"), W("c07_n6", "So"), .04)
tick(A("c08_n1"), B("c08_n2"), .02, 1.); [notif(W("c08_n2", "Eleven", 1, .3 * k), .02) for k in range(3)]
m.chime(W("c08_n2b", "rings"), 79, .04); click(W("c08_n2b", "declines."), .15)
m.whoosh(W("c08_n3", "falls"), .4, .05); m.thump(W("c08_n3", "head."), .15, 150)
heart(W("c08_n5", "left."), .3); steps(W("c08_n6", "run."), B("c08_n6", 3), .07, .26)
crowd(A("c09_n1"), B("c09_n2"), .07, True); crowd(A("c09_host1"), B("c09_n3"), .1, True)
tick(W("c09_n3", "clock"), B("c09_n4"), .04, 1.); heart(W("c09_n3", "doesn't"), .3)
crowd(A("c09_n4"), B("c09_n5"), .04); m.hit(W("c09_leo4", "Light"), .1)
[click(W("c09_n6", "three", 1, .5 * k), .1) for k in range(3)]; tick(W("c09_n6", "quiet."), W("c09_crowd1"), .05, 1.)
crowd(A("c09_crowd1"), B("c09_crowd1"), .08, True); tick(A("c09_n8"), B("c09_leo5"), .05, 1.)
blow(W("c09_n9", "blow."), .1); m.chime(W("c09_n9", "midnight."), 72, .06); m.chime(W("c09_n9", "midnight.", 1, .4), 84, .05)
shimmer(W("c09_n9", "midnight.", 1, .6), .07); m.whoosh(W("c09_n9", "midnight.", 1, .6), .9, .06)
crowd(A("c09_n10"), B("c09_n10", 1), .12, True)
kaching(W("c10_n1", "refunded."), .03); steps(W("c10_n1", "walks"), B("c10_n1"), .04, .5); engine(A("c10_n2"), B("c10_n2"), .02)
laugh(W("c10_n7", "laughs."), W("c10_n7", "So"), .05)
# ---- score: light plucked cartoon underscore, one mood per chapter (original)
def pluck(f, d=.5): n = int(d * SR); s = np.arange(n) / SR; return sum(a * np.sin(2 * np.pi * f * k * s) * np.exp(-s * (6 + 3 * k)) for k, a in ((1, 1), (2, .35), (3, .15))) * np.minimum(1, s / .004)
def pad(ch, a, b, gg): n = int((b - a) * SR); s = np.arange(n) / SR; m._mus(a, lp(sum(np.sin(2 * np.pi * hz(q) * s) for q in ch), 1100) * np.minimum(1, s) * np.minimum(1, b - a - s), gg)
MOODS = {"play": ([65, 69, 72, 74, 72, 69, 70, 72, 65, 69, 74, 77, 76, 74, 72, 69], [[53, 60, 65], [50, 57, 62], [46, 53, 58], [48, 55, 60]], .25),
         "tense": ([62, 65, 69, 65, 64, 67, 70, 67, 62, 65, 69, 74, 73, 69, 67, 64], [[50, 57, 62], [46, 53, 58], [50, 57, 62], [49, 56, 61]], .34),
         "sad": ([69, 72, 76, 72, 67, 71, 74, 71, 65, 69, 72, 77, 76, 72, 69, 67], [[45, 52, 57], [43, 50, 55], [41, 48, 53], [40, 47, 52]], .5),
         "warm": ([72, 76, 79, 77, 76, 72, 74, 76, 77, 74, 72, 69, 71, 72, 74, 76], [[48, 55, 60], [53, 60, 65], [50, 57, 62], [43, 50, 55]], .42)}
MOOD = {"c01": "play", "c02": "warm", "c03": "play", "c04": "play", "c05": "tense", "c06": "tense", "c07": "sad", "c08": "sad", "c09": "tense", "c10": "warm"}
GAIN = {"play": .02, "tense": .014, "sad": .016, "warm": .018}
CH = sorted({l["ch"] for l in G["lines"]}); c0 = lambda c: min(l["t0"] for l in G["lines"] if l["ch"] == c) - .3; c1 = lambda c: max(l["t1"] for l in G["lines"] if l["ch"] == c) + .5
for cid in CH:
    mood = MOOD[cid]; a = c0(cid) + .2; b = c1(cid) - .2; mel, chs, step = MOODS[mood]; k = 0; q = a; g = GAIN[mood]
    if cid == "c09": b = W("c09_n9", "midnight.") - .2                        # silence before the wish → warm after
    while q < b - .3:
        if k % 2 == 0 or mood == "play": m._mus(q, pluck(hz(mel[k % 16])), g, .2 * (-1) ** k)
        if k % 4 == 0: m._mus(q, pluck(hz(chs[(k // 8) % 4][0]), .7), g)
        q += step; k += 1
    q = a; i = 0
    while q < b - .5: pad(chs[i % 4], q, min(b, q + step * 8), g * .8); q += step * 8; i += 1
a = W("c09_n9", "midnight.", 1, .8); b = B("c09_oldjune2", 1); mel, chs, step = MOODS["warm"]; q = a; k = 0
while q < b: m._mus(q, pluck(hz(mel[k % 16])), .02, 0); q += step; k += 1
m.render(f"{D}/out/audio.wav"); print("TOTAL", round(TOTAL, 1))

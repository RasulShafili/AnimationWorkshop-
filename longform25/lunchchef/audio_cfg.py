"""Lunchchef sound. All times are seconds on the real voice timeline."""
import json
from pathlib import Path
from functools import lru_cache

import numpy as np
from scipy.signal import butter, resample_poly, sosfilt
from filmkit import audio, film

F = film.current()
SR = audio.SR
timeline = json.loads((F.out / "global.json").read_text())
L = {l["id"]: l for l in timeline["lines"]}
CUES, BED = {}, {}


def at(key, token=None):
    if not token:
        return L[key]["t0"]
    return next(a for a, b, w in L[key]["words"] if w.lower().strip(".,?!'\"") == token)


def holds():
    yield L["c05_b2"]["words"][-1][1], at("c05_n3") + .6
    yield at("c07_n10"), at("c07_o1")
    yield at("c10_b2"), at("c10_n11")
    yield at("c11_n1"), at("c11_n1", "spoon")
    yield at("c12_n3"), at("c12_n5", "rings")


def music(put):
    score = F.cfg["audio"]["score"]
    tune = score[0]["tune"]
    # Long third and sixth syllables. Leave a breath between question and reply.
    beats = [0, 1, 2, 4, 6, 7, 9, 10, 11, 13]
    for p in score:
        mode = p.get("mode", "piano")
        i = p.get("skip", 0)
        step = p["step"]
        start = at(p["first"], p.get("word"))
        if mode == "cut":
            start = at(p["last"]) - 4.65 * step
        for j in range(i, min(9, i+p.get("count", 9))):
            when = start + (beats[j]-beats[i])*step
            hum = mode in ("solo", "choir")
            dur = (beats[j+1]-beats[j])*step+.055 if hum else 1.65
            if mode == "cut":
                dur = min(dur, at(p["last"])-when)
            assert 60 <= when < when+dur <= timeline["total"]-60
            yield_note(put, when, dur, tune[j], mode)


def yield_note(put, when, dur, note, mode):
    """Filmkit Mix.score partials, sustained and slightly detuned for closed-mouth humming."""
    t = np.arange(round(SR*dur), dtype="f")/SR
    f = 440*2**((note-69)/12)
    if mode in ("solo", "choir"):
        choir = mode == "choir"
        x = np.zeros((len(t), 2), "f")
        for k in (range(-3, 4) if choir else [0]):
            phase = 2*np.pi*((f if choir else f/2)*(1+.003*k)*t +
                             .031*np.sin(2*np.pi*(4.6+.17*k)*t+k))
            y = np.sin(phase)+.34*np.sin(2*phase)+.12*np.sin(3*phase)
            x += np.column_stack((y*(1-k*.14), y*(1+k*.14)))
        x *= .006 if choir else .018
        audio.fade(x, .084)
    else:
        x = sum(g*np.sin(2*np.pi*f*r*t)*np.exp(-t/d)
                for r,d,g in ((1,.52,.026),(2,.27,.009),(3.01,.16,.004)))
        pan = .17 if mode == "answer" else -.07
        x = audio.fade(np.column_stack((x*(1-pan), x*(1+pan))), .026)
    put("beds", when, x, f"{mode} {note}")


# source, speed %, lowpass Hz, target RMS, maximum length
FX = {
    "spoon": ("plate_set", 116, 4600, .014, .39),
    "rim": ("click_metal", 72, 2500, .009, .32),
    "roll": ("wood_rattle", 124, 2100, .009, .33),
    "catch": ("click_metal", 85, 3200, .009, .18),
    "press": ("click_metal", 112, 3600, .012, .19),
    "tape": ("paper_rip", 134, 3000, .007, .23),
    "buzz": ("phone_buzz", 92, 790, .014, .59),
    "pocket": ("cloth_move", 126, 2200, .008, .31),
    "open": ("click_metal", 68, 1160, .005, .16),
    "rail": ("wood_rattle", 52, 730, .005, .23),
    "page": ("paper_page", 93, 3100, .009, .6),
    "foot": ("step_snow_walk", 96, 2600, .009, 1.9),
    "slam": ("door_close_wood", 107, 1700, .011, .47),
    "ball": ("ball_bounce", 90, 1900, .012, .5),
}
for color, speed in dict(joy=115, sleepy=79, wasp=141, annoyed=128, calm=91,
                         brave=106, missing=86, love=122, sad=70).items():
    FX[color] = ("steam_hiss", speed, 2450, .009, .73)

ROOM = {
    "room": ("bed_wind_soft", 430, .0033),
    "night": ("bed_wind_soft", 295, .0022),
    "snow": ("bed_wind_soft", 1020, .0047),
    "hall": ("bed_cafeteria", 1050, .00155),
    "stands": ("bed_crowd_out", 800, .00135),
    "motor": ("bed_engine", 450, .004),
    "train": ("bed_engine", 680, .006),
}


@lru_cache(None)
def source(name):
    if name in ROOM:
        key, cutoff, rms = ROOM[name]
        x = audio.recording(key, ambient=True)
    else:
        key, speed, cutoff, rms, seconds = FX[name]
        x = resample_poly(audio.recording(key), 100, speed, axis=0)[:round(seconds*SR)]
    x = sosfilt(butter(2, cutoff, fs=SR, output="sos"), x, axis=0).astype("f")
    if name not in ROOM:
        audio.fade(x, .14 if key == "steam_hiss" else .012)
    x *= min(rms/audio.rms(x), .11/np.abs(x).max())
    return x


def spots():
    for ch in range(2, 14):
        t = at(f"c{ch:02}_n1")-.4
        yield t, "roll"
        yield t+.21, "catch"
    for key, word, sound, delay in [
        ("c01_n1","dancing","joy",0), ("c02_n1","football","ball",.2),
        ("c02_n2","dishes","spoon",0), ("c02_n3","spoon","rim",0),
        ("c02_n5","spoon","spoon",0), ("c03_n2","bite","sleepy",.4),
        ("c03_n3","eats","wasp",.4), ("c03_n4","toast","annoyed",.4),
        ("c03_n6","porridge","calm",.4), ("c03_n7","pasta","brave",.4),
        ("c03_n9","seconds","brave",.55), ("c03_n11","bowls","missing",.4),
        ("c04_n4","slice","joy",.4), ("c04_n6","custard","love",.4),
        ("c05_n4","fork","spoon",0), ("c05_n4","chin","sad",0),
        ("c05_n10","bench","rim",0), ("c07_n3","rings","buzz",0),
        ("c07_n7","plate","spoon",0), ("c07_n12","plate","spoon",.12),
        ("c08_n3","cups","spoon",0), ("c08_n6","folder","page",0),
        ("c08_n9","spoon","pocket",0), ("c08_n10","rings","buzz",0),
        ("c09_n8","ring","rim",0), ("c09_n9","snow","foot",0),
        ("c09_n10","step","catch",0), ("c10_n5","stir","rim",0),
        ("c10_n6","it","sad",.4), ("c11_n1","spoon","spoon",.05),
        ("c11_n1","all","rim",.15), ("c11_n2","wave","sad",0),
        ("c11_n7","folder","page",0), ("c11_n7","calls","open",.1),
        ("c11_n8","spoon","rim",.1), ("c12_n1","run","foot",0),
        ("c12_n5","rings","buzz",.04), ("c12_o2","half","sad",.4),
        ("c13_n5","love","love",0), ("c13_n9","forks","spoon",0),
    ]:
        yield at(key, word)+delay, sound
    for d in (0,.33,.64,.98):
        yield at("c03_n4","slams")+d, "slam"
    for k,w in [("c03_n5","maker"),("c03_n5","sleepy"),("c03_n5","brave"),
                ("c03_n5","wasp"),("c06_n2","label"),("c07_n8","label")]:
        t = at(k,w)
        yield t,"press"
        yield t+.14,"tape"
    for d in (0,1.38,2.56,3.23,4.15,4.62,5.21,5.56,6.08,6.35):
        t = at("c11_n3","phone")+d
        yield t-.14,"pocket"
        yield t,"open"


def ambience():
    # Changes of room tone and extra layers, both end-exclusive.
    changes = "01_n1:room 04_n3:snow 04_n7:room 05_n7:motor 05_n9:room 06_n1:night 06_n6:room 07_n1:snow 07_n3:room 07_n8:snow 08_n1:room 08_n7:snow 09_n1:night 09_n9:snow 10_n1:snow 12_n1:motor 12_n2:snow 13_n1:room"
    points = [(at("c"+s.split(":")[0]), s.split(":")[1]) for s in changes.split()]
    points[0] = (0, "room")
    for (t,name),(end,_) in zip(points, points[1:]+[(timeline["total"],None)]):
        yield t,end,name
    for k,end,name in [
        ("01_n1","01_n5","hall"), ("02_n4","02_b1","hall"),
        ("03_n9","03_a1","hall"), ("04_n1","04_n4","stands"),
        ("05_n3","05_n5","hall"), ("06_n8","06_n9","stands"),
        ("10_n1","10_b1","stands"), ("10_n4","10_n6","stands"),
        ("11_n2","11_n8","stands"), ("12_n2","12_n3","train"),
        ("12_o1","12_n6","train"), ("12_n8","12_o3","train"),
        ("13_n2","13_n3","motor"), ("13_n6","13_n7","train"),
        ("13_n9","13_n11","hall")]:
        yield at("c"+k),at("c"+end),name


def design(m, offset=0):
    """Same write path for full mix and independent, sample-aligned review windows."""
    end = offset+len(m.voice)/SR

    def put(bus, t, x, name):
        if t < end and t+len(x)/SR > offset:
            m.add(getattr(m, bus), t-offset, x)
            if t >= offset:
                m.cues.append((round(t, 3), name))

    for a,b,name in ambience():
        if a >= end or b <= offset:
            continue
        # Loop in bounded blocks even during the full feature write.
        for t in np.arange(a,b,13.7):
            if t >= end or t+14 <= offset:
                continue
            x = audio.loop(source(name), round(min(14,b-t)*SR))
            put("beds", t, audio.fade(x, .3), name)
        if name == "train":
            for t in np.arange(a+.18,b-.49,1.24):
                for d in (0,.29):
                    put("foley", t+d, source("rail"), "rail")
    for t,name in spots():
        if offset-2 <= t < end:
            put("foley", t, source(name), name)
    music(put)
    for a,b in holds():
        for bus in (m.beds, m.foley):
            i,j = round((a-offset)*SR), round((b-offset)*SR)
            n = round(.17*SR)
            if i-n >= len(bus) or j+n <= 0:
                continue
            lo,hi = max(0,i-n),min(len(bus),j+n)
            k = np.arange(lo,hi)
            bus[lo:hi] *= (np.maximum(0,np.maximum(i-k,k-j))/n)[:,None]


_original = getattr(audio.Mix.write, "_lc_original", audio.Mix.write)


def write(m, key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m, key)


if F.dir == Path(__file__).resolve().parent:
    write._lc_original = _original
    audio.Mix.write = write

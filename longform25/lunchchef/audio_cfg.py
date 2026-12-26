"""Lunchchef sound. All times are seconds on the real voice timeline."""
import json
from pathlib import Path
from functools import lru_cache

import numpy as np
from scipy.signal import butter, resample_poly, sosfilt
from filmkit import audio, film, core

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
        start = at(p["first"], p.get("word"))
        if mode == "warm":
            # Four statements across the parcels, reply, board and seat.
            # Return to a single resolving D before the last line.
            stop = min(L[p["last"]]["t1"], timeline["total"]-5.2)
            step = (stop-start)/52
            bass = ({0:0, 4:4, 6:1, 8:0}, {0:2, 3:1, 4:4, 6:1, 8:0},
                    {0:0, 3:1, 4:4, 6:1, 8:0}, {0:0, 4:4, 6:1})
            for rep, roots in enumerate(bass):
                for j, pos in enumerate(beats[:-1]):
                    when = start+(13*rep+pos)*step
                    yield_note(put, when, min(2.65,stop-when), tune[j], mode)
                    if j in roots:
                        root = roots[j]
                        yield_note(put, when, min(3.3,stop-when), tune[root]-12, "bass")
            continue
        step = p["step"]
        if mode == "cut":
            start = at(p["last"]) - 4.65 * step
        for j in range(i, min(9, i+p.get("count", 9))):
            when = start + (beats[j]-beats[i])*step
            hum = mode in ("solo", "choir")
            dur = (beats[j+1]-beats[j])*step+.055 if hum else 1.65
            if mode == "cut":
                dur = min(dur, at(p["last"])-when)
            assert 5 <= when < when+dur <= timeline["total"]-5
            yield_note(put, when, dur, tune[p.get("order", range(9))[j]], mode)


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
    elif mode in ("warm", "bass", "pluck"):
        pluck = mode == "pluck"
        decay = .39 if pluck else 1.06
        phase = 2*np.pi*f*t
        x = (.022 if pluck else .009 if mode=="bass" else .014)*(
            np.sin(phase)*np.exp(-t/decay)
            + .32*np.sin(phase*2.002)*np.exp(-t/(decay*.58))
            + .17*np.sin(phase*3.005)*np.exp(-t/.13))
        pan = -.15 if mode == "bass" else .11
        x = audio.fade(np.column_stack((x*(1-pan), x*(1+pan))), .009 if pluck else .072)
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
FX.update({
    # Dry contacts. One short source can be pitched for several different surfaces.
    "heel": ("step_floor_one", 109, 1800, .013, .36),
    "stair": ("step_floor_one", 87, 1250, .012, .36),
    "dance": ("step_floor_run", 96, 1900, .012, 1.48),
    "walk": ("step_floor_walk", 104, 2100, .012, 1.6),
    "run": ("step_floor_run", 115, 2300, .013, 1.42),
    "running": ("step_snow_walk", 154, 2900, .018, 1.85),
    "cloth": ("cloth_move", 86, 2600, .012, .83),
    "soft": ("hit_soft", 84, 1050, .016, .41),
    "wood": ("bamboo_knock", 76, 1700, .012, .28),
    "chop": ("bamboo_knock", 116, 3100, .014, .23),
    "rub": ("broom_sweep", 142, 2700, .011, .55),
    "kick": ("kick_ball", 105, 2600, .018, .52),
    "rolling": ("ball_roll", 96, 1600, .013, .97),
    "glass": ("ice_crack", 132, 6200, .018, .85),
    "knob": ("click_metal", 81, 2380, .013, .24),
    "hot": ("steam_hiss", 79, 1700, .012, 1.25),
    "breath": ("wind_gust", 135, 1150, .010, 1.42),
    "paper": ("paper_rustle", 109, 3400, .010, .71),
    "bolt": ("keys_jingle", 74, 2800, .014, .46),
    "wings": ("wings_flap", 285, 2300, .009, 1.3),
    "bite": ("crunch_eat", 114, 2200, .010, .38),
    "sit": ("sit_down", 102, 1550, .014, .65),
    "bell": ("school_bell", 97, 1950, .010, 1.28),
    "whistle": ("referee_whistle", 87, 2600, .008, .77),
    "chair": ("door_creak", 154, 1330, .010, .49),
    "board": ("board_flip", 111, 2350, .014, .46),
    "oar": ("bamboo_knock", 57, 1430, .015, .45),
    "leaves": ("broom_sweep", 68, 2900, .016, 1),
    "motorbus": ("engine_run", 81, 830, .018, 1.94),
    "bus": ("car_door", 69, 1400, .016, .84),
    "camera": ("camera_shutter", 109, 3300, .012, .38),
    "slide": ("metal_creak", 123, 1250, .009, .45),
    "tray": ("plate_set", 73, 3200, .015, .55),
    "gust": ("wind_gust", 110, 1400, .013, 1.53),
    "hinge": ("door_creak", 95, 1190, .011, .78),
    "brake": ("air_pump", 79, 1470, .015, .87),
    "ring": ("coin_drop", 87, 3400, .010, .33),
    "door": ("door_close_wood", 89, 1320, .014, .61),
    "plate": ("plate_set", 94, 2800, .011, .44),
    "cup": ("plate_set", 128, 3170, .012, .29),
    "folder": ("paper_rustle", 81, 2700, .012, .74),
    "buckle": ("click_metal", 97, 2700, .011, .17),
    "parcel": ("hand_catch", 74, 1400, .016, .45),
    "relay": ("gate_wood", 141, 1700, .014, .2),
    "rung": ("click_metal", 57, 2200, .012, .31),
    "truck": ("engine_run", 63, 540, .015, 1.69),
    "metal": ("metal_creak", 109, 1380, .009, .26),
    "squeak": ("metal_creak", 177, 3900, .013, .35),
    "wave": ("plate_set", 111, 3500, .013, 1.87),
    "forks": ("plate_set", 134, 3700, .011, .95),
    "depart": ("engine_run", 98, 990, .015, 3.89),
    "distant": ("engine_run", 84, 590, .008, 1.96),
    "curtain": ("cloth_move", 56, 2300, .015, 1.32),
})
for color, speed in dict(joy=115, sleepy=79, wasp=141, annoyed=128, calm=91,
                         brave=106, missing=86, love=122, sad=70).items():
    FX[color] = ("steam_hiss", speed, 2450, .009, .73)

ROOM = {
    "room": ("bed_wind_soft", 430, .0038),
    "night": ("bed_wind_soft", 295, .0032),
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
        if name == "glass":
            # A hard initial fracture followed by staggered small shards.
            crack = int(np.argmax(np.max(abs(x), axis=1)))
            lead = max(0, crack-round(.014*SR))
            x = x.copy()
            x[:len(x)-lead] += 1.4*x[lead:].copy()
            for ms, speed in ((64, 139), (116, 176), (207, 151), (302, 189)):
                chip = resample_poly(audio.recording("coin_drop"), 100, speed, axis=0)
                start = round(ms*SR/1000)
                chip = chip[:min(SR//6, len(x)-start)]
                x[start:start+len(chip)] += .28*audio.fade(chip, .01)
        if name in ("wave", "forks"):
            # Diffuse successive rows into one continuous swell with a single envelope.
            n = round(seconds*SR)
            cloud = np.zeros((n, 2), "f")
            rng = np.random.default_rng(241)
            for i in range(80 if name == "wave" else 15):
                j = int(rng.uniform(0, .86)*n)
                part = x[:min(n-j, SR//4)]
                cloud[j:j+len(part)] += part*rng.uniform(.25, 1, 2)
            x = cloud*np.sin(np.linspace(0, np.pi, n, dtype="f"))[:, None]
        if name in ("depart", "distant"):
            x *= np.linspace(1, .025, len(x), dtype="f")[:, None]
        audio.fade(x, .32 if name == "breath" else .14 if key == "steam_hiss" else .012)
    gain = 1.85 if name in ROOM else 1.32
    x *= min(gain*rms/audio.rms(x), .13/np.abs(x).max())
    return x


# A number after the chapter is the draw() action, not the storyboard row.
# Times are seconds on s.u. A trailing % uses the shot's normalized progress.
CONTACTS = {
    1: """
    1 heel .12 .54 1.02
    2 heel .08 .45 .90
    3 heel .39 .88 1.31
    4 cloth .08
    4 soft 66%
    7 spoon .2
    10 rail 73%
    12 dance .1
    13 joy .24
    14 rub .23
    16 wood .4
    18 dance .15
    19 spoon 38%
    24 wood .39 .71
    25 page .01 .57 1.14
    """,
    2: """
    2 kick .42
    2 glass 1.09
    3 rolling .23
    4 kick .42
    4 glass 1.09
    5 rub .05 .72
    5 spoon 82%
    8 wood .45 .81
    9 knob 1.62
    11 breath .35
    12 hot .14
    14 knob .33
    15 wood .16
    16 dance .2
    17 heel .25 .67 1.1
    18 cloth .28
    19 dance .08
    20 hot .1
    21 rim .05
    27 paper .28
    28 paper .16
    30 spoon .24
    32 breath .5
    37 walk .06
    40 cloth .36
    41 bolt .86
    42 cloth .84
    """,
    3: """
    1 spoon 68%
    5 rim 93%
    6 page 52%
    8 sleepy 1.52
    9 wood 89%
    10 wings .11
    11 wasp 1.52
    12 soft .03
    12 wings .12
    13 rub 49%
    14 bite .48
    15 annoyed .4
    16 run .06
    16 slam 16% 37% 58% 79%
    18 sit .43
    19 breath .26
    20 press .15 .48
    20 tape .94
    21 paper .19
    22 press .31 65%
    23 tape .15
    24 bell .22
    24 paper .72
    27 wood .43
    28 calm .86
    29 walk .07
    29 bell .48
    30 whistle .32
    31 brave .86
    32 rolling .1
    33 kick .02
    34 ball .20
    34 soft .26
    36 paper .26
    37 rim 48%
    38 brave 1.12
    39 chair .37
    42 chair .16
    43 sit .37
    44 spoon 83%
    45 wood .47
    46 missing .86
    47 pocket .38
    50 page .19
    51 spoon .44
    """,
    4: """
    1 walk .49
    3 board 36%
    6 board 36%
    7 walk .1
    8 wood .31
    9 oar .18 1.32
    11 cloth .25
    13 spoon .23
    14 joy 1.08
    15 leaves .04
    15 soft .71
    16 motorbus .04
    17 walk .1
    18 bus .13
    20 wood .34
    21 love 1.26
    22 love 1.26
    23 page .24
    24 paper .18
    25 camera .04 .57 1.25
    26 page .15
    28 slide 7% 64%
    28 tray 35% 91%
    29 walk .01
    31 joy 1.32
    33 wood .4 .68
    36 paper .13
    37 page .11
    38 board .37
    41 wood .46
    42 rim .46
    43 gust .15
    """,
    5: """
    2 chop .01 .44 .88
    7 pocket .32
    9 soft 94%
    12 walk .23
    13 wood .224 1.122
    15 sad 2.14
    17 sad .82
    20 cloth .37
    21 hinge .38
    21 cloth .49
    24 bus .15
    25 sad 1.06
    26 motorbus .09
    27 brake 65%
    32 sad .94
    35 ring 31%
    35 wood 32%
    36 door .04
    36 run .16
    """,
    6: """
    1 walk .5
    5 pocket .35
    6 press .44
    6 tape .57
    6 paper 1.3
    7 walk .14
    8 page 38%
    10 chair .43
    12 paper .22
    14 tray .14 .62
    15 slide .24
    17 tray .17 .66
    20 walk .11
    21 walk .36
    23 gust .35
    25 spoon .17
    26 spoon 69%
    """,
    7: """
    1 whistle .43
    4 foot .08
    8 cloth .12
    9 spoon .19
    14 slide 20%
    14 plate 86%
    15 slide .15
    15 plate 1
    16 board 34%
    17 foot .21
    18 paper .36
    19 tray .33
    22 plate 1.32
    23 rim .13
    28 plate 80%
    29 hinge .06
    29 foot .32
    29 door 98%
    """,
    8: """
    2 open .52
    5 foot .12
    6 page .22
    7 cup .67 1.12
    10 rim 51%
    11 breath .27
    16 paper .18
    17 folder 1.32
    18 cloth 22%
    18 open 47%
    18 cup 72%
    18 soft 96%
    19 buckle .04 .28
    19 foot .4
    20 gust .15
    24 paper .38
    26 wood 53%
    26 cloth 57%
    27 motorbus .07
    29 pocket .09
    """,
    9: """
    1 board 2.85
    3 open 1.88
    7 spoon .2
    9 rub 2.21
    11 tray .24
    12 catch 1.29
    13 paper .32
    15 cloth .53
    18 page .22
    21 wood .46
    22 rub .19
    23 catch 1.53
    24 foot .04 1.86
    28 parcel 1.35
    """,
    10: """
    1 paper .45
    2 foot .09
    3 relay .18 .41 .67
    4 relay .07
    5 rail .25
    6 board 1.86
    8 rail .31
    11 walk .03
    11 rub .62
    15 chair .73 1.13
    16 sit .88
    18 ring .59
    19 rung .13 .67 1.21
    20 oar .78
    20 rim .83
    22 walk .23
    23 sad .86
    25 spoon .08
    25 sad 1.52
    28 chop .314 .942 1.571 2.199
    31 truck .1
    32 tray .25
    34 spoon .18
    36 walk .05
    37 truck .08
    38 cloth .26
    39 pocket .32
    40 cloth .29
    42 folder .39
    43 open .47
    44 metal .94
    47 sad .27
    """,
    11: """
    4 wave 7%
    5 sad 25%
    9 pocket 76%
    10 open .13
    11 pocket 40%
    11 open 57%
    12 cloth .34
    18 cloth .38
    19 pocket .13
    20 ring 58%
    21 folder 69%
    22 open .31
    26 wood 46%
    27 rim .12
    31 cloth .29
    34 cloth .62
    35 pocket .33
    37 soft .37
    """,
    12: """
    1 running .01
    3 bus 93%
    4 motorbus .01
    6 depart .03
    12 pocket .22
    14 paper .23
    15 sad .16
    17 distant .01
    22 cloth .33
    23 bite .38
    25 sit .26
    26 paper .28
    27 hinge .35
    """,
    13: """
    2 spoon .21
    3 bus .07
    4 cloth .29
    5 hinge .41
    6 rim .26
    7 chair .24
    8 curtain .09
    8 walk .39
    10 paper .37
    11 soft .54
    12 spoon 1.57
    14 knob .49
    15 slide .15
    16 tray .32
    17 love .22
    18 catch .28
    19 tape .24
    20 catch 1.12
    21 bite .34
    23 paper .23
    24 bite .39
    25 spoon .27
    26 forks .7
    27 walk .04
    28 board 1.38
    29 board .64
    30 rim .29
    33 chair .05 1.08
    33 walk .12
    33 sit 2.98
    35 forks .67
    35 spoon .86
    """,
}


@lru_cache(None)
def actions():
    return {s.action: s for s in core.registry().shots}


def spots():
    for ch, rows in CONTACTS.items():
        for row in rows.strip().splitlines():
            num, sound, *offsets = row.split()
            shot = actions()[f"c{ch:02}_{num}"]
            for delay in offsets:
                dt = shot.duration*float(delay[:-1])/100 if delay.endswith("%") else float(delay)
                assert dt < shot.duration, (shot.action, sound, dt, shot.duration)
                yield shot.start/F.fps+dt, sound
    # shots.overlay closes for .2 s, reopens for .2 s.
    for ch in (*range(2, 11), 13):
        t = actions()[f"c{ch:02}_1"].start/F.fps
        yield t, "roll"
        yield t+.2, "catch"
    for key, word, sound, delay in [
        ("c01_n5","eat","joy",1.18), ("c07_n4","takes","chair",-.2),
        ("c02_n3","picked","rim",.12), ("c05_n4","fork","spoon",0),
        ("c07_n3","rings","buzz",0), ("c07_n6","step","heel",0),
        ("c08_n10","rings","buzz",0), ("c09_n8","ring","rim",0),
        ("c09_n10","run","running",-.16), ("c10_n10","squeaks","squeak",0),
        ("c11_n1","spoon","spoon",.05), ("c12_n5","rings","buzz",.04),
    ]:
        yield at(key, word)+delay, sound
    for i in range(1,4):
        yield at("c07_n6","falls")+.49*i, "soft"
    # Gus crosses the cut halfway through a tread. Grubb and Ben have
    # uninterrupted descents / ascents with 11 and 9 treads respectively.
    for action, begin, finish in (("c11_17",0,5.5), ("c11_18",5.5,11),
                                  ("c11_25",0,11), ("c12_5",0,9)):
        shot = actions()[action]
        for i in range(int(begin)+1, int(finish)+1):
            dt = (i-begin)*shot.duration/(finish-begin)
            yield shot.start/F.fps+dt-.012, "stair" if i%2 else "heel"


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
            if name == "train" and a == at("c12_n2"):
                # Red tail lights recede into the planned silence.
                x *= np.linspace(1, .04, len(x), dtype="f")[:, None]
            put("beds", t, audio.fade(x, .3), name)
        if name == "train":
            for t in np.arange(a+.18,b-.49,1.24):
                for d in (0,.29):
                    level = (b-t-d)/(b-a) if a == at("c12_n2") else 1
                    put("foley", t+d, source("rail")*level, "rail")
    for t,name in spots():
        if offset-4 <= t < end:
            put("foley", t, source(name)*(.87 if t < at("c05_n1") else 1), name)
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

"""Gull Rock. All cue coordinates are real VO seconds, independent of shots."""
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.signal import butter, resample_poly, sosfilt
from filmkit import audio, film

F = film.current()
SR = audio.SR
timeline = json.loads((F.out / "global.json").read_text())
L = {row["id"]: row for row in timeline["lines"]}
BED, CUES = {}, {}


def at(key, token=None, index=0):
    if token is None:
        return L[key]["t0"]
    return [a for a,b,w in L[key]["words"]
            if w.lower().strip(".,?!'\"") == token][index]


def end(key):
    return L[key]["t1"]


def holds():
    return [
        (at("c01_n2","oil"), at("c01_a1")),
        (at("c07_n8")-.87, at("c07_n9")),
        (end("c07_w2"), at("c07_n10")),
        (end("c08_w2"), at("c08_w3")),
        (at("c09_n5","isn't"), at("c09_n6")),
        (end("c10_n5"), at("c10_n6")+.65),
        (at("c10_n7"), at("c10_n8")),
        (at("c12_n6"), at("c12_n7")),
        (at("c12_n11"), at("c12_n12")),
        (at("c12_w3","twelve")+.48, at("c12_n17")),
        (at("c13_r1")-1.35, end("c13_r1")),
    ]


def clicks():
    for key, words in (
        ("c01_w1","ten eleven twelve"), ("c05_n2","keys stairs peas"),
        ("c07_n7","start"), ("c07_w1","ten eleven"), ("c07_w2","eleven"),
        ("c08_n7","click click click"), ("c12_w1","one"),
        ("c12_n10","click click click"), ("c12_w2","ten eleven"),
        ("c12_n15","fifty eighty"), ("c12_w3","twelve"), ("c12_a3","thirteen"),
    ):
        tokens = words.split()
        for i, token in enumerate(tokens):
            yield key, at(key, token, tokens[:i].count(token))


@lru_cache(None)
def click():
    x = audio.recording("click_metal")[:round(.094*SR)].copy()
    audio.fade(x, .004)
    return x*(.11/abs(x).max())


def notes():
    score = F.cfg["audio"]["score"]
    tune = score[0]["tune"]
    beats = (0, .75, 2, 3.5, 4.25, 5.5, 7)
    for i, row in enumerate(score):
        if row.get("count_in"):
            times = [t for key,t in clicks() if key.startswith("c12") and key != "c12_n15"]
            yield from zip(times, tune+[row["extra"]], [False]*len(times), strict=True)
        else:
            warm = row.get("warm", False)
            start = at(row["first"], "remembers" if warm else None)
            for beat, pitch in zip(beats, tune[:i+1]):
                yield start + beat*row["step"], pitch, warm


def piano(pitch, warm):
    # Filmkit music box partials, softer hammer and longer decay at home.
    t = np.arange(round(SR*(2.5 if warm else 1.65)), dtype="f")/SR
    phase = 2*np.pi*440*2**((pitch-69)/12)*t
    x = .027*(np.sin(phase)*np.exp(-t/(.96 if warm else .55))
              + .28*np.sin(2*phase)*np.exp(-t/.33)
              + .09*np.sin(3.01*phase)*np.exp(-t/.18))
    if warm:
        x += .009*np.sin(.5*phase)*np.exp(-t/.85)
    return audio.fade(np.column_stack((x*.96,x*1.04)), .024)

# Recording, speed percent, low pass Hz, maximum duration. No tonal counters.
FX = {
    "bar": ("metal_creak",73,2600,.83),
    "slide": ("gate_metal_creak",148,2200,.39),
    "lock": ("slam_heavy",123,1700,.32),
    "hinge": ("gate_metal_creak",78,2300,1.35),
    "pedal": ("wood_rattle",127,1800,.18),
    "swan": ("door_creak",166,3700,.59),
    "gear": ("wood_rattle",59,1400,1.4),
    "axle": ("metal_creak",51,950,1.6),
    "stretch": ("door_creak",58,850,1.3),
    "wipe": ("broom_sweep",86,2300,.77),
    "pan": ("plate_set",77,5200,.58),
    "crack": ("ice_crack",64,2400,1.38),
    "stone": ("rumble_low",78,370,4.6),
    "surf": ("splash_big",62,2300,2.6),
    "wash": ("splash_small",81,2500,.86),
    "shoe": ("step_floor_one",94,2200,.43),
    "run": ("step_floor_one",118,2900,.28),
    "soft": ("cloth_move",89,2600,.65),
    "tap": ("hand_catch",88,2000,.29),
    "gull": ("bed_seagulls",100,2200,2.6),
    "clock": ("ship_bell",54,1400,1.38),
    "motor": ("boat_motor",91,1700,3.6),
    "wood": ("wood_rattle",82,1800,.53),
    "page": ("paper_rustle",98,3200,.68),
    "cup": ("plate_set",114,3400,.44),
    "brush": ("broom_sweep",129,2900,.32),
    "mud": ("squelch",91,1900,.47),
}

# Anchor followed by contacts. name*count/period@delay is a local movement.
ACTIONS = """
01_n1 stretch@.12 soft@1.7 shoe@2.8
01_n2:thumbs tap soft@.36
01_n2:climb shoe*2/.39 soft@.19
01_n2:squeak bar
01_a1 soft
01_b1 cup
01_n3:escape soft shoe*3/.42@.35
01_n5:jam soft
01_n6:walk shoe*4/.43
02_n1:gulls gull
02_n3:brakes car_skid
02_n3:pushed hit_soft@-.6 crack@-.45 stone@-.3 stone@.35
02_n3:bank lock
02_n4:ran run*7/.23
02_n4:money page*2/.56
02_n6:leg soft tap@.47
02_n7:boat wood wash*2/1.23
02_n9:lamp cloth_move
02_n10:board brush*2/.4
02_n10:suitcase soft lock@.61
03_n1:cliff shoe*3/.36 wash@1.24
03_n2:pedal pedal*9/.47 swan@.52 wash*3/1.35@.22
03_n3:garden shoe*4/.53 soft@2
03_n5:gutter tap wood
03_n5:car engine_run
03_n5:carry shoe*5/.39
03_n5:home shoe*3/.37
03_n6:loaf page soft@.55
03_n7:breakfast cup
03_n8:car car_door
03_n8:photo page soft
03_n11:photo page tap@.6
04_n1 pedal*5/.44 wash*2/1.2 swan@1
04_n4:night paper_page page*3/.79
04_n5:breakfast cup page*4/.57@.24
04_n6:table shoe*3/.45
04_n8 soft
04_n9:sea's wash
04_n9:cups cup*2/.66
04_e1 soft
04_n10:cupboard door_creak@-.45 soft@.55
04_n11:knitted soft*3/.8
04_n12:neck soft*3/.78 soft*4/.52@2.27 soft*5/.31@4.31
05_n1 cup page
05_n3:guards shoe*6/.34 keys_jingle
05_n3:search hinge@.4 page*3/.54@1.1
05_n5:lift wood soft
05_n6:walking shoe*5/.61
05_n7:home soft
05_n8:walks shoe*3/.47
05_n9 page*3/.5
06_n1:house shoe*4/.4 wood@1.45
06_n3:coat soft
06_n3:pan pan
06_n4:fridge stretch tap
06_n5:horse wood tap@.4
06_n6:jumps toaster_pop
06_n6:butter brush*3/.37
06_n6:bigger cup
06_n7:towel soft
06_n8:piece cup brush@.4
07_n1:swan swan wash
07_n2:pedals pedal*6/.27
07_n2:off wood wash@.19
07_n2:jump soft@.3 splash_jump@1.15
07_n2:push wash*6/.51
07_n2:flies wind_gust
07_n3:gull gull
07_n3:bread paper_rip*2/.75
07_n5:hand tap
07_n6:lining shoe*3/.4
07_n7:run run*10/.235
07_n9:stairs run*6/.25
07_n9:strikes clock@.3
07_n10:fall hinge@-.1 run*2/.13@.1 body_fall@.68 soft@.9
07_n11:walks shoe*4/.48
07_n11:sponge soft
07_n11:doesn't wipe@-.25
07_n12:opens wood
07_n12:socks soft*4/.49
08_n1:table cup
08_n3:bars tap soft
08_n4:hand tap soft
08_n6:squeak bar
08_n6:sandwiches page
08_n7:walking shoe*4/.58
09_n1:letter's page
09_n2:coat soft
09_n3:waves surf
09_n4:out thunder
09_n6:stands soft shoe
09_n7:cracking crack
09_n8:lightning thunder
09_n8:longer crack
09_n11:leg shoe*3/.42
09_n11:off hinge lock@.42
10_n1:doors hinge*3/.68 lock*3/.68@.46
10_n1:yard shoe*4/.37
10_n4:hands tap*2/.17
10_n4:push crack stone
10_n5:leans stone crack@.28 crack@2.33
10_n5:down surf wash@.44
10_n8:noise motor
10_n9:doors hinge wash*3/.82
10_n9:float wood
10_n9:buckets pan
10_n10:swan swan pedal*3/.52
10_n11:turning gear*3/3 axle*3/3@.36
11_n1:crack's crack
11_n1:push stone
11_n1:opens crack
11_n2:beam wood lock@.32
11_n2:next wood*2/1.23
11_n3:knocks door_knock
11_n3:wipes brush*2/.39
11_n3:carries shoe*4/.45
11_n4:hitting pan*5/.64@.15
11_r1:kevin cat_meow
11_n5:ladder wood*4/.44
11_n6:water surf
11_n7:scarf soft*3/.74
11_n8:hill soft
11_n9:ties soft
11_n9:fence run*4/.26
11_n9:piano wood
11_n9:tree stretch soft
11_n10:boat wood wash*3/1.45
11_n10:pulling stretch*2/1.65 soft*3/.83
11_n11:holding stretch
11_n13:wave stone
11_n13:hill mud*5/.37
11_n13:backs tap*3/.35
11_n14:hits surf stone
11_n14:slide mud*2/.41
11_n14:foot shoe mud
11_n14:slippers soft
11_n15:moves crack stone
12_n1 wash*2/1.82
12_n3:swan wood pedal*4/.57 wash*2/1.54
12_n4:ferry's motor
12_n4:hand soft
12_n5:walks shoe*5/.52
12_n7:squeak swan
12_n8:place shoe*3/.51
12_n10:ferry motor wash
12_n10:places shoe*3/.43@-.95
12_n15:falls soft body_fall@.45
12_n15:runs run*5/.23
12_n16:watches keys_jingle
12_n16:moves shoe soft
12_n17:strikes clock
12_n18:hand soft
12_n20:wipes wipe*4/.7
13_n1:boats motor wash
13_n1:pardons page*2/.52
13_n2:walks shoe*3/.47
13_n2:remembers door_creak@.4
13_n2:cups cup*2/.66
13_n4:pianos wood
13_n5:ferry motor
13_n5:story paper_page
13_n7:boats gull
13_n8:boat wood wash
13_n8:climb shoe*2/.39 soft@.19
13_n9:coffee cup
13_n9:buttering brush*3/.37
"""


def spots():
    for key,t in clicks():
        yield t, "click", 1
    for chapter in range(2,14):
        t = at(f"c{chapter:02}_n1")
        yield t-.18, "slide", 1
        if chapter != 13:
            yield t+.18, "lock", .65
    for row in ACTIONS.strip().splitlines():
        anchor, *contacts = row.split()
        t = at(*("c"+anchor).split(":"))
        for spec in contacts:
            group, _, delay = spec.partition("@")
            name, _, repeat = group.partition("*")
            count, period = (repeat or "1/0").split("/")
            for i in range(int(count)):
                yield t+float(delay or 0)+i*float(period), name, (1,.76,.91,.82)[i%4]

# Starting line, environment. A second layer carries distance or weather.
ROOMS = {
    "sea": ("bed_waves", 3200, .0068),
    "race": ("bed_waves", 6200, .009),
    "hall": ("room_hall", 1900, .0051),
    "day": ("room_day", 2400, .0054),
    "night": ("room_night", 1800, .0047),
    "wind": ("bed_wind_soft", 2200, .004),
    "crowd": ("bed_crowd_room", 1100, .0012),
    "far": ("bed_rain", 950, .0054),
    "rain": ("bed_rain", 5400, .0054),
    "storm": ("bed_storm", 3200, .0050),
    "city": ("bed_city", 2300, .0058),
}
PLACES = """
01_n1 sea
01_a1 night
01_n4 hall crowd
02_n1 sea
02_n2 city
02_n6 night
02_n9 sea
02_n10 hall
03_n1 sea
03_n3 night wind
03_n7 hall crowd
04_n1 sea
04_n4 night
04_n5 hall crowd
04_n8 hall
04_n9 sea
04_e1 night
05_n1 hall crowd
05_n3 day
05_n6 hall
06_n1 night
06_n7 day
07_n1 race wind
07_n3 sea
07_n5 wind
07_n7 hall
07_n12 night
08_n1 hall crowd
08_n3 night
09_n1 day
09_n2 wind
09_n3 far wind
09_n4 storm far
09_n6 far
09_n8 storm far
09_a1 far
10_n1 rain storm crowd
10_b1 rain
10_n4 rain storm
10_b3 rain
10_n8 storm rain
10_n11 storm sea
11_n1 rain storm
11_n6 rain sea
11_n11 far sea
11_n13 storm sea
11_n15 sea far
12_n1 sea
12_n5 wind
12_n10 sea
12_w2 wind
12_n17 day
13_n1 sea crowd
13_e1 sea
13_n2 day
13_n4 city
13_n5 sea
13_n8 night
13_n9 day
"""


@lru_cache(None)
def source(name):
    if name == "click":
        return click()
    ambient = name in ROOMS
    if ambient:
        key, cutoff, level = ROOMS[name]
        x = audio.recording(key, ambient=True)
        if name == "race":
            x = resample_poly(x, 4, 5, axis=0)
    else:
        key, speed, cutoff, duration = FX.get(name, (name,100,4100,1.22))
        x = resample_poly(audio.recording(key),100,speed,axis=0)[:round(duration*SR)]
        level = {"gull":.004, "stone":.013, "surf":.014, "motor":.009,
                 "clock":.011, "thunder":.012, "wind_gust":.009}.get(name,.019)
    x = sosfilt(butter(2,cutoff,fs=SR,output="sos"), x, axis=0).astype("f")
    if not ambient:
        audio.fade(x,.009 if len(x)<SR//2 else .054)
    if ambient:
        if name != "crowd":
            level *= 1.39
        x *= level/audio.rms(x)
        x = .065*np.tanh(x/.065)
    else:
        x *= .96*min(level/audio.rms(x), .115/abs(x).max())
    return x


def design(m, offset=0):
    """Render a whole film or a sample-aligned window into Filmkit buses."""
    stop = offset + len(m.voice)/SR

    def put(bus,t,x,label):
        m.add(bus,t-offset,x)
        if offset <= t < stop:
            m.cues.append((round(t,4),label))

    places = [(at("c"+key),names) for key,*names in
              (row.split() for row in PLACES.strip().splitlines())]
    places[0] = (0,places[0][1])
    places.append((timeline["total"],[]))
    for (a,names),(b,_) in zip(places,places[1:]):
        for name in names:
            for t in np.arange(a,b,13.62):
                if t >= stop or t+14 <= offset:
                    continue
                length = min(14,b+.38-t,timeline["total"]-t)
                x = audio.loop(source(name), round(length*SR))
                put(m.beds,t,audio.fade(x,.38),"bed "+name)
    for t,name,gain in spots():
        if offset-5 < t < stop:
            put(m.foley,t,source(name)*gain,name)
    for t,p,w in notes():
        if offset-3 < t < stop:
            put(m.beds,t,piano(p,w),"home %d"%p)
    for a,b in holds():
        i,j = round((a-offset)*SR),round((b-offset)*SR)
        n = round(.15*SR)
        lo,hi = max(0,i-n),min(len(m.voice),j+n)
        if hi > lo:
            k = np.arange(lo,hi)
            fade = np.maximum(0,np.maximum(i-k,k-j))/n
            for bus in (m.foley,m.beds):
                bus[lo:hi] *= fade[:,None]


_original = getattr(audio.Mix.write, "_gr_original", audio.Mix.write)


def write(m,key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m,key)


if F.dir == Path(__file__).resolve().parent:
    write._gr_original = _original
    audio.Mix.write = write

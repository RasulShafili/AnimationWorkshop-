"""Strongmom sound. All times in seconds; cues hang on spoken words or on the shot, never on frame numbers."""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pipeline"))
from functools import lru_cache
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly
from filmkit import audio, core, film

try:
    film.current()
except RuntimeError:
    film.load(HERE)
F = film.current()
R = core.registry()
L = R.lines
SR = audio.SR
assert len(R.shots) == 215
SHOTS = {s.action: s for s in R.shots}
CUES, BED = {}, {}

# rms per sound; recordings are peak-limited to .18 in effect()
GAINS = {k: v*1.4*1.4 for k, v in dict(
    cloth_move=.005, paper_page=.006, paper_rustle=.006, paper_rip=.009, door_creak=.006, door_close_wood=.011,
    hit_soft=.015, slam_heavy=.011, wood_rattle=.008, metal_creak=.006, car_door=.007, engine_run=.006, squelch=.007,
    broom_sweep=.005, splash_big=.008, splash_small=.006, whale_song=.007, wind_gust=.008, hand_catch=.009,
    dog_bark=.005, crowd_cheer=.005, crowd_gasp=.006, crowd_scream=.004, crowd_laugh=.003, whoosh_low=.009,
    whoosh_air=.006, camera_shutter=.005, bike_bell=.006, ship_bell=.005, step_floor_run=.006, step_floor_one=.005,
    step_floor_walk=.005, step_snow_walk=.005, body_fall=.012, rumble_low=.012, crunch_eat=.007, sit_down=.006,
    boat_motor=.005, bamboo_knock=.007, plate_set=.004, coin_flip=.005, applause_small=.004, steam_hiss=.004,
    # made from recordings
    click=.010, clicktiny=.006, clickbig=.016, stamp1=.010, stamp2=.013, stamp3=.018, groan=.014, creaklow=.009,
    crackdeep=.012, crackbig=.020, dust=.005, farcheer=.004, saw=.004, ice=.004, glassslide=.006, chalk=.006,
    tick=.005, breath=.006, thud=.017, popa=.007, popb=.007, popc=.008, burst=.008,
    # small drawn-UI tones (memes only)
    t_error=.012, t_low=.030, t_ding=.010, t_app=.010, t_level=.012, t_spring=.010, t_boss=.024, t_win=.013, t_beep=.007,
).items()}
SOURCE = dict(click=("click_metal", 1, 1.), clicktiny=("click_metal", 1, 1.), clickbig=("click_metal", 1, 1.),
              stamp1=("hit_soft", 0, 1.), stamp2=("hit_soft", 0, .9), stamp3=("hit_soft", 0, .75),
              groan=("door_creak", 0, .42), creaklow=("metal_creak", 0, .5), crackdeep=("ice_crack", 0, .45),
              crackbig=("ice_crack", 0, .62), dust=("broom_sweep", 0, .8), farcheer=("crowd_cheer", 0, 1.),
              saw=("steam_hiss", 0, .8), ice=("plate_set", 0, 1.5), glassslide=("whoosh_air", 0, 1.3),
              chalk=("broom_sweep", 0, 1.4), tick=("bamboo_knock", 0, 1.2), breath=("whoosh_air", 0, .6),
              thud=("body_fall", 0, .6), popa=("pop_soft", 0, 1.), popb=("pop_soft", 0, 1.25), popc=("pop_soft", 0, 1.5),
              burst=("party_popper", 0, 1.))
LOWPASS = dict(groan=700, creaklow=600, crackdeep=420, crackbig=3200, farcheer=520, dust=2500, breath=900, thud=300,
               crowd_cheer=2600, crowd_scream=1800, saw=2400, whale_song=1200)
HEAD = {"farcheer", "crowd_cheer", "crowd_scream", "crowd_laugh", "crowd_gasp", "whale_song", "engine_run", "dust", "saw",
        "groan", "creaklow", "broom_sweep", "chalk", "wind_gust", "rumble_low", "applause_small", "paper_rustle",
        "steam_hiss", "step_floor_walk", "step_floor_run", "step_snow_walk", "boat_motor", "splash_big", "breath"}


def tone(name, n):
    t = np.arange(n, dtype=np.float32)/SR
    def note(freq, at, decay, amp=1.):
        q = np.clip(t-at, 0, None)
        return amp*(t >= at)*np.minimum(q*400, 1)*np.exp(-q/decay)*(np.sin(2*np.pi*freq*q)+.25*np.sin(4*np.pi*freq*q))
    hz = lambda m: 440*2**((m-69)/12)
    if name == "t_error": x = note(hz(76), 0, .09)+note(hz(70), .13, .20)
    elif name == "t_low": x = np.sin(2*np.pi*(46*t+30*.05*(1-np.exp(-t/.05))))*np.exp(-t/.16)
    elif name == "t_ding": x = note(hz(88), 0, .28)+note(hz(95), .02, .2, .4)
    elif name == "t_app": x = note(hz(79), 0, .12)+note(hz(84), .12, .24)
    elif name == "t_level": x = sum(note(hz(m), i*.085, .16 if i < 4 else .4) for i, m in enumerate((72, 76, 79, 84, 88)))
    elif name == "t_win": x = sum(note(hz(m), i*.075, .2 if i < 5 else .55) for i, m in enumerate((67, 72, 76, 79, 84, 91)))
    elif name == "t_spring": x = np.sin(2*np.pi*(190*t+26*np.sin(2*np.pi*9*t)/9))*np.exp(-t/.22)
    elif name == "t_boss": x = np.sin(2*np.pi*(62*t+60*.04*(1-np.exp(-t/.04))))*np.exp(-t/.13)
    else: x = note(hz(81), 0, .05)
    return np.column_stack((x, x)).astype("f")


def spot(key, sound, t=0., length=.65):
    s = SHOTS[key]
    assert 0 <= t < s.duration and sound in GAINS, (key, sound, t, s.duration)
    CUES.setdefault(key, []).append((sound, t/s.duration, length))


def word(line, token, n=0):
    return [a for a, _, w in L[line]["words"] if w.lower().strip(".,!?…") == token][n]


def at(t, sound, length=.65):
    s = next(s for s in R.shots if s.start/F.fps <= t < s.stop/F.fps)
    spot(s.action, sound, t-s.start/F.fps, length)


def on(line, token, sound, delay=0., length=.65, n=0):
    at(word(line, token, n)+delay, sound, length)


def beat(n, sound, u=.1, length=.5):
    s = R.shots[n-1]
    spot(s.action, sound, s.duration*u, length)


# ---------------------------------------------------------------- c01, c02
beat(1, "step_floor_walk", .02, 2.); beat(2, "paper_rustle", .1, .6); beat(3, "creaklow", .15, .8)
on("c01_n2", "gently", "thud", .28, .4); beat(5, "tick", .55, .1)
beat(6, "whoosh_air", .02, .35); on("c01_n3", "jump", "t_error", .42, .5)
beat(7, "paper_rustle", .1, .6); beat(8, "bamboo_knock", .5, .15)
for d in (0., .58, 1.08): on("c01_n4", "mom", "t_low", d, .55)
beat(14, "groan", .2, 2.4); beat(15, "creaklow", .1, 1.4); beat(17, "whoosh_low", .05, .5)
beat(18, "click", .72, .14); beat(19, "coin_flip", .3, .4); beat(20, "click", .3, .14)
beat(22, "broom_sweep", .05, 1.6); beat(23, "broom_sweep", .1, .9)
on("c02_n2", "grandma", "glassslide", -.02, .3); on("c02_n2", "grandma", "tick", .34, .1)
beat(26, "groan", .1, 1.5); beat(27, "whoosh_air", .1, .5); on("c02_b1", "did", "chalk", .1, .9)
beat(31, "creaklow", .25, .9); on("c02_n4", "dog", "dog_bark", .5, .4); beat(33, "door_creak", .08, .7)
beat(34, "step_floor_walk", .1, 1.1); beat(36, "wood_rattle", .3, .5)
beat(37, "engine_run", .02, 2.2); beat(38, "cloth_move", .3, .4)
on("c02_n7", "eleven", "tick", .02, .12); beat(41, "cloth_move", .1, .3)
# ---------------------------------------------------------------- c03
beat(42, "cloth_move", .3, .4); on("c03_n1", "picks", "wood_rattle", .02, .9); beat(44, "whoosh_low", .3, .5)
beat(45, "wood_rattle", .15, .5); on("c03_o1", "again", "t_ding", .42, .6)
beat(47, "squelch", .12, .5); beat(47, "engine_run", .3, 1.8); beat(48, "step_snow_walk", .1, 1.2)
beat(49, "squelch", .06, .5); beat(49, "engine_run", .5, 1.4); beat(50, "applause_small", .1, .8)
for w, p in (("fridge", "popa"), ("piano", "popb"), ("car", "popc")): on("c03_n3", w, p, .02, .2)
beat(51, "broom_sweep", .1, 1.2); beat(52, "broom_sweep", .1, .9); beat(53, "broom_sweep", .1, .9)
beat(55, "paper_rustle", .2, .6); beat(56, "paper_rustle", .4, .5)
beat(58, "splash_small", .5, .4); beat(59, "splash_small", .3, .4); beat(60, "whale_song", .15, 2.4); beat(60, "breath", .5, 1.)
beat(64, "cloth_move", .3, .35); beat(65, "paper_rustle", .35, .5); beat(66, "groan", .05, 1.2); beat(66, "splash_big", .6, 1.4)
beat(68, "splash_big", .25, 1.3)
for i, d in enumerate((0., .22, .36, .55, .68, .8, .97)): on("c03_n8", "phones", "tick", -.25+d, .08)
# ---------------------------------------------------------------- c04
beat(70, "door_creak", .05, .7); beat(74, "step_floor_run", .1, .9)
beat(75, "paper_rip", .1, .35)
for i in range(6): beat(76, "paper_rip", (i+.62)/6, .18)
beat(77, "paper_rip", .1, .4); on("c04_n3", "gone", "tick", -.05, .1)
beat(78, "wood_rattle", .15, .5); beat(79, "ship_bell", .3, .6); beat(80, "creaklow", .1, 1.4); beat(81, "splash_small", .4, .2)
on("c04_n5", "stamp", "stamp1", 0, .25); on("c04_n5", "calls", "t_level", .25, 1.1); beat(84, "crunch_eat", .4, .5)
on("c04_n5", "stamp", "stamp3", 0, .35, 1)
beat(87, "wood_rattle", .2, .5); on("c04_n6", "then", "t_spring", .55, .8); beat(89, "wood_rattle", .5, .5)
on("c04_n7", "so", "t_app", .1, .5); beat(91, "whoosh_low", .25, .4)
beat(93, "step_floor_walk", .1, 1.1); on("c04_n8", "down", "bamboo_knock", .05, .15); beat(94, "paper_rustle", .3, .4)
on("c04_n9", "click", "clicktiny", 0, .14)
# ---------------------------------------------------------------- c05
beat(99, "t_beep", .1, .12); beat(101, "camera_shutter", .6, .3); beat(107, "tick", .3, .1)
beat(109, "cloth_move", .3, .4); on("c05_n3", "moves", "groan", -.1, 1.9); beat(110, "dust", .3, 1.1)
beat(111, "crowd_cheer", .1, 2.2); beat(111, "camera_shutter", .3, .3); beat(111, "camera_shutter", .55, .3)
on("c05_n4", "crack", "crackdeep", 0, .9); beat(113, "dust", .1, 1.6); beat(114, "dust", .2, 1.6)
beat(115, "step_floor_run", .05, .8)
for u in (.1, .33, .6): beat(117, "ice", u, .18)
on("c05_n6", "puts", "ice", .15, .25)
# ---------------------------------------------------------------- c06
beat(122, "cloth_move", .2, .5); beat(123, "paper_page", .05, .5); beat(123, "paper_page", .55, .5); beat(124, "paper_page", .45, .5)
beat(127, "paper_rustle", .1, .8); beat(128, "paper_page", .12, .5); beat(134, "paper_rip", .25, .35)
beat(137, "step_floor_run", .02, 1.2); beat(139, "paper_page", .05, .4)
# ---------------------------------------------------------------- c07
beat(141, "step_floor_run", .05, 1.6); on("c07_n1", "crack", "crackbig", 0, .7)
on("c07_n2", "opens", "crackbig", -.1, .9); on("c07_n2", "opens", "rumble_low", 0, 1.9)
beat(144, "groan", .1, 2.6); beat(144, "crowd_scream", .3, 1.4); beat(146, "slam_heavy", .05, .5); beat(146, "wood_rattle", .5, .4)
beat(147, "step_floor_run", .05, 1.5); beat(147, "crowd_scream", .1, 1.4); beat(148, "step_floor_run", .02, 1.2)
on("c07_n4", "catches", "thud", 0, .7); on("c07_n4", "catches", "groan", .12, .8)
beat(151, "dust", .3, .9); beat(152, "step_floor_run", .05, 1.2); beat(153, "saw", .1, 1.4)
beat(154, "crowd_cheer", .02, 2.); beat(155, "camera_shutter", .4, .3); beat(156, "farcheer", .05, 1.8)
on("c07_n7", "drops", "thud", 0, .8); on("c07_n7", "drops", "groan", .1, 1.2); on("c07_n7", "screams", "crowd_scream", -.2, 1.2)
beat(162, "creaklow", .1, 1.); beat(163, "groan", .3, 1.4); beat(164, "groan", .02, 1.2); beat(164, "step_floor_run", .5, .7)
beat(168, "breath", .55, 1.1); beat(170, "dust", .1, .7); beat(170, "step_floor_one", .4, .3)
beat(174, "paper_rustle", .45, .5); beat(177, "dust", .15, .8); beat(181, "cloth_move", .25, .6)
beat(187, "creaklow", .3, 1.6)
for i in range(4): beat(189, "cloth_move", .1+.22*i, .16)
for i in range(5): beat(190, "cloth_move", .06+.15*i, .16)
# ---------------------------------------------------------------- c08
beat(191, "bamboo_knock", .15, .15); on("c08_n3", "turn", "t_boss", .05, .5); beat(195, "cloth_move", .2, .5)
beat(196, "click", .3, .14); beat(197, "clicktiny", .5, .14)
on("c08_n4", "towel", "t_boss", .1, .4); on("c08_n4", "hot", "t_boss", .1, .4); on("c08_n4", "old", "t_boss", .1, .4)
on("c08_n4", "click", "clickbig", 0, .16); on("c08_n4", "click", "t_win", .14, 1.2); on("c08_n4", "click", "burst", .16, .7)
beat(203, "plate_set", .2, .2); beat(204, "plate_set", .3, .2); beat(205, "door_creak", .05, .6)
beat(207, "steam_hiss", .2, 1.); beat(208, "paper_rip", .45, .35); beat(209, "crowd_laugh", .1, 1.)
beat(210, "door_creak", .1, .5); on("c08_n8", "little", "clicktiny", .05, .14); beat(212, "click", .35, .14)
beat(214, "bike_bell", .5, .5); beat(215, "cloth_move", .4, .3)


def place(s):
    key = s.stage.split(":")[0]
    if key == "sm_kitchen": return ("room", None)
    if key == "bedroom": return ("night" if "day" not in s.stage else "room", None)
    if key == "sm_harbour": return ("room", None) if "+room" in s.stage else ("air", "bed_seagulls")
    if key == "sm_beach": return ("air", "bed_waves")
    if key == "sm_yard": return ("air", "bed_seagulls")
    if key == "sm_square":
        if "night" in s.stage: return ("night", None)
        return ("under", None) if any(w in s.stage for w in ("+under", "+face")) else ("air", "square")
    return ("air", "bed_birds")


FILES = dict(room="bed_wind_soft", night="bed_wind_soft", air="bed_wind_soft", under="bed_wind_soft", square="bed_crowd_out",
             bed_birds="bed_birds", bed_waves="bed_waves", bed_seagulls="bed_seagulls")
LEVEL = dict(room=.0042, night=.0032, air=.0085, under=.0060, square=.0021, bed_birds=.0020, bed_waves=.0042, bed_seagulls=.0015)
CUT = dict(room=420, night=300, under=500, square=1100)


def beds(m):
    from itertools import groupby
    for names, group in groupby(R.shots, place):
        group = list(group)
        a = max(0, group[0].start/F.fps-.2)
        b = min(len(m.voice)/SR, group[-1].stop/F.fps+.2)
        for name in filter(None, names):
            x = audio.loop(audio.recording(FILES[name], ambient=True), round((b-a)*SR))
            if name in CUT:
                x = sosfilt(butter(2, CUT[name], fs=SR, output="sos"), x, axis=0).astype("f")
            x = x*(LEVEL[name]/max(audio.rms(x), 1e-6))
            m.add(m.beds, a, audio.fade(x, .4))


def holds():
    """Silence is an instrument: no bed at all here."""
    yield word("c04_n9", "click")+.16, L["c04_n9"]["t1"]+.8
    yield L["c05_b2"]["t1"], L["c05_n6"]["t0"]+1.6
    yield word("c06_n5", "any"), L["c06_n7"]["t0"]
    yield L["c07_n4"]["t1"]+.35, L["c07_n5"]["t0"]
    yield L["c07_b3"]["t1"], L["c07_n12"]["t0"]


def play(m, start, stop, notes, step, bass=(), warm=1.):
    """Small music box: one voice, an optional low note under the first beat of a bar."""
    def pluck(when, note, amp, long):
        if when+long > stop: return
        t = np.arange(round(long*SR), dtype=np.float32)/SR
        f = 440*2**((note-69)/12)
        x = sum(np.sin(2*np.pi*f*k*t)*np.exp(-t/(d*warm))*g for k, d, g in ((1, .45, .021), (2, .25, .008), (3.01, .13, .003)))*amp
        x *= np.minimum(t*250, 1)
        m.add(m.beds, when, audio.fade(np.column_stack((x*.94, x*1.06)), .02))
    for i, n in enumerate(notes):
        if n: pluck(start+i*step, n, 1., 1.5)
    for i, n in enumerate(bass):
        if n: pluck(start+i*step, n, .75, 2.2)


def underscore(m):
    end = len(m.voice)/SR-5
    for p in F.cfg["audio"]["score"]:
        start = L[p["first"]]["t0"]+p.get("delay", 0)
        stop = min(L[p["last"]]["t1"]+.4, end)
        assert start >= 5
        play(m, start, stop, p["tune"], p.get("step", .56), p.get("bass", ()), p.get("warm", 1.))
        m.cues.append((round(start, 3), "music "+p["first"]))


@lru_cache(maxsize=64)
def source(name):
    key, variant, speed = SOURCE.get(name, (name, 0, 1.))
    x = audio.recording(key, variant)
    if speed != 1.:
        x = resample_poly(x, 100, round(100*speed), axis=0).astype("f")
    if name in LOWPASS:
        x = sosfilt(butter(2, LOWPASS[name], fs=SR, output="sos"), x, axis=0).astype("f")
    return x


def effect(m, name, start, duration, gain):
    n = round(SR*duration)
    if name.startswith("t_"):
        x = tone(name, n)
    else:
        x = source(name)
        if name in HEAD: i = 0
        else: i = max(0, min(int(np.argmax(abs(x).max(axis=1)))-round(.012*SR), len(x)-n))
        x = x[i:i+n]
    y = x*min(gain/max(audio.rms(x), 1e-6), .2/max(float(abs(x).max()), 1e-6))
    m.add(m.foley, start, audio.fade(y, .12 if name in HEAD and duration > .8 else .006))
    m.cues.append((round(start, 3), name))


def shape(m):
    beds(m)
    for a, b in holds():
        i, j, n = round(a*SR), round(b*SR), round(.2*SR)
        m.beds[i-n:i] *= np.linspace(1, 0, n)[:, None]
        m.beds[i:j] = 0
        k = min(n, len(m.beds)-j)
        m.beds[j:j+k] *= np.linspace(0, 1, n)[:k, None]


_write = getattr(audio.Mix.write, "_sm_original", audio.Mix.write)
def write(m, key):
    shape(m)
    underscore(m)
    return _write(m, key)

if __name__ != "__main__" and F.dir == HERE:
    write._sm_original = _write
    audio.Mix.write = write
    audio.Mix.effect = effect

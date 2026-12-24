"""Giants sound (engine copied from strongmom). All times in seconds; cues hang on spoken words or on the shot, never on frame numbers."""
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
assert len(R.shots) == 174, len(R.shots)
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
    step_giant=.020, thunder=.012, bell_ring=.004, wings_flap=.005, chicken_scared=.004, kick_ball=.010, net_swish=.006, door_knock=.012,
    slide=.006, giant=.022, giantsoft=.012, snip=.007, farthunder=.012, cat=.003, boomname=.013,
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
              burst=("party_popper", 0, 1.), slide=("cloth_move", 0, .8), giant=("step_giant", 0, .8), giantsoft=("step_giant", 0, .7), snip=("sword_shing", 0, 1.5),
              farthunder=("thunder", 0, .8), boomname=("rumble_low", 0, .9), cat=("cat_meow", 0, 1.))
LOWPASS = dict(giant=900, giantsoft=420, farthunder=600, boomname=260, snip=3800, bell_ring=2600, groan=700, creaklow=600, crackdeep=420, crackbig=3200, farcheer=520, dust=2500, breath=900, thud=300,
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


# c01
beat(1, "cloth_move", .1, .4); beat(1, "tick", .3, .1); beat(1, "tick", .6, .1); beat(1, "tick", .9, .1); beat(2, "step_floor_walk", .1, 1.2)
beat(3, "slide", .05, 1.2); beat(4, "step_floor_run", .02, 1.4); beat(5, "glassslide", .1, .9); beat(6, "sit_down", .1, .4); beat(6, "t_boss", .55, .5)
beat(7, "wind_gust", .1, .9); beat(8, "plate_set", .3, .2); beat(9, "bell_ring", .35, 1.); beat(11, "glassslide", .1, .4); beat(12, "tick", .3, .1)
beat(13, "creaklow", .15, .5); beat(14, "step_floor_run", .05, 1.6); beat(14, "giantsoft", .6, .8); beat(15, "cloth_move", .2, .4); beat(15, "thud", .72, .6)
# c02
beat(16, "farcheer", .1, 1.4); beat(17, "tick", .24, .12); beat(17, "creaklow", .3, .4); beat(18, "chalk", .2, .6); beat(19, "chalk", .5, .4)
beat(21, "tick", .5, .1); beat(23, "click", .05, .14); beat(23, "plate_set", .3, .2); beat(25, "t_beep", .03, .12); beat(25, "t_beep", .11, .12); beat(25, "t_beep", .19, .12); beat(25, "slide", .1, 1.2)
beat(28, "creaklow", .3, .8); beat(29, "popa", .2, .25); beat(29, "whoosh_air", .24, .5); beat(32, "giantsoft", .1, .8); beat(32, "giantsoft", .45, .8); beat(32, "giantsoft", .8, .7)
beat(35, "tick", .2, .1); beat(37, "step_snow_walk", .15, 2.4)
# c03
beat(38, "step_snow_walk", .05, 1.6); beat(39, "step_snow_walk", .05, 1.4); beat(42, "chalk", .1, .5); beat(42, "step_floor_walk", .05, .8)
on("c03_n3", "politely", "door_knock", -.1, .3); beat(48, "slam_heavy", .02, .5); beat(48, "whoosh_low", .06, .6); beat(48, "thud", .175, .6); beat(48, "chicken_scared", .36, .6); beat(48, "t_app", .47, .5)
beat(49, "metal_creak", .15, .8); beat(49, "clicktiny", .5, .14); beat(51, "wood_rattle", .1, .6)
beat(52, "sit_down", .1, .5); beat(53, "step_floor_one", .28, .3); beat(55, "plate_set", .15, .2); beat(56, "ice", .2, .18); beat(56, "ice", .5, .18)
beat(57, "chalk", .4, .4); beat(58, "chalk", .08, .8); beat(58, "chalk", .35, .5)
# c04
beat(63, "cloth_move", .1, .6); beat(64, "slide", .15, 1.); beat(64, "slide", .5, 1.); beat(65, "step_floor_walk", .05, 2.6); beat(65, "metal_creak", .3, .7)
beat(66, "groan", .15, 2.2); beat(66, "dust", .3, 1.6); beat(67, "t_win", .22, 1.1); beat(68, "kick_ball", .2, .3); beat(68, "whoosh_air", .25, .5); beat(69, "net_swish", .05, .5); beat(70, "steam_hiss", .1, .8)
beat(71, "applause_small", .05, 2.); beat(72, "farcheer", .1, 1.4)
for i in range(5): beat(73, "chalk", .08+i*.12, .22)
beat(74, "wood_rattle", .05, 1.4); beat(74, "giantsoft", .02, .8); beat(74, "giantsoft", .5, .8)
for i in range(6): beat(75, "door_close_wood", min(.95, (.34+i*.26)/2.4), .2)
beat(75, "step_floor_run", .02, 1.8); beat(76, "wood_rattle", .1, 1.); beat(77, "paper_page", .02, .4); beat(77, "giantsoft", .45, .8)
beat(78, "giantsoft", .1, .7); beat(78, "giantsoft", .4, .7); beat(78, "giantsoft", .7, .7); beat(80, "plate_set", .3, .2)
for i in range(3):
    beat(82, "farthunder", .05+i*.33, .5); beat(82, "boomname", .12+i*.33, .8)
beat(83, "cat", .3, .5); beat(83, "boomname", .55, .8); beat(84, "boomname", .1, .9); beat(84, "boomname", .55, .9)
# c05
beat(85, "wind_gust", .15, 2.); beat(86, "breath", .5, 1.4); beat(87, "bell_ring", .02, .3); beat(88, "cloth_move", .2, .5)
beat(89, "crowd_scream", .02, 1.3); beat(89, "step_floor_run", .05, 1.6); beat(89, "wood_rattle", .3, 1.6)
beat(96, "cloth_move", .1, .5); beat(96, "giantsoft", .36, .5); beat(96, "breath", .6, 1.); beat(97, "step_snow_walk", .1, 1.8); beat(98, "ice", .08, .3)
# c06
beat(99, "farcheer", .02, 2.6); beat(99, "burst", .2, .6); beat(100, "step_floor_walk", .05, 2.4); beat(101, "click", .04, .14); beat(101, "creaklow", .22, 1.3)
beat(104, "cloth_move", .2, .4)
for i in range(6): beat(105, "snip", .08+i*.125, .16)
for i in range(3): beat(106, "snip", .15+i*.3, .16)
for i in range(6): beat(107, "snip", .1+i*.15, .14)
beat(108, "step_floor_run", .05, 1.9); beat(113, "step_snow_walk", .05, 1.5); beat(114, "whoosh_low", .1, .9); beat(114, "giant", .37, 1.)
# c07
beat(115, "giantsoft", .05, .6); beat(116, "splash_small", .12, .3); beat(116, "wings_flap", .16, .6); beat(117, "groan", .08, 1.2); beat(117, "crowd_gasp", .27, .6); beat(117, "metal_creak", .36, .5); beat(117, "clickbig", .48, .2)
beat(118, "giant", .2, .9); beat(120, "splash_big", .22, 1.6); beat(120, "giant", .2, .9)
beat(122, "splash_big", .05, 1.8); beat(122, "crowd_scream", .05, 1.6); beat(122, "step_floor_run", .03, 2.)
beat(123, "creaklow", .15, 1.2); beat(124, "crackbig", .1, .7); beat(124, "wood_rattle", .15, .7); beat(125, "wood_rattle", .05, .8)
beat(126, "splash_small", .3, .4); beat(126, "splash_small", .5, .4); beat(128, "step_floor_run", .06, .8); beat(128, "clickbig", .3, .15); beat(131, "wind_gust", .1, 1.4)
beat(132, "splash_small", .1, .4); beat(132, "splash_small", .25, .4); beat(132, "splash_small", .4, .4); beat(133, "cloth_move", .15, .5)
beat(136, "wood_rattle", .05, 1.4); beat(136, "rumble_low", .05, 2.4); beat(137, "splash_small", .3, .3)
beat(139, "splash_small", .1, .4); beat(139, "splash_small", .25, .4); beat(139, "cloth_move", .34, .5); beat(140, "splash_small", .1, .4); beat(140, "splash_small", .35, .4); beat(141, "cloth_move", .1, .5)
beat(143, "creaklow", .55, .6); beat(144, "burst", .05, .5); beat(144, "whoosh_air", .1, .7)
beat(147, "wind_gust", .08, 1.6); beat(147, "crowd_laugh", .3, 1.2); beat(148, "splash_big", .05, 1.6); beat(148, "crowd_cheer", .1, 2.2)
# c08
beat(149, "giantsoft", .1, .7); beat(149, "giantsoft", .5, .7); beat(154, "farthunder", .03, 1.6); beat(154, "wind_gust", .2, 1.8)
beat(157, "creaklow", .5, .5)
for i in range(9): beat(158, "bamboo_knock", .05+i*.09, .1)
beat(159, "bamboo_knock", .2, .14); beat(159, "bamboo_knock", .55, .14)
for i in range(16): beat(160, "bamboo_knock", .03+i*.058, .09)
beat(163, "crunch_eat", .25, .5); beat(164, "crunch_eat", .3, .5); beat(164, "breath", .5, 1.)
beat(165, "bike_bell", .03, .4); beat(165, "door_creak", .1, .5); beat(166, "clicktiny", .5, .1); beat(167, "crowd_laugh", .05, 1.6)
beat(169, "metal_creak", .15, 1.); beat(171, "wood_rattle", .15, .5); beat(171, "wood_rattle", .4, .5); beat(172, "chalk", .08, .6); beat(172, "chalk", .3, .6); beat(172, "chalk", .45, .5)


def place(s):
    key, st = s.stage.split(":")[0], s.stage
    if s.action == "c08_154": return ("night", "bed_rain")
    if key in ("gi_table", "gi_kitchen", "gi_door", "gi_shelf", "gi_home", "gi_omar"): return ("room", None)
    if "night" in st: return ("night", "bed_crickets")
    if "+river" in st: return ("air", "bed_stream")
    if key == "gi_town" and s.action.split("_")[0] in ("c03", "c04"): return ("air", "square")
    return ("air", "bed_birds" if "dusk" not in st else None)


FILES = dict(room="bed_wind_soft", night="bed_wind_soft", air="bed_wind_soft", square="bed_crowd_out", bed_birds="bed_birds", bed_stream="bed_stream",
             bed_crickets="bed_crickets", bed_rain="bed_rain")
LEVEL = dict(room=.0042, night=.0032, air=.0080, square=.0018, bed_birds=.0020, bed_stream=.0022, bed_crickets=.0016, bed_rain=.0045)
CUT = dict(room=420, night=300, square=1100, bed_stream=1500, bed_rain=2600)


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
    yield L["c03_n5"]["t1"]+.05, L["c03_n6"]["t0"]
    yield L["c05_b1"]["t0"]-.25, L["c05_n4"]["t0"]
    yield L["c06_n5"]["t1"], L["c06_b1"]["t0"]
    yield L["c07_b3"]["t0"]-.3, L["c07_n10"]["t0"]
    yield L["c08_d1"]["t1"], L["c08_n2"]["t0"]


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

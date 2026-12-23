"""Nolook. Locked word offsets, local seconds, and recorded ambience only."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pipeline"))
from filmkit import audio, core, film

try:
    film.current()
except RuntimeError:
    film.load(HERE)
F = film.current()
R = core.registry()
BED_FILE = {}
# The library's room_* clips are synthetic. Use filtered, event-free outdoor
# air at three different distances as interior tone.
for alias in ("room_day", "room_hall", "room_night"):
    BED_FILE[alias] = ("bed_wind_soft_01", "bed_wind_soft")
BED_LEVEL = dict(room_day=.085, room_hall=.115, room_night=.065,
                 bed_wind_soft=.17, bed_city=.14, bed_rain=.23,
                 bed_crowd_out=.135, bed_crowd_room=.105, bed_crickets=.14,
                 bed_engine=.13, wind_gust=.205)


def location(stage):
    place, _, light = stage.partition(":")
    air = ("bed_wind_soft",)
    if place == "nl_fest_tower":
        return ("wind_gust",)
    if place.startswith("nl_fest"):
        return air + ("bed_crowd_out",)
    if light.startswith("storm"):
        return ("bed_rain",)
    if place == "nl_street":
        return air if light.startswith("night") else ("bed_city",)
    if place in ("nl_garden", "nl_alder"):
        return air + (("bed_crickets",) if light == "night" else ())
    if place in ("nl_school_roof", "nl_roofs"):
        return air
    if place == "nl_bus":
        return ("bed_engine",)
    if place in ("hallway", "nl_hatch", "cafeteria"):
        return ("room_hall", "bed_crowd_room")
    if place in ("nl_hall", "castle_hall"):
        return ("room_hall",)
    if place == "nl_ben_room" and light.startswith("night"):
        return ("room_night", "bed_rain")
    return ("room_night" if light.startswith("night") else "room_day",)


BED = {s.stage: location(s.stage) for s in R.shots}

# A single brass attack (one source in the library), never a rotating coin.
TINK = "ship_bell"
GAINS = dict(ship_bell=.016, wind_gust=.008, net_swish=.006, paper_rustle=.006,
             wings_flap=.008, whoosh_low=.013, paper_rip=.013, crowd_gasp=.008,
             crowd_laugh=.007, bed_crowd_room=.004, heartbeat=.009, splat=.016,
             bed_birds=.005, dog_bark=.008, hit_soft=.011, click_metal=.009,
             door_creak=.006, engine_run=.006, squelch=.009, wood_rattle=.01,
             body_fall=.016, cat_meow=.009, bike_bell=.007, crunch_eat=.008,
             pop_soft=.01, broom_sweep=.005, metal_creak=.007, hand_catch=.012,
             ball_roll=.005, piano_crash=.021, applause_small=.007,
             fire_roar=.006, finger_snap=.012, bell_ring=.006, plate_set=.007,
             step_snow_walk=.0045, bamboo_knock=.006, paper_page=.006)
# Lead 2026-12-22: pauses measured 3-4 dB quieter than rankzero and lastplace. Lift everything together, keep the balance.
BED_LEVEL = {k: v * 1.5 for k, v in BED_LEVEL.items()}
GAINS = {k: v * 1.4 for k, v in GAINS.items()}


# Offsets in seconds from the matching action, including visual holds.
FIXED = {
    "promise": [("net_swish", .6)], "torn_silk": [("paper_rip", .08)],
    "witnesses": [("crowd_gasp", 0, 1.35)], "trapped": [("heartbeat", 0, 1.6)],
    "fridge": [("splat", .56)], "taunts": [("crowd_laugh", .25, 1.6)],
    "c01_pudding": [("crowd_laugh", .1, 1.1)],
    "stage_mic": [("hand_catch", .39, .15)], "sunrise": [("bed_birds", .12, 3)],
    "grounded": [("hit_soft", .42)], "believes": [("paper_rustle", .48)],
    "dog_exempt": [("dog_bark", .76)], "chin": [("crowd_laugh", .14, 1.25)],
    "proof_bag": [("click_metal", .5)], "bird_wave": [("wings_flap", .1, 1.1), ("wings_flap", 1.48, .83)],
    "two_spoons": [("splat", 1.06)], "one_push": [("door_creak", .87, .85)],
    "c03_train": [("engine_run", 0, 2.24)],
    "c03_kite": [("paper_rustle", .85)], "c03_tile": [("click_metal", .58, .17)],
    "c03_hedge": [("body_fall", .33, .39), ("paper_rustle", .46), ("cat_meow", 1.04, .96)],
    "c03_found": [("bike_bell", .08, .64)], "c03_choc": [("crunch_eat", 1.16, .35)],
    "c03_shirts": [("wings_flap", .65, .9)], "c03_kit": [("net_swish", .35)],
    "c03_small_umbrella": [("pop_soft", .22, .2)],
    "c03_ghost": [("engine_run", .2, 1.3)], "c03_never_wrong": [("click_metal", .3, .18)],
    "c03_forty": [("broom_sweep", 1.2, 1.1)], "c03_ladder": [("metal_creak", .69)],
    "c03_cat_help": [("net_swish", 1.25, .33)],
    "c04_slipper": [("broom_sweep", 1.18, .44)],
    "c04_catch": [("hand_catch", .48)], "c04_drop": [("body_fall", .82, .42), ("paper_rustle", .95)],
    "c04_max_rewinds": [("click_metal", .51, .15)], "c04_pencil": [("ball_roll", .01, 1.74)],
    "c05_pine_top": [("wind_gust", .2, 2.6)],
    "c05_hall_full": [("bed_crowd_room", 0, 1.82)], "c05_four_hundred": [("bed_crowd_room", 0, 1.7)],
    "c05_off_the_piano": [("paper_rustle", .04, .75)],
    "c05_max_pale": [("crowd_laugh", .1, 1.85)],
    "c05_they_flap_at_rosie": [("wings_flap", .12, 1.18)],
    "c06_boys_flap": [("wings_flap", .1, 1.)], "c06_class_flaps": [("wings_flap", .35, 1.15)],
    "c06_book_upside_down": [("paper_page", .17)], "c06_forty_balloons": [("fire_roar", .6, 2.)],
    "c06_rosie_boards": [("fire_roar", .2, 1.6)],
    "c07_ladder": [("metal_creak", .35, .72)], "c07_try": [("hit_soft", .94, .2)],
    "c07_small": [("crowd_laugh", .08, 1.15)], "c07_two_million": [("bed_crowd_room", .18, 2.)],
    "c07_switch": [("click_metal", .41, .17)], "c07_behind": [("door_creak", .5, .51)],
    "c07_one_hand": [("paper_rip", .55, .23)],
    "c07_has_her": [("hand_catch", 0, .2)], "c08_empty": [("door_creak", .21, .84)],
    "c08_bird": [("wings_flap", .03, 1.)], "c08_listens": [("wind_gust", .08, 2.1)],
    "c08_puts": [("plate_set", 1.43, .28)], "c08_cats": [("cat_meow", .52, .94)],
    "c08_shoes": [("paper_rustle", .28)],
}


def spots(s):
    result = []
    d = s.duration
    key = s.action
    def word(token, fallback=.4):
        return next((a-s.start/F.fps for a, _, w in s.line["words"]
                     if w.lower().strip(".,!?…") == token), fallback)
    def add(name, t=0., length=.5):
        t = max(0., t)
        if t >= d:
            raise ValueError((key, name, t, d))
        result.append((name, t/d, length))
    def eye(t):
        add(TINK, t-.014, .155)
    def fly(t=0.):
        add("wind_gust", t, d-t)
        add("net_swish", t+.08, .39)
    def umbrella(t):
        add("whoosh_low", t, .29)
        add("wings_flap", t+.06, .48)
        add("hit_soft", t+.16, .25)

    for args in FIXED.get(key, ()):
        add(*args)
    if key in ("c01_unseen", "six_am", "weightless", "dog_exempt",
               "wind_did_it", "first_flight", "pine_arc",
               "c03_cloud", "c03_patrol", "c04_catch", "c04_window", "c04_wind_hands",
               "c05_out_over_them", "c05_aerial", "c07_gone", "c07_big", "c07_rocket",
               "c07_has_her", "c07_round", "c07_under_them", "c08_higher", "c08_away"):
        fly(.1)
    # pictures moved in the review rounds of 22 Dec: landings, lamps, ropes
    if key == "people_count":
        add("hit_soft", word("people")+.42, .2)
        add("hit_soft", word("cameras")+.46, .2)
    elif key == "cat_count":
        add("hit_soft", word("cats")+.40, .2)
    elif key == "c03_on_the_ground":
        add("hit_soft", .53, .2)
    elif key == "c03_psychic":
        add("click_metal", .52, .16)
    elif key == "c03_ladder":
        for j in range(5):
            add("click_metal", word("cameras", 1.6)+.30*j, .12)
    elif key == "c06_extra_pudding":
        add("plate_set", word("gives", .7)-.02, .28)
    if key == "canvas":
        eye(d*.78)
    elif key == "curtains":
        add("net_swish", d*.25)
        eye(d*.84)
    elif key == "people_count":
        eye(word("people"))
        eye(word("cameras", .7*d))
    elif key in ("cat_count", "class_eyes", "c03_cat_eye", "c05_max_eye_opens", "c08_cat"):
        eye(dict(cat_count=.12, class_eyes=.32, c03_cat_eye=.25, c05_max_eye_opens=.67, c08_cat=.43)[key])
    elif key == "trust":
        fly(word("shoes", .78*d)-.32)
    elif key == "desk_jump":
        fly(.32*d/.87)
    elif key == "four_years":
        add("net_swish", word("sleep", .86*d)-.5)
    elif key == "c03_ridge_run":
        fly(.56)
    elif key == "c03_town_sleeps":
        for t in (.42, 1.4):
            add("click_metal", t, .16)
    elif key == "c03_wet":
        add("squelch", word("nobody", 1.2)+.1)
    elif key == "c03_clock":
        add("wood_rattle", min(word("wrong", 1.), 1.9)+.7, .17)
    elif key == "c03_big_umbrella":
        umbrella(.30)
    elif key == "c03_i_wait":
        add("door_creak", min(word("i'll", 2.6)-.3, d-1.05), .52)
    elif key in ("c04_ridge_wide", "c04_ridge_near"):
        phase = .27 + (.30 if key.endswith("near") else 0.)
        for j in range(1, 6):
            hit = j/1.4 - phase
            if hit < d-.08:
                add("bamboo_knock", hit-.04, .15)
    elif key == "c04_red_light":
        add("click_metal", word("goes", 1.6)-.04, .16)
    elif key == "c04_watching":
        eye(word("watching", 1.6))
    elif key == "c05_mask_turned":
        add("net_swish", word("there", 1.8)-.45)
    elif key == "c05_sneakers":
        fly(word("leave"))
    elif key == "c05_piano_crash":
        # Strongest transient of 548430 is 200 ms in.
        hit = word("piano", .85)
        add("piano_crash", hit-.20, 2.75)
        add("paper_rustle", hit+.06)
    elif key == "c05_girl_laughs":
        add("crowd_laugh", word("starts", .35), 1.75)
    elif key == "c04_other_side":
        add("step_snow_walk", word("they", 1.9), 1.95)
    elif key == "c06_up_the_steps":
        pick = word("pick", 1.1)+.15
        for j in range(3):
            add("hit_soft", pick*(.12+.28*j), .12)
        add("hand_catch", pick+.13, .15)
    elif key == "c06_they_clap":
        add("applause_small", word("clap", .6)+.1, 1.03)
    elif key == "c06_extra_pudding":
        add("splat", word("extra", 1.2)+.23)
    elif key == "c06_rope_snaps":
        add("finger_snap", word("snaps", 1.1)-.035, .23)
    elif key == "c07_threads":
        add("paper_rip", word("about", .4*d), .14)
    elif key == "c07_rip":
        add("paper_rip", min(.55, max(.25, word("tears"))), .75)
    elif key == "c07_catch_rope":
        add("hand_catch", max(.45, min(.95, word("catches"))))
    elif key == "c07_flapper":
        add("wings_flap", max(.1, word("flaps")-.25), 1.1)
    elif key == "c07_sleeve":
        add("net_swish", max(.5, word("takes")))
    elif key == "c07_confess":
        eye(word("he", .3*d)+.20)
    elif key == "c07_wave":
        for t in (.35, .77, 1.38, 2.19):
            add("click_metal", t, .12)
    elif key == "c07_grass":
        add("hit_soft", max(.4, word("turns"))+.95, .23)
    elif key == "c07_face_plant":
        fall = max(.25, word("fall")-.1)
        eye(fall)
        add("body_fall", fall+.14+(2*1.1/9.8)**.5-.13, .39)
    elif key == "c07_fwump":
        umbrella(max(.15, word("opens")-.05))
    elif key == "c07_seen":
        eye(max(.8, word("drop", .6*d)-.45))
    elif key == "c07_pulls_out":
        add("net_swish", max(.35, word("pulls")-.1))
    elif key == "c08_open":
        add("net_swish", max(.2, word("open")))
    elif key == "c08_lifts":
        add("net_swish", max(.4, word("lifts")-.1))
    elif key == "c08_slowly":
        for t in (.35, .86, 1.55):
            add("wings_flap", t, 1.)
    elif key == "c08_nine":
        for j in range(5):
            add("bell_ring", max(.8, word("nine")+.1)+.76*j, 1.25)
    elif key == "c08_cats":
        nine = next(x for x in R.shots if x.action == "c08_nine")
        first = next(t for t, _, w in nine.line["words"] if w.lower().strip(",") == "nine") + .1
        for j in range(5, 9):
            add("bell_ring", first+.76*j-s.start/F.fps, 1.25)
    elif key == "c08_mask_down":
        add("net_swish", max(.6, word("puts")-.2))
    return sorted(result, key=lambda x:x[1])


CUES = {s.action: spots(s) for s in R.shots}


def finish_beds(mix):
    """Shape the room across cuts which share a stage, without touching VO."""
    import numpy as np
    sr = audio.SR
    def span(first, last):
        return (round(next(s.start for s in R.shots if s.action == first)*sr/F.fps),
                round(next(s.stop for s in R.shots if s.action == last)*sr/F.fps))

    def dip(first, last, level=0., fade=.16):
        a, b = span(first, last)
        n = round(fade*sr)
        ramp = np.linspace(1., level, n, dtype=np.float32)[:, None]
        mix.beds[a-n:a] *= ramp
        mix.beds[a:b] *= level
        mix.beds[b:b+n] *= ramp[::-1]

    dip("c05_eyes_close", "c05_one_two", .14)
    dip("c06_it_is_said", "c06_they_believe")
    dip("c07_silence", "c07_jump")
    dip("c07_face_plant", "c07_fwump", .16)
    dip("c07_last_pair", "c07_hers", .1)
    dip("c07_mask_on", "c07_lets_go")
    dip("c07_under_them", "c07_nobody_saw", .18)

    # Stock main() clips phrases 60 s from either end. These two live
    # entirely outside its playable range. Keep the last five seconds bare.
    end = len(mix.voice)/sr
    for p in F.cfg["audio"]["score"]:
        if p["first"] not in ("c07_n16", "c08_n6"):
            continue
        a = R.lines[p["first"]]["t0"]
        b = min(end-5, R.lines[p["last"]]["t1"])
        if min(end-60, b) > a+3:
            continue  # native player already handled it on a longer edit
        notes = tuple(n or None for n in p["notes"])
        mix.score(a, b, notes)
        if p["first"] == "c07_n16":
            mix.score(a, b, (50, 0, 57, 0, 55, 0, 50))


# Filmkit exposes no pre-duck callback. Limit this in-memory adapter to
# this film's master. Shared source files, voice, ducking and LUFS stay stock.
_write = getattr(audio.Mix.write, "_nolook_original", audio.Mix.write)


def write_nolook(self, key):
    if key == "audio" and film.current() is F and F.dir == HERE:
        finish_beds(self)
    return _write(self, key)


if __name__ != "__main__" and F.dir == HERE:
    write_nolook._nolook_original = _write
    audio.Mix.write = write_nolook


def audit():
    """Run python3 audio_cfg.py after fk . audio. Measure without remixing."""
    import json
    import wave
    import numpy as np
    from scipy.io import wavfile
    from scipy.signal import butter, sosfilt, welch
    sr, raw = wavfile.read(F.out / "audio_premaster.wav", mmap=True)
    assert sr == audio.SR and len(raw) == round(R.shots[-1].stop*sr/F.fps)
    cues = sorted([round(s.start/F.fps+t*s.duration, 3), name]
                  for s in R.shots for name, t, _ in CUES[s.action])
    assert cues == json.loads((F.out / "audio_cues.json").read_text())
    assert json.loads((F.out / "words.json").read_text()) == [
        w for line in R.lines.values() for w in line["words"]]
    voice = np.zeros(len(raw), np.float32)
    for line in R.lines.values():
        i = round(line["t0"]*sr)
        x = audio.voice_clip(HERE / F.cfg["timeline"]["vo_dir"] / (line["id"]+".wav"))
        voice[i:i+len(x)] += x
    voice *= min(1., .89/np.max(abs(voice)))

    def db(x):
        return round(float(20*np.log10(max(1e-6, float(x)))), 1)

    def level(x):
        return db(audio.rms(x))

    with wave.open(str(F.out / "audio.wav")) as master:
        assert (master.getframerate(), master.getsampwidth(), master.getnchannels()) == (sr, 3, 2)
        assert abs(master.getnframes()-len(raw)) < sr/100
        for name, line in R.lines.items():
            i, j = [round(line[t]*sr) for t in ("t0", "t1")]
            v = voice[i:j]
            bg = raw[i:j] - v[:, None]
            active = sosfilt(butter(1, 10, fs=sr, output="sos"), abs(v)) * 29 > .55
            assert active.any(), name
            master.setpos(i)
            data = np.frombuffer(master.readframes(j-i), np.uint8).reshape(-1, 3)
            x = (data @ np.array([1, 256, 65536], np.int32) + 8388608) % 16777216 - 8388608
            x = x.astype(np.float32)/8388608
            print("line", name, level(v[active]), level(bg[active]), level(x), db(max(abs(x.max()), abs(x.min()))))
    # 100 ms nonvoice RMS curves and integrated power in three frequency bands.
    for key in ("canvas", "c03_big_umbrella", "c05_max_eye_opens", "c05_piano_crash",
                "c06_it_is_said", "c07_silence", "c07_face_plant", "c07_lets_go",
                "c07_has_her", "c08_away"):
        shot = next(s for s in R.shots if s.action == key)
        i = round(shot.start*sr/F.fps)
        bg = raw[i:i+2*sr]-voice[i:i+2*sr, None]
        freq, power = welch(bg.mean(axis=1), sr, nperseg=4096)
        bands = [db(np.sqrt(power[(freq>=lo)&(freq<hi)].sum()*freq[1]))
                 for lo, hi in ((0,250),(250,4000),(4000,24001))]
        print(key, bands, ' '.join(str(round(level(x))) for x in np.split(bg, 20)))
    for name in ("c06_n3", "c07_n9", "c07_n15"):
        shots = [s for s in R.shots if s.line["id"] == name]
        i, j = round(shots[0].start*sr/F.fps), round(shots[-1].stop*sr/F.fps)
        print("hold", name, i/sr, j/sr, level(raw[i:j]-voice[i:j, None]))
    blocks = raw[:len(raw)//480*480].reshape(-1, 960)
    quiet = (blocks.max(axis=1)<.0001) & (blocks.min(axis=1)>-.0001)
    edges = np.flatnonzero(np.diff(np.r_[False, quiet, False])).reshape(-1, 2)
    print("holes below -80 dBFS >=100 ms", [(int(i)/100, int(j)/100) for i,j in edges if j-i>=10])


if __name__ == "__main__":
    audit()

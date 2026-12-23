"""Say No. All times in seconds, relative to a shot or locked line."""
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
L = R.lines
SHOTS = {s.action:s for s in R.shots}

# Recorded air replaces synthetic room tones. Waves in the library are
# synthetic too. Use recorded wind and distant gulls for fair weather.
BED_FILE = {k: ("bed_wind_soft_01", "bed_wind_soft")
            for k in ("room_day", "room_night", "room_hall")}
BED_LEVEL = {k:v*1.5 for k,v in dict(
    room_day=.085, room_night=.065, room_hall=.115, bed_wind_soft=.17,
    bed_city=.14, bed_engine=.13, bed_crickets=.105, bed_crowd_room=.105,
    bed_seagulls=.075, bed_rain=.23, wind_gust=.205, bed_storm=.21).items()}


def location(stage):
    place, light = stage.split(":")
    if light == "storm":
        return ("bed_storm", "bed_rain", "wind_gust")
    if place.startswith("sn_harbour"):
        return ("bed_wind_soft", "bed_seagulls")
    if place == "sn_extra_bus":
        return ("bed_engine",)
    if place in ("hallway", "sn_studio"):
        return ("room_hall", "bed_crowd_room")
    if place in ("sn_town", "sn_front", "front_yard", "school_front", "sn_engine"):
        return ("bed_wind_soft","bed_crickets") if light == "night" else ("bed_city",)
    if place in ("sn_zoo", "sn_extra_field"):
        return ("bed_wind_soft",)
    if light == "night":
        return ("room_night",)
    return ("room_hall",) if place in ("sn_gym","sn_bakery","classroom") else ("room_day",)


BED = {s.stage:location(s.stage) for s in R.shots}
GAINS, CUES = {}, {}


def holds():
    yield L["c05_o1"]["t1"], L["c05_n8"]["t1"]
    yield L["c06_n8"]["t1"], L["c06_n9"]["t0"]
    yield L["c07_n10"]["t0"], SHOTS["c07_scream"].start/F.fps+.12
    yield L["c07_n16"]["t0"], L["c07_o4"]["t0"]


def shape(mix):
    import numpy as np
    def dip(start, stop, gain=0., fade=.18, spots=False):
        i,j,n = (round(t*audio.SR) for t in (start,stop,fade))
        ramp = np.linspace(1,gain,n,dtype=np.float32)[:,None]
        for track in ((mix.beds,mix.foley) if spots else (mix.beds,)):
            track[i-n:i] *= ramp
            track[i:j] *= gain
            track[j:j+n] *= ramp[::-1]
    dip(L["c06_n8"]["t0"]-.48, L["c06_n8"]["t1"], .43, spots=True)
    dip(L["c05_n2"]["t0"], L["c05_n3"]["t1"], .52)
    dip(L["c06_b1"]["t0"], L["c06_b1"]["t1"], .15)
    dip(L["c07_n9"]["t0"], L["c07_r1"]["t1"], .24)
    # Resume on the next unplayed beat when filmkit clips a phrase
    # at its 60-second end margin. Keep the closing question bare.
    end = len(mix.voice)/audio.SR
    for p in F.cfg["audio"]["score"]:
        start, stop = L[p["first"]]["t0"], L[p["last"]]["t1"]
        native = min(stop,end-60)
        if stop <= native:
            continue
        notes = tuple(note if note and (native <= start+3 or start+i*1.12+1.08 > native) else None
                      for i,note in enumerate(p["notes"]))
        mix.score(start,min(stop,end-5),notes)
    for a,b in holds():
        dip(a,b,fade=.07,spots=True)


# Local pre-duck hook, scoped to the Say No master.
_write = getattr(audio.Mix.write, "_sayno_original", audio.Mix.write)


def write_sayno(self, key):
    if key == "audio" and film.current() is F and F.dir == HERE:
        shape(self)
    return _write(self,key)


if __name__ != "__main__" and F.dir == HERE:
    write_sayno._sayno_original = _write
    audio.Mix.write = write_sayno


# Each tuple is a recording, shot second, and maximum length in seconds.
# Gains include the lead's post-review lift.
GAINS = {k:v*1.4 for k,v in dict(
    bamboo_knock=.017, splash_big=.013, splash_small=.008, metal_creak=.006,
    wood_rattle=.008, bed_crowd_out=.004, paper_page=.006, paper_rustle=.006,
    crunch_eat=.007, broom_sweep=.004, steam_hiss=.005, car_door=.009,
    engine_run=.006, referee_whistle=.008, hit_soft=.011, door_creak=.006,
    net_swish=.006, pop_soft=.01, click_metal=.009, whoosh_low=.011,
    car_skid=.006, gasp_one=.003, crowd_cheer=.005,
    applause_small=.006, hand_catch=.012, bike_bell=.006, siren_far=.005,
    car_horn=.005, bed_birds=.005, bed_rain=.012, step_snow_walk=.006,
    phone_buzz=.006, heartbeat=.007, fire_roar=.007, thunder=.01,
    crowd_scream=.006, boat_motor=.011, body_fall=.014, paper_rip=.008,
    bed_seagulls=.004, wind_gust=.009, door_close_wood=.011).items()}


def word(key, name, n=0):
    s = SHOTS[key]
    return [a for a,_,w in s.line["words"] if w.lower().strip(".,!?…")==name][n]-s.start/F.fps


def add(key, sound, t, length=.85):
    s = SHOTS[key]
    assert 0 <= t < s.duration, (key,t,s.duration)
    assert sound in GAINS
    CUES.setdefault(key,[]).append((sound,t/s.duration,length))


def tok(key, t):
    add(key,"bamboo_knock",t+.12,.135)


for key in ("c03_first_tok","c03_pike_tok","c03_question","c03_pizza_tok","c03_see_you",
            "c04_unbutton","c05_yes","c05_tok","c06_family","c07_yes"):
    tok(key,word(key,"yes"))
tok("c01_police",word("c01_police","yes"))
tok("c01_flat_yes",word("c01_flat_yes","tiny"))
tok("c03_driver_tok",word("c03_driver_tok","stops")-.1)
tok("c03_lend",word("c03_lend","lends")-.02)
tok("c04_engine",.28)
tok("c04_pillow",.95)
tok("c05_dream",word("c05_dream","ask"))  # imagined only
# Eleven simultaneous players share three nod times. Sum each unison once.
for i in range(3):
    tok("c05_team",word("c05_team","yes")+.03*i)
tok("c05_up",word("c05_up","yes",1))
tok("c05_leave",word("c05_leave","small"))
for i in range(9):
    tok("c06_windows",word("c06_windows","every")+.17*i)
for i,key in enumerate(("c07_bargain","c07_helpless","c07_helpless")):
    tok(key,word(key,"yes",i))

for key in ("c02_empty_line","c03_first_tok","c03_one_box","c03_mine","c03_lamp",
            "c04_engine","c04_asleep","c04_kevin_eats","c04_pillow","c04_mouths","c07_mine"):
    add(key,"paper_page",SHOTS[key].duration-.25,.5)
for i in range(9):
    add("c01_noes","paper_page",SHOTS["c01_noes"].duration*(i/9)**(1/1.8),.26)

for key,rate in (("c03_pike_pumps",1.35),("c04_dark_hall",1.1*(1-.45*.55)),
                 ("c04_pillow",1.25*(1-.45*.8))):
    t=.5/rate
    while t < SHOTS[key].duration-.15:
        add(key,"gasp_one",t,.31)
        t+=1/rate


def box(key,t):
    add(key,"hit_soft",t,.22)
    add(key,"paper_rustle",t,.33)


period = (SHOTS["c03_doorbell"].duration-.25)/3
for i in range(3):
    add("c03_doorbell","bike_bell",period*i,.39)
    box("c03_doorbell",period*(i+.60))
box("c03_see_you",word("c03_see_you","see")+.6)
box("c03_guard",word("c03_guard","never"))
box("c04_drop",word("c04_drop","drop")+.597)
box("c07_bonk",0)
box("c08_next",SHOTS["c08_next"].duration-.22)
for i in range(4):
    add("c05_ring","phone_buzz",i/.9,.56)
for dt in (-.46,.42):
    add("c07_twice","splash_big",word("c07_twice","waves")+dt,.8)
for i in range(9):
    add("c07_help","step_snow_walk",.1+i*.185,.17)

FIXED = {
    "first_picture":[("splash_big",.47,1.35)],
    "grip_picture":[("metal_creak",.38,.44)],
    "c01_own_mouth":[("pop_soft",.25,.18)],
    "c01_fire_engine":[("siren_far",0,2.42),("car_horn",1.5,.4)],
    "c01_carried":[("crowd_cheer",.08,1.36)],
    "c01_push_ups":[("referee_whistle",.11,.32)],
    "c01_pockets":[("wood_rattle",word("c01_pockets","everything")+.26,.45)],
    "c01_dark":[("splash_big",0,1.05)],
    "c02_no":[("crunch_eat",.18,.31)],
    "c02_milk_away":[("broom_sweep",word("c02_milk_away","asked")+.15,.8)],
    "c02_driver_no":[("steam_hiss",.62,.7)],
    "c02_doors_shut":[("car_door",.39,.27),("engine_run",.62,1.)],
    "c02_team_no":[("referee_whistle",.24,.31)],
    "c02_chair_taken":[("hit_soft",word("c02_chair_taken","two"),.24)],
    "c02_writes":[("paper_rustle",.32,.62)],
    "c02_no_book":[("hit_soft",word("c02_no_book","book",1)+.12,.18)],
    "c02_last_no":[("paper_rustle",word("c02_last_no","six"),.75)],
    "c02_smaller_things":[("paper_rustle",word("c02_smaller_things","ask",1)-.4,.51)],
    "c02_crisp_in_mouth":[("crunch_eat",.6,.44)],
    "c02_big_rock":[("splash_small",.69,.74)],
    "c02_armband":[("metal_creak",.66,.24)],
    "c02_tiny_fish":[("pop_soft",.75,.18)],
    "c02_tips":[("door_creak",.75,.45)],
    "c02_smoke":[("net_swish",word("c02_smoke","goes")-.2,.35)],
    "c02_every_light":[("door_close_wood",word("c02_every_light","so"),.29)],
    "c03_last_piece":[("click_metal",.41,.18)],
    "c03_first_tok":[("broom_sweep",.81,.57)],
    "c03_driver_tok":[("engine_run",word("c03_driver_tok","stops")+.45,1.11)],
    "c03_vanes":[("whoosh_low",.48,.79)],
    "c03_nurses":[("car_skid",0,.49)],
    "c03_pike_orders":[("referee_whistle",.11,.32)],
    "c03_pizza_idea":[("bike_bell",0,.49)],
    "c03_one_box":[("hit_soft",.43,.12),("hit_soft",.84,.12)],
    "c03_carried":[("crowd_cheer",.08,1.36)],
    "c03_president":[("applause_small",.62,1.8)],
    "c03_kevin_omar":[("bed_seagulls",.46,.68)],
    "c03_deal":[("crunch_eat",word("c03_deal","ask")+1.98,.32)],
    "c03_rule_two":[("broom_sweep",word("c03_rule_two","can't")-.05,.73)],
    "c03_shake":[("hand_catch",.9,.21)],
    "c03_moped":[("engine_run",0,1.87),("car_skid",.46,.27)],
    "c03_out_and_in":[("paper_rustle",.62,.6),("bike_bell",1.18,.45)],
    "c03_lamp":[("wood_rattle",.55,.84)],
    "c04_run":[("step_snow_walk",.11,1.66)],
    "c04_coat":[("click_metal",.51,.26)],
    "c04_unbutton":[("net_swish",word("c04_unbutton","yes")+.38,.72)],
    "c04_engine":[("siren_far",.88,2.42),("car_horn",2.31,.4)],
    "c04_let_go":[("net_swish",word("c04_let_go","knees")+.15,.54),
                  ("hand_catch",word("c04_let_go","knees")+.58,.22)],
    "c04_cake":[("bed_birds",.1,2.48)],
    "c04_kevin_eats":[("crunch_eat",.21,.32)],
    "c04_heavy":[("hit_soft",.48,.21)],
    "c04_sleeve":[("bed_rain",0,3.94),("paper_rustle",1.26,.8)],
    "c05_door":[("door_close_wood",1.19,.51)],
    "c05_offer":[("paper_rustle",.49,.52)],
    "c05_car":[("engine_run",0,1.56)],
    "c05_shoes":[("splash_small",.77,.78)],
    "c06_air":[("applause_small",0,2.22)],
    "c06_gold":[("door_creak",.32,.32)],
    "c06_lens":[("click_metal",.37,.14)],
    "c06_fall":[("click_metal",word("c06_fall","foot"),.32),
                ("body_fall",word("c06_fall","foot"),.28)],
    "c06_clap":[("applause_small",0,1.6)],
    "c06_shop":[("fire_roar",0,3.71)],
    "c06_belt":[("splash_big",.48,1.39)],
    "c06_boxes":[("paper_rustle",.48,.62)],
    "c06_book":[("paper_page",.21,.4)],
    "c06_dry":[("wind_gust",0,3.3)],
    "c06_tide":[("splash_small",.18,.61),("splash_small",1.12,.61)],
    "c06_chart":[("thunder",.66,2.75)],
    "c07_listen":[("referee_whistle",.24,.36)],
    "c07_whistle":[("referee_whistle",.44,.43),("referee_whistle",1.53,.33)],
    "c07_sea":[("splash_big",.35,1.3)],
    "c07_three_hundred":[("bed_crowd_out",0,2.6)],
    "c07_twice":[("wood_rattle",.12,.68)],
    "c07_pull":[("net_swish",.16,.42),("gasp_one",.97,.4)],
    "c07_strain":[("metal_creak",.52,.51)],
    "c07_arc":[("paper_page",1.04,.48)],
    "c07_bonk":[("body_fall",0,.24)],
    "c07_read":[("paper_rustle",.21,.71)],
    "c07_scream":[("crowd_scream",.16,1.43)],
    "c07_help":[("crowd_scream",.1,1.78),("boat_motor",.13,4.5),
                ("net_swish",1.32,.56),("wood_rattle",1.39,.47)],
    "c07_off":[("gasp_one",1.03,.4)],
    "c07_swept":[("splash_big",word("c07_swept","wave")-.37,1.3)],
    "c07_doubt":[("heartbeat",.31,1.53)],
    "c07_admit":[("splash_small",.68,.83)],
    "c08_noise":[("bed_crowd_out",0,3.1)],
    "c08_five":[("click_metal",word("c08_five","five",1),.25)],
    "c08_blind":[("paper_rip",word("c08_blind","blind")-.16,.54)],
    "c08_gift":[("paper_rustle",.4,.7)],
    "c08_beans":[("pop_soft",word("c08_beans","chest"),.22)],
    "c08_cold":[("crunch_eat",.64,.43)],
    "c08_sunday":[("bed_seagulls",.65,.71)],
    "c08_fear":[("heartbeat",.36,1.48)],
    "c08_record":[("paper_rustle",.16,1.1),("paper_rustle",word("c08_record","six"),.93)],
    "c08_breakfast":[("bed_birds",0,1.7)],
    "c08_no":[("crunch_eat",.17,.32)],
    "c08_slide":[("broom_sweep",.16,.9)],
    "c08_next":[("paper_page",0,.44)],
}
for key, events in FIXED.items():
    for event in events:
        add(key,*event)
for events in CUES.values():
    events.sort(key=lambda item:item[1])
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
                  for s in R.shots for name, t, _ in CUES.get(s.action,()))
    assert cues == json.loads((F.out / "audio_cues.json").read_text())
    from collections import Counter
    print("placements",dict(Counter(s.line["id"][:3] for s in R.shots for _ in CUES.get(s.action,()))))
    print("tok count",sum(name=="bamboo_knock" for _,name in cues))
    margins = {}
    mastered = []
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
            margins[name] = level(v[active])-level(bg[active])
            mastered.append(level(x))
            print("line", name, level(v[active]), level(bg[active]), level(x), db(max(abs(x.max()), abs(x.min()))))
    worst = min(margins,key=margins.get)
    print("lines",len(margins),"min voice margin",worst,round(margins[worst],1),"master RMS",min(mastered),max(mastered))
    index = json.loads((audio.lib().parent/"index.json").read_text())
    sources = {x["name"]:x["files"] for x in index["sounds"]}
    used = {name for _,name in cues}
    used.update(BED_FILE.get(k,(None,k))[1] for names in BED.values() for k in names)
    assert all(f["source"].isdigit() for k in used for f in sources[k])
    print("recorded categories",len(used),"events",len(cues))
    # Power by frequency band and 100 ms RMS curves, without the voices.
    for key in ("c03_first_tok","c03_doorbell","c05_tok","c06_windows","c06_belt",
                "c07_whistle","c07_bonk","c07_break","c07_help","c07_one_wave"):
        shot = SHOTS[key]
        i = round(shot.start*sr/F.fps)
        bg = raw[i:i+2*sr]-voice[i:i+2*sr, None]
        freq, power = welch(bg.mean(axis=1), sr, nperseg=4096)
        bands = [db(np.sqrt(power[(freq>=lo)&(freq<hi)].sum()*freq[1]))
                 for lo, hi in ((0,250),(250,4000),(4000,24001))]
        print(key, bands, ' '.join(str(round(level(x))) for x in np.split(bg, 20)))
    for a,b in holds():
        i,j = round(a*sr),round(b*sr)
        bg = raw[i:j]-voice[i:j,None]
        assert not bg.any(), (a,b,level(bg))
        print("hold",round(b-a,2),"s")
    blocks = raw[:len(raw)//480*480].reshape(-1, 960)
    quiet = (blocks.max(axis=1)<.0001) & (blocks.min(axis=1)>-.0001)
    edges = np.flatnonzero(np.diff(np.r_[False, quiet, False])).reshape(-1, 2)
    print("holes below -80 dBFS >=100 ms", [(int(i)/100, int(j)/100) for i,j in edges if j-i>=10])


if __name__ == "__main__":
    audit()

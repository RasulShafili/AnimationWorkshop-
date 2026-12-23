"""Heavier. All times in seconds, relative to a shot or locked line."""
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
from hv_kit import SWEEPS, P
from filmkit.lib import M, A, SL, K
SHOTS = {s.action:s for s in R.shots}
CUES = {}
GAINS = {k:v*1.4 for k,v in dict(
    bamboo_knock=.009, metal_creak=.006, wood_rattle=.008, paper_page=.006,
    paper_rustle=.006, crunch_eat=.007, broom_sweep=.004, car_door=.009,
    engine_run=.006, hit_soft=.015, door_creak=.006, net_swish=.006,
    click_metal=.009, whoosh_low=.009, car_skid=.006, crowd_cheer=.005,
    hand_catch=.009, siren_far=.005, car_horn=.004, bed_birds=.005,
    step_snow_walk=.006, phone_buzz=.006, heartbeat=.007, body_fall=.013,
    wind_gust=.009, door_close_wood=.011, keys_jingle=.004, plate_set=.004,
    camera_shutter=.005, ice_crack=.007, sneeze=.006, finger_snap=.007,
    gate_metal_creak=.006, crowd_laugh=.003, wings_flap=.004,
    rumble_low=.009, sword_shing=.005, slam_heavy=.011).items()}


def spot(key, sound, t=0., length=.65):
    s = SHOTS[key]
    assert 0 <= t < s.duration and sound in GAINS, (key,t,s.duration)
    CUES.setdefault(key,[]).append((sound,t/s.duration,length))


def word(line, token, n=0):
    return [a for a,_,w in L[line]["words"] if w.lower().strip(".,!?…")==token][n]


def on(line, token, sound, delay=0., length=.65, n=0):
    # Resolve again after a recut, including events that carry over a cut.
    when = word(line,token,n)+delay
    s = next(s for s in R.shots if s.start/F.fps <= when < s.stop/F.fps)
    spot(s.action,sound,when-s.start/F.fps,length)


# One 57 Hz soft impact recording. No variants, no recalled or true answers.
JUMPS = ("c02_b2","c03_b1","c03_n6","c03_b2","c04_n2","c08_m1")
for line in JUMPS:
    on(line,"slept" if line=="c04_n2" else "fine","hit_soft")
for key in SWEEPS:
    if key in SHOTS:
        spot(key,"whoosh_low",0,.36)

# Opening and Monday
spot("c01_team","step_snow_walk",.03)
spot("c01_grips","door_creak",.04,.53)
spot("c01_reveal","net_swish",.15)
on("c01_n1","sandwich","crunch_eat",.22,.48)
spot("c01_ink","wood_rattle",.45)
spot("c01_iron","click_metal",.18,.2)
spot("c01_ear","wings_flap",.31)
spot("c01_strand","wind_gust",0,1.6)
spot("c01_anchor","metal_creak",.16)
spot("c01_split","ice_crack",.2)
for dt in (0,.21):
    on("c01_n5","one","bamboo_knock",dt,.15)
spot("c02_carry","paper_rustle",.2)
spot("c02_shift","keys_jingle",.31,.29)
spot("c02_shop","paper_rustle",.05)
spot("c02_cello","wood_rattle",.48,.34)
spot("c02_lesson","paper_page",.4)
on("c02_n2","jump","step_snow_walk",.06)
spot("c02_offer","paper_rustle",.36)
spot("c02_fists","hand_catch",.43,.24)
spot("c02_scrap","engine_run",.1,2.9)
on("c02_n4","fridges","slam_heavy")
on("c02_n4","goose","camera_shutter",.07,.3)
on("c02_o1","angry","paper_page",.11,.38)
spot("c02_car","engine_run",0,2.45)
spot("c02_return","metal_creak",.26)
spot("c02_tons","click_metal",.13)
spot("c02_practise","plate_set",2.16,.25)
spot("c02_align","broom_sweep",.52,.43)
spot("c02_post","paper_page",.48)
spot("c02_name","paper_rustle",.14)
spot("c02_read","paper_page",.1)
on("c02_n9","put","paper_rustle")
spot("c02_crack","ice_crack",1.74,.86)

# Scale, lockers and hill
spot("c03_n1_2","click_metal",.54,.19)
spot("c03_n1_3","click_metal",SHOTS["c03_n1_3"].duration*.47,.26)
spot("c03_n2_1","metal_creak",.58)
for k in ("c03_n2_2","c03_n3_2"):
    spot(k,"paper_rustle",.06,1.05)
spot("c03_n3_1","click_metal",.12,.32)
for t in (.51,.97):
    spot("c03_n3_3","bamboo_knock",t,.14)
on("c03_n5","bumps","car_door",.05)
on("c03_n5","bumps","body_fall",.08,n=1)
on("c03_n13","throws","net_swish")
spot("c03_n13_3","door_close_wood",.25)
spot("c03_n14_1","paper_rustle",.13,.41)
spot("c03_n6_3","plate_set",.49,.22)
on("c03_n6","storm","wind_gust",0,2.38)
spot("c03_n8_1","step_snow_walk",SHOTS["c03_n8_1"].duration*.49)
spot("c03_n8_2","net_swish",1.23)
spot("c03_o2_1","hand_catch",1.85)
walk_period = .92 + .13*M.body("BEN")["belly"]
for t in (walk_period*i/2 for i in range(4)):
    spot("c03_n9_1","door_close_wood",t,.24)
spot("c03_n9_2","broom_sweep",.76)
spot("c03_n10_1","engine_run",.1,3)
spot("c03_n10_2","wood_rattle",0,1)
spot("c03_n10_3","car_skid",.73,.85)
spot("c03_n11_1","slam_heavy")
on("c03_n11","stops","metal_creak")
on("c03_n11","runs","step_snow_walk",0,1.49)
spot("c03_n12_1","broom_sweep",.25)
spot("c03_n12_2","bed_birds",.3,1.9)

# Friday
spot("c04_n1_2","door_creak",.15)
on("c04_n1","sandwich","crunch_eat",.09)
spot("c04_n2_1","net_swish",.13)
spot("c04_n3_1","door_creak",.21)
on("c04_n3","sneeze","sneeze",-.12,.59)
spot("c04_n3_3","net_swish",.55)
spot("c04_n3_3","body_fall",.79)
spot("c04_n3_3","paper_rustle",1.06)
spot("c04_n4_1","crowd_cheer",0,2.85)
on("c04_n4","arm","hand_catch",.13)
spot("c04_n5_1","crowd_laugh",.04,.65)
on("c04_n6","sound","finger_snap",0,.105)
spot("c04_n7_1","car_door",.6)
spot("c04_n7_2","metal_creak",.17)
spot("c04_n7_3","siren_far",.1,1.71)
spot("c04_n8_1","broom_sweep",.48)
for i in range(2):
    on("c04_n8","fine","door_creak",-.06,n=i)
on("c04_n8","third","ice_crack")
on("c04_n8","third","body_fall",.41)
spot("c04_n9_1","broom_sweep",.2,.86)
on("c04_n10","it's","wood_rattle",.04,1.24)
spot("c04_n11_1","door_creak",.9)
spot("c04_n11_2","door_close_wood",.91,.41)

# Notebook and letter
on("c05_n2","gate","gate_metal_creak",0,1.3)
spot("plaster_in","step_snow_walk",.14,1.28)
on("c05_n2","notebook","paper_page",-.32)
spot("recorded","bamboo_knock",.36,.15)
on("c05_n4","i'm","paper_rustle",0,.52)
on("c05_n4","times","paper_page",0,.31,1)
on("c05_n5","pocket","paper_rustle",-.12,.36)
spot("goose_time","paper_page",.13,.32)
spot("alone","gate_metal_creak",.1,.81)
on("c05_n7","take","paper_rustle",0,1)
spot("unfolding","paper_page",.19,.92)

# Run and cable failure
spot("bus_reply","metal_creak",.23,.41)
spot("read_note","paper_rustle",.1,.29)
def downhill_steps():
    # Same integrated perspective and support phase as downhill and la_moves._run0.
    line = L["c06_n5"]
    stage = SHOTS["six_boards"].stage
    period = .56*(1+.14*M.body("BEN")["belly"])
    speed = A.Walk("BEN",0,1,1,gait="run").v
    def cycle(t):
        return .37+sum(273*t/20/speed*K.PPM/SL.ppm(stage,P.slope(315+273*t*j/20)+188)
                       for j in range(20))/period
    stop = line["t1"]-line["t0"]
    target = .5
    while target < cycle(stop):
        lo, hi = 0, stop
        for _ in range(15):
            mid = (lo+hi)/2
            if cycle(mid)<target:
                lo = mid
            else:
                hi = mid
        on("c06_n5","you","door_close_wood",hi+line["t0"]-word("c06_n5","you"),.19)
        target += .5


downhill_steps()
on("c06_n5","windows","wood_rattle",-.27,.75)
for dt in (0,.51,1.38,1.92):
    on("c06_n5","car","car_horn",dt,.34)
spot("halfway","wind_gust",.1,1.7)
on("c06_n6","waves","net_swish",-.18,.32)
on("c06_n7","groans","metal_creak")
spot("rusted","gate_metal_creak",.53,1.6)
on("c06_n9","breaks","click_metal",0,.25)
on("c06_n9","breaks","ice_crack",0,.32)
on("c06_n9","breaks","rumble_low",.04,1.8)
on("c06_n9","seven","whoosh_low",.1,1.7)
on("c06_n9","cable","metal_creak",-.1)
on("c06_n9","starts","wind_gust",-.12,1.47)

# Rescue
on("c07_n1","grab","hand_catch",.16)
on("c07_n1","sit","door_close_wood",.34,.37)
on("c07_n2","tight","sword_shing",-.08,.52)
on("c07_n2","stops","metal_creak")
spot("c07_fist","door_creak",.2)
on("c07_n5","cracks","ice_crack",-.08)
on("c07_n5","not","wood_rattle")
on("c07_n6","press","door_close_wood",.26,.24)
on("c07_n6","flat","door_close_wood",.12,.26)
on("c07_n6","crack","wood_rattle",-.2,.33)
on("c07_n6","goes","ice_crack")
on("c07_n7","runs","step_snow_walk",-.15,1.29)
spot("c07_falls","door_creak",.14)
on("c07_n10","takes","hand_catch",.34,.33)
on("c07_n10","then","step_snow_walk",.11,1.19)
on("c07_n10","three","hand_catch",.17,.3)
on("c07_n10","grandmothers","step_snow_walk",.4,1.28)
for token in ("-eight","-nine","one"):
    on("c07_n10",token,"hand_catch",0,.29)
on("c07_n11","breaking","ice_crack",-.34,.77)
on("c07_n11","down","heartbeat",0,1.36)
on("c07_n13","fifty","door_creak",0,.49)
for dt in (-.13,.13,.46,.82):
    on("c07_n13","slide","step_snow_walk",dt,.83)
on("c07_n14","drops","whoosh_low",0,.76)
on("c07_n14","stops","step_snow_walk",-.37,.51)
on("c07_n14","stops","metal_creak",0,.34)
on("c07_n15","holding","net_swish")
for dt in (.65,2.33):
    on("c07_n16","walk","step_snow_walk",dt,.57)
on("c07_n16","step","engine_run",0,1.9)
spot("c07_dock","click_metal",.73,.36)
on("c07_n17","opens","door_creak",-.15,.85)
on("c07_n17","opens","door_close_wood",.76,.22)
on("c07_n17","rosie","step_snow_walk",-.24,1.37)
on("c07_n18","put","plate_set",.38,.27)
on("c07_n19","hugs","net_swish",-.13,.46)
on("c07_n19","lose","step_snow_walk",.12,.45)

# Return
on("c08_n1","weighed","paper_rustle")
on("c08_n1","twice","paper_rustle",0,.32)
spot("eight_names","paper_rustle",.47)
spot("eight_cello","wood_rattle",.34,.32)
on("c08_n4","pick","door_creak")
on("c08_n4","again","whoosh_low",.16)
on("c08_n4","land","paper_rustle",.1)
on("c08_n4","land","body_fall",.49)
spot("eight_loud","phone_buzz",.15,.34)
on("c08_n6","shopping","door_close_wood",-.41)
on("c08_n6","everybody","paper_rustle",0,.94)
on("c08_n6","bag","paper_page",.17,.49)
on("c08_n8","crack","ice_crack",-.18,.52)
for dt in (-.16,.16):
    on("c08_n9","move","broom_sweep",dt,.74)
spot("eight_grip","net_swish",.28,.55)
for events in CUES.values():
    events.sort(key=lambda item:item[1])

# Recorded air indoors. Secondary layers use the lower filmkit bed gains.
BED_FILE = {k:("bed_wind_soft_01","bed_wind_soft")
            for k in ("room_day","room_night","room_hall","snow_air")}
BED_LEVEL = {k:v*1.5 for k,v in dict(
    room_day=.085, room_night=.065, room_hall=.115, snow_air=.115,
    bed_wind_soft=.17, bed_city=.14, bed_engine=.13, bed_crowd_room=.085,
    bed_crowd_out=.085, bed_rain=.23, wind_gust=.205, bed_storm=.21).items()}


def location(stage):
    place, _, light = stage.partition(":")
    if light=="storm":
        return ("bed_storm","bed_rain","wind_gust")
    if place=="hv_field":
        return ("bed_wind_soft","bed_crowd_out")
    if place=="hv_gorge_station":
        return ("bed_wind_soft","bed_engine")
    if place=="hv_gorge_cabin":
        return ("room_hall","bed_engine")
    if place.startswith("hv_gorge"):
        return ("bed_wind_soft","wind_gust")
    if place=="hv_buses" and light=="night":
        return ("snow_air",)
    if place in ("hv_buses","hv_yard"):
        return ("bed_wind_soft","bed_city")
    if place in ("hv_hill","hv_park","hv_ambulance"):
        return ("bed_city",)
    if place=="hv_zoo":
        return ("bed_wind_soft",)
    if place=="hallway":
        return ("room_hall","bed_crowd_room")
    assert place in ("hv_bedroom","hv_kitchen","hv_hall","hv_cellar","hv_scale"),stage
    return ("room_day" if light=="day" else "room_night",)


BED = {s.stage:location(s.stage) for s in R.shots}


def holds():
    yield word("c04_n6","sound")+.13, L["c04_n7"]["t0"]-.12
    yield L["c05_n8"]["t0"], L["c06_n1"]["t0"]
    yield word("c07_n8","life")+.39, L["c07_b3"]["t0"]
    yield L["c07_n12"]["t0"], L["c07_n13"]["t0"]
    yield L["c07_r3"]["t0"]-.1, L["c07_n19"]["t0"]


def shape(mix):
    import numpy as np
    def dip(start, stop, gain=0., fade=.18, tracks=None):
        i,j,n = (round(t*audio.SR) for t in (start,stop,fade))
        ramp = np.linspace(1,gain,n,dtype=np.float32)[:,None]
        for track in tracks or (mix.beds,):
            track[i-n:i] *= ramp
            track[i:j] *= gain
            track[j:j+n] *= ramp[::-1]

    dip(L["c01_b1"]["t0"],L["c01_b1"]["t1"],.13)
    dip(word("c04_n5","stops"),word("c04_n6","sound")+.1,.12,.38)
    dip(L["c05_n5"]["t0"],L["c05_n7"]["t1"],.5)
    dip(L["c07_n8"]["t0"]+.7,L["c07_b3"]["t1"],.19)
    dip(L["c07_b4"]["t0"],L["c07_b4"]["t1"],.23)
    dip(L["c07_r1"]["t0"],L["c07_b5"]["t1"],.52)
    mom = word("c08_m1","fine")
    dip(mom,mom+.35,.55,.04,(mix.foley,))
    # Resume clipped closing phrases on the original beat grid.
    end = len(mix.voice)/audio.SR
    for phrase in F.cfg["audio"]["score"]:
        start = L[phrase["first"]]["t0"]
        stop = min(L[phrase["last"]]["t1"],end-5)
        native = min(stop,end-60)
        if stop>native:
            notes = [note if note and (native<=start+3 or start+i*1.12+1.08>native)
                     else None for i,note in enumerate(phrase["notes"])]
            mix.score(start,stop,notes)
    for a,b in holds():
        dip(a,b,fade=.022 if a<L["c04_o1"]["t0"] else .12,tracks=(mix.beds,mix.foley))


# Film-local hooks, leaving shared filmkit unchanged.
_write = getattr(audio.Mix.write,"_hv_original",audio.Mix.write)
_ambient = getattr(audio.Mix.ambience,"_hv_original",audio.Mix.ambience)


def write_heavier(self,key):
    if key!="audio" or film.current() is not F or F.dir!=HERE:
        return _write(self,key)
    shape(self)
    # Dynamic loudnorm measured -14.11 LUFS, -1.60 dBTP on this locked VO.
    # Apply the measured trim only on the final PCM pass, before quantization.
    original = audio.ff
    def trimmed(args):
        if "pcm_s24le" in args and "-af" in args:
            args = list(args)
            args[args.index("-af")+1] += ",volume=0.11dB"
        return original(args)
    try:
        audio.ff = trimmed
        return _write(self,key)
    finally:
        audio.ff = original


def ambience(self,names,start,stop):
    if film.current() is not F or F.dir!=HERE:
        return _ambient(self,names,start,stop)
    # Overlap adjacent locations by 360 ms, with a linear crossfade.
    a,b = max(0,start-.18),min(len(self.voice)/audio.SR,stop+.18)
    for j,name in enumerate(names):
        signal = audio.loop(audio.recording(BED_FILE.get(name,(None,name))[1],ambient=True),round((b-a)*audio.SR))
        signal *= (.033,.016,.013)[j]*BED_LEVEL[name]/max(audio.rms(signal),1e-6)
        self.add(self.beds,a,audio.fade(signal,.36))


if __name__!="__main__" and F.dir==HERE:
    write_heavier._hv_original = _write
    ambience._hv_original = _ambient
    audio.Mix.write = write_heavier
    audio.Mix.ambience = ambience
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
    assert sum(name=="hit_soft" for _,name in cues)==len(JUMPS)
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
    for key in ("c02_lie","c03_n9_1","c03_n11_1","c04_n6_1","dear","snaps","c07_split","c07_skid","c07_cars","eight_fine"):
        shot = SHOTS[key]
        trigger = next((t*shot.duration for name,t,d in CUES.get(key,()) if name!="whoosh_low"),.25)
        i = round((shot.start/F.fps+max(0,trigger-.25))*sr)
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

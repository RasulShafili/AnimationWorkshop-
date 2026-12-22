"""Shared SOUND library: build, search, automatic cues and calm music for every film (helper job "sound", 2026-12-22).

  S="python3 longform25/pipeline/sound_index.py"
  $S search "door close wood"         best matches with length, level, use
  $S cue fall_snow                    what an action name would play
  $S draft longform25/<film>          every shot → sounds; lists shots WITHOUT sound (film must have a timeline)
  $S score warm c03_n1 c04_n1         line for film.toml [audio] score (calm phrase of that mood)
  $S build [name ...]                 rebuild the library from the originals (RECIPE below)
  $S unpack                           rebuild lib/ from the small committed pack/*.ogg (other machine, no originals)
  $S pack | table | test | ids        small copies · TABLE.md · checks · Freesound ids for a re-download

A new film needs only this audio_cfg.py  (film.toml: [audio] sfx_dir = "../../sfx_library/_shared/lib"):
    import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "pipeline"))
    from sound_index import film_audio
    CUES, BED, BED_FILE, GAINS, BED_LEVEL = film_audio()
    CUES["c03_ladder"] = [("metal_creak", .4, .8)]          # hand-made cue wins over the table; [] = silence

Owner rules built in: no glass, no water pouring, no beeps/ticks, crowd and animal beds very quiet, indoors = room tone,
music only as calm phrases (filmkit keeps the score out of the first and last 60 s; do not use music_* as a bed there).
"""
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 48000
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "sfx_library"
SHARED = SRC / "_shared"
LIB, PACK, MUSIC = SHARED / "lib", SHARED / "pack", SHARED / "music"
INDEX = SHARED / "index.json"
PEAK = 10 ** (-3 / 20)

# class → (loudness in the library, loudness wanted in the filmkit premix); speech sits near -17 there, and
# the approved films have cues between -39 and -25 (measured 2026-12-22). LUFS, loudest 400 ms.
CLASSES = {"impact": (-21, -28), "foley": (-25, -31), "steps": (-26, -34), "ui": (-27, -32), "voice": (-26, -31),
           "crowd": (-30, -37), "animal": (-30, -36), "nature": (-26, -29), "magic": (-26, -31), "engine": (-27, -34),
           "bed": (-36, -38), "crowdbed": (-40, -44), "room": (-42, -42), "music": (-36, -41)}
BEDS = {"bed", "crowdbed", "room", "music"}

# name | class | source | cuts in seconds ("a-b a-b" = variants, * = whole file) | options | tags | best use
# source: Freesound id (all CC0) or "synth". options: hp=Hz lp=Hz pitch=factor sec=default cue length
RECIPE = """
door_close_wood | impact | 788015 | .38-.95 1.30-1.75 2.18-2.80 | lp=2600 sec=.5 | door close wood shut slam house room | a wooden door shuts (made from a wooden gate, dulled)
door_creak | foley | 588509 | * | hp=150 sec=1.2 | door open wood squeak creak slow | a door opens slowly
door_knock | impact | 485160 553297 | .06-.95;.28-1.0 | hp=60 sec=.8 | door knock wood visitor | knocking on a door
gate_wood | impact | 788015 | .38-1.0 2.18-3.0 | sec=.6 | gate latch wood close fence | garden or farm gate
gate_metal_creak | foley | 399449 | 0-3.0 | hp=120 sec=1.2 | gate metal open creak heavy cemetery | big metal gate moves
metal_creak | foley | 700702 700705 | .05-.75 .80-1.6;.05-1.4 | hp=200 sec=.8 | metal creak squeak ladder locker hinge bus lift | ladder, locker, machine under load
car_door | impact | 437039 784747 | *;1.6-2.1 | sec=.4 | car door close vehicle | car door shuts
car_skid | foley | 479498 481668 | .1-.9;2.5-4.6 | hp=200 sec=1.0 | car tyre skid brake stop bike | braking hard
car_horn | foley | 721413 | * | hp=200 sec=.7 | car horn honk traffic | impatient car
truck_horn | foley | 546528 | 0-2.2 | hp=120 sec=1.3 | truck ship bus horn loud warning | ship or truck horn
engine_run | engine | 398675 | .5-4.9 4.6-9.0 | hp=50 sec=2 | engine motor bus car machine drive | vehicle passes or starts
boat_motor | engine | 454199 | .5-5 5.5-10 | hp=50 sec=2 | boat motor sea engine outboard | motor boat
helicopter | engine | 420442 | .3-5.0 | hp=60 sec=2 | helicopter rotor fly rescue | helicopter passes
drone_hover | engine | 854353 | .5-5.2 | hp=100 sec=2 | drone quadcopter hover robot fly | small drone
siren_far | engine | 757238 | 1.0-5.2 | hp=200 lp=3500 sec=2 | siren police ambulance fire emergency | emergency far away
bike_bell | foley | 383602 383627 | 0-1.4;0-1.6 | hp=300 sec=.8 | bike bicycle bell ring | bicycle bell
school_bell | foley | 14262 | .05-2.2 | hp=300 lp=9000 sec=1.6 | school bell alarm ring class wake clock | lesson starts, alarm clock
ship_bell | foley | 353233 | .08-3.2 | hp=200 sec=1.2 | bell ship single ring brass | one bell stroke
bell_ring | foley | 498676 549897 | 3.55-4.9;0-1.6 | hp=200 sec=1.0 | bell hand shop reception ding | small bell
boxing_bell | foley | 560021 | 1.38-4.2 | hp=300 sec=1.4 | bell boxing round ring start contest | round starts or ends
referee_whistle | foley | 538422 | * | hp=400 sec=.5 | whistle referee sport start stop coach | coach or referee
buzzer_soft | ui | synth | * | sec=.6 | buzzer wrong fail denied gate no | wrong answer, access denied
keys_jingle | foley | 485116 | .1-1.4 | hp=300 sec=.8 | keys metal jingle pocket | keys
coin_drop | foley | 692071 842173 | 0-.8;.38-1.0 | hp=300 sec=.6 | coin money drop table pay | coins fall
coin_flip | foley | 557114 788074 | 0-1.3;* | hp=300 sec=.6 | coin flip toss luck | coin toss
coin_machine | foley | 232549 | .05-2.4 2.3-4.7 | hp=100 sec=1.2 | coin vending machine slot buy | vending machine
toaster_pop | foley | 164554 426370 | .2-.8;.1-.7 | hp=150 sec=.5 | toaster pop kitchen spring lever switch | toaster, lever, spring
sizzle_pan | nature | 873539 | 1-5 6-10 11-15 | hp=150 sec=1.5 | sizzle fry kitchen cook hot lava burn | frying, hot surface
plate_set | foley | 128266 | * | hp=200 lp=6000 sec=.4 | plate dish ceramic table lunch dinner tray | plate on a table (dulled, not glassy)
crunch_eat | foley | 336621 | 0-.95 | hp=300 sec=.7 | eat crunch crisps bite shell snack | biting, crisps
egg_crack | foley | 757511 | 1.58-1.95 | hp=100 sec=.6 | egg crack drop shell break | egg breaks
ice_crack | impact | 336621 757511 | 0-.5 .4-.95;1.1-1.55 | hp=80 pitch=.6 sec=.6 | ice crack freeze frozen break snow | ice grows or cracks (no glass)
paper_page | foley | 751976 551680 | .04-.5;.15-1.2 1.1-2.1 | hp=200 sec=.5 | paper page turn book note letter write map | page, note, map
paper_rustle | foley | 360646 | .9-1.8 1.85-3.1 | hp=200 sec=.8 | paper newspaper rustle fold unfold poster | newspaper, folding
paper_rip | foley | 676626 | * | hp=200 sec=.6 | paper rip tear | tearing paper
camera_shutter | ui | 249750 | * | hp=200 sec=.35 | camera photo selfie shutter click | photo or selfie
phone_buzz | ui | 384485 384486 | 0-.75 1.0-1.75;0-.75 | hp=90 sec=.6 | phone vibrate buzz call message scan | phone on a table, scanner
phone_message | ui | 760369 | * | hp=200 sec=.3 | phone message notification chat pop | message arrives
pop_soft | ui | 242502 882269 | *;0-.35 | hp=120 sec=.25 | pop appear small ui bulb idea button | something small appears
bubble_pop | foley | 507006 882269 | .1-.85;0-.35 | hp=120 sec=.4 | bubble pop soap balloon | bubbles, balloon
click_metal | ui | 126495 126502 | *;* | hp=200 sec=.2 | click metal snap switch lock button tab | switch, lock, can
finger_snap | ui | 807391 | .3-.9 | hp=200 sec=.3 | finger snap claw click magic hand | finger snap
board_flip | ui | synth | * | sec=.7 | board change flip scoreboard rank number split flap departure | ranking board changes
tv_static | ui | 585861 | .2-1.6 1.8-3.4 | hp=200 lp=7000 sec=.6 | tv static radio noise signal screen switch | tv or radio switches
sword_shing | magic | 529019 | * | hp=300 lp=8000 sec=.7 | sword shing metal blade gleam sharp | blade or gleam
step_floor_walk | steps | synth | * | sec=1.6 | footsteps walk floor indoor school shoes steps hall | walking indoors, street (synthetic)
step_floor_run | steps | synth | * | sec=1.4 | footsteps run floor indoor shoes sprint | running indoors, street (synthetic)
step_floor_one | steps | synth | * | sec=.3 | footstep single step floor stop land | one step
step_snow_walk | steps | 335416 | 5.8-8.6 8.7-11.4 11.6-14.3 | hp=150 sec=1.6 | footsteps walk snow grass sand gravel outdoor soft crunch | walking on snow, sand, grass
step_giant | impact | 813053 813056 | .1-1.3;.3-1.5 | hp=35 sec=.8 | footstep giant robot heavy stomp stamp monster | giant, robot, stamp
body_fall | impact | 438305 | 1.95-3.0 3.6-4.7 5.5-6.6 7.7-8.8 9.6-10.7 | hp=50 sec=.7 | body fall drop floor land trip | someone falls
sit_down | foley | synth | * | sec=.5 | sit chair bench down cushion soft bed | someone sits down (synthetic)
cloth_move | foley | synth | * | sec=.5 | cloth jacket hoodie hug cape clothes move swish blanket | hug, jacket, cape (synthetic)
hand_catch | impact | 445673 | .98-1.3 2.84-3.1 4.07-4.3 6.48-7.0 8.08-8.45 | hp=100 sec=.3 | catch hand slap clap skin grab touch high five | catch, grab, high five
hit_soft | impact | 676465 | * | hp=50 sec=.3 | hit thud soft bump | light bump
punch | impact | 517744 | .40-.8 | hp=50 sec=.4 | punch hit fight box | punch
slam_heavy | impact | 879268 | * | hp=30 sec=.7 | slam impact heavy boom big landing crash | big landing
hit_riser | impact | 757897 | .2-2.4 | hp=30 sec=1.4 | dramatic hit reveal shock boom power | shock reveal, power gain
kick_ball | impact | 418552 555042 | .8-1.2;.035-.4 | hp=50 sec=.4 | kick ball football soccer goal | football kick
ball_bounce | impact | 396309 716925 | 2.05-2.6 2.70-3.3 3.58-4.2;0-.5 .65-1.2 1.32-1.9 | hp=60 sec=.5 | ball bounce basketball castle jump | bounce
net_swish | foley | 518048 | .86-1.4 1.58-2.1 3.52-4.0 4.1-4.8 | hp=150 sec=.4 | net swish basketball score rope quick | ball in the net, rope
bamboo_knock | impact | 588244 | 0-.8 | hp=80 sec=.5 | bamboo wood knock tool build hollow chair | wood tools, building
wood_rattle | impact | 637099 | .15-1.0 | hp=100 sec=.6 | lantern drop wood rattle metal object crash clatter | an object falls on wood
piano_crash | impact | 548430 | .4-3.2 | hp=40 sec=1.4 | piano crash comic slam fall | comic crash
ball_roll | foley | 505368 708103 | 0-1.1;.2-2.6 | hp=60 sec=.9 | ball roll table marble wood | rolling ball
pinball | foley | 450270 | .1-.6 2.48-2.95 3.18-3.7 5.27-5.8 | hp=100 sec=.5 | machine flipper claw pinball arcade mechanic | game or claw machine
air_pump | foley | 538779 | .4-2.4 3.8-5.8 6.0-8.0 | hp=150 sec=1.6 | inflate pump air balloon castle tyre | inflating
steam_hiss | foley | 211096 | .3-1.8 2.0-3.5 | hp=300 sec=.9 | steam hiss smoke extinguish cool pressure | steam, a flame goes out
broom_sweep | foley | 706442 | 1.8-3.3 3.5-5.0 | hp=200 sec=1.0 | broom sweep scratch chalk clean floor | sweeping, chalk scratching
squelch | foley | 148974 | * | hp=150 sec=.35 | squelch slime tomato mud puff | slime, comic puff
splat | foley | 159662 | * | hp=100 sec=.4 | splat food cake tomato throw | food hits something
party_popper | impact | 26349 | * | hp=80 sec=.5 | party popper confetti celebrate birthday | confetti
fireworks | impact | 651331 | 0-2.6 5.9-8.7 | hp=50 lp=9000 sec=1.6 | fireworks explosion celebrate night boom crash | fireworks, distant explosions
whoosh_low | foley | 422495 830856 | *;* | hp=40 sec=.4 | whoosh low fast swing throw pass | short swing
whoosh_air | foley | synth | * | sec=.8 | whoosh air fly throw jump fast pass wind | flying, throwing, fast move (synthetic)
power_up | magic | synth | * | sec=1.0 | power up magic glow rise energy start genius | power switches on (synthetic)
power_down | magic | synth | * | sec=.9 | power down off fail die lose weak | power dies (synthetic)
shimmer | magic | 879797 880768 | 0-2.0;0-1.5 | hp=300 lp=9000 sec=1.0 | shimmer sparkle magic idea genius star shine glow | idea, magic, tenderness
wind_chime | magic | 644684 | 3.1-5.2 8.4-10.4 11.0-13.0 | hp=400 lp=9000 sec=1.0 | chime wind bell magic light memory calm | soft change, memory
fire_burst | nature | 381855 | 0-2.45 | hp=40 sec=1.2 | fire burst flame ignite blast dragon | a flame shoots out
fire_ignite | nature | 186374 | 1.25-3.4 | hp=50 sec=1.0 | fire ignite light bonfire candle match | a fire is lit
fire_roar | nature | 563138 | .5-5.3 6-10.8 | hp=50 sec=1.8 | fire roar flame thrower burn big | long flame
thunder | nature | 237732 | 6.2-10.9 11-15.8 | hp=30 sec=2.0 | thunder storm lightning rumble sky | thunder
rumble_low | nature | 554136 | 1-5.8 6-10.8 | hp=30 sec=1.8 | rumble earthquake volcano shake deep danger | ground shakes, danger
wind_gust | nature | 726317 | .5-5.2 | hp=80 sec=1.6 | wind gust blow cold high window | gust, great height
splash_big | nature | 829676 425140 | *;.5-1.5 | hp=80 sec=.7 | splash water jump sea lake fall | someone or something falls in water
splash_small | nature | 398039 | 0-.8 | hp=100 sec=.5 | splash water small fish drop | fish, small splash
water_plop | nature | 406071 406072 | *;* | hp=100 sec=.4 | water plop drop stone lake | a stone in water
splash_jump | nature | 195877 | 12.0-15.5 | hp=80 sec=1.4 | splash jump sea harbour dive wave water | someone jumps into the sea
wings_flap | animal | 689998 | .8-2.0 | hp=100 sec=.9 | bird wings flap fly pigeon away | bird flies away
chicken_scared | animal | 642879 | 0-1.9 | hp=150 sec=.8 | chicken bird scared goose funny squawk | scared chicken
dog_bark | animal | 483180 535457 630648 | .28-.7;*;.7-1.1 | hp=120 sec=.4 | dog bark pet | dog
cat_meow | animal | 262306 817884 476484 | *;*;.1-1.2 | hp=150 sec=.5 | cat meow pet | cat
squirrel_chirp | animal | 640992 640993 | .15-.5;.54-.9 | hp=500 sec=.3 | squirrel chirp small animal bird | small animal
whale_song | animal | 684188 171945 | .1-4.8;10-14.8 | hp=60 sec=2 | whale song sea deep under water | whale
heartbeat | impact | 232481 | .05-2.7 2.85-5.5 | hp=30 lp=400 sec=1.6 | heartbeat fear tension emotion love hold | tension, tenderness
gasp_one | voice | 333412 | .1-1.4 | hp=120 sec=.8 | gasp surprise person shock breath | one person gasps
crowd_gasp | crowd | 763875 764102 | .55-2.6;.95-2.6 | hp=120 sec=1.2 | crowd gasp shock surprise people | crowd is shocked
crowd_cheer | crowd | 267246 | .1-3.4 3.2-6.4 | hp=120 sec=1.6 | crowd cheer win stadium arena yes | crowd cheers
crowd_scream | crowd | 479895 675049 | .1-3.0 3.2-6.3;.05-2.4 | hp=150 lp=6000 sec=1.3 | crowd scream panic fear run | panic
crowd_laugh | crowd | 480750 | .3-3.1 4.0-6.9 8.0-11.0 | hp=150 sec=1.4 | crowd laugh funny party group people | group laughs
applause_small | crowd | 333387 858309 | .1-3.0 2.6-5.3;.3-3.2 | hp=150 sec=1.6 | applause clap small crowd class proud | small group claps
applause_big | crowd | 777709 432327 | .3-4.4 4.4-8.6;.8-5.2 | hp=150 sec=1.8 | applause clap big crowd stadium show | hall claps
sneeze | voice | 692845 736456 | .9-1.9;.05-.7 | hp=120 sec=.8 | sneeze person cold allergy | sneeze
cough | voice | 317439 | .35-1.1 2.15-2.6 | hp=120 sec=.6 | cough person sick smoke | cough
room_day | room | synth | bed | | room tone indoor quiet air home class | every indoor scene by day
room_night | room | synth | bed | | room tone indoor night low quiet bedroom fridge | indoor scenes at night
room_hall | room | synth | bed | | room tone hall gym large indoor corridor | gym, hall, corridor
bed_birds | bed | 427085 | bed | hp=400 | birds forest park garden morning day outdoor | park, garden, forest by day
bed_wind_soft | bed | 181253 | bed | hp=90 lp=1600 | wind breeze outdoor calm hill roof night | quiet outdoor, roof, night street
bed_waves | bed | synth | bed | | sea waves beach shore boat water | beach, boat
bed_stream | bed | 818647 | bed | hp=150 | stream river brook water valley | river
bed_waterfall | bed | 348822 | bed | hp=100 | waterfall water loud river | waterfall
bed_rain | bed | 768870 | bed | hp=150 lp=8000 | rain weather storm outside wet | rain outside
bed_storm | bed | 237732 | bed:6.6-21.2 | hp=40 | storm rain thunder danger sky | storm
bed_crickets | animal_bed | 647381 | bed | hp=2000 lp=11000 | crickets grasshopper night summer field outdoor | summer night
bed_seagulls | animal_bed | 699979 | bed | hp=200 | seagull harbour sea beach birds | harbour, beach
bed_city | bed | 325506 | bed | hp=80 | city street traffic outdoor day town | street, town
bed_fire | bed | 563138 | bed | hp=60 | fire burn flame big danger | near a big fire
bed_engine | bed | 398675 | bed | hp=50 | engine bus car ferry inside drive | inside a bus or ferry
bed_crowd_room | crowdbed | 260122 | bed | hp=150 lp=5000 | crowd murmur indoor people talk class hall party | people talk indoors
bed_crowd_out | crowdbed | 405308 | bed | hp=150 lp=5000 | crowd festival outdoor people market stadium wait | people outdoors, stadium before the show
bed_cafeteria | crowdbed | 524629 | bed | hp=150 lp=5000 | cafeteria cafe restaurant people lunch | cafe, school lunch
bed_playground | crowdbed | 479539 | bed | hp=200 lp=5000 | playground children school yard kids outdoor | school yard
bed_airport | crowdbed | 376199 | bed | hp=120 lp=5000 | airport station terminal hall travel people | airport, station
"""
CLASSES["animal_bed"] = (-42, -48)
BEDS.add("animal_bed")
OUT_OF_LIBRARY = {
    "369070 529144 861043": "glass (owner rule)", "859767": "water/coffee pouring (owner rule)",
    "860182 418431": "gunshot, hot", "725731": "helicopter, clipped", "396529": "shipyard noise named schoolyard, clipped",
    "668978": "heart-monitor beep (owner: no beeps)", "703657": "music with voices", "98183": "loud fair ride",
    "532683": "street with police siren", "473723": "kitchen recording named street, content unknown",
    "438330": "woman screams + tray", "701100": "heartbeat, clipped", "233301": "loud cafeteria",
    "653920": "crowd with long gaps", "507380": "loud gulls", "376200": "second airport, louder",
    "693460": "almost silent wind", "637742": "weak boat motor", "854382": "loud drone", "819894": "close siren",
    "671409": "rain, hissy", "700776": "weak crash", "383421 381410": "net with court noise",
    "buzzer.wav": "no source file → own soft buzzer",
}


def recipe():
    out = {}
    for row in RECIPE.strip().splitlines():
        name, cls, src, cuts, opts, tags, use = (x.strip() for x in row.split("|"))
        o = dict(x.split("=") for x in opts.split())
        out[name] = dict(cls=cls, src=src.split(), cuts=cuts, tags=tags.split(), use=use, sec=float(o.pop("sec", 1)),
                         **{k: float(v) for k, v in o.items()})
    return out


# ── signal helpers ───────────────────────────────────────────────────────────────────────────────────────────────────
def ff(args, data=None):
    return subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", *args], input=data, check=True,
                          capture_output=True).stdout


def read(path, ch=1):
    raw = ff(["-i", str(path), "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "pipe:1"])
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)


def write(path, a):
    from scipy.io import wavfile
    path.parent.mkdir(parents=True, exist_ok=True)
    a = a[:, 0] if a.ndim == 2 and a.shape[1] == 1 else a
    dither = np.random.default_rng(1).uniform(-.5, .5, a.shape)
    wavfile.write(path, SR, np.clip(np.round(a * 32767 + dither), -32768, 32767).astype(np.int16))


def filt(a, hz, kind, order=2):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(order, hz, kind, fs=SR, output="sos"), a, axis=0)


def kweight(a):
    from scipy.signal import lfilter
    a = a + 1e-9 * np.sign(np.sin(np.arange(len(a)) * .7))[:, None]     # digital silence makes the filter 20x slower (denormals)
    a = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], a, axis=0)
    return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], a, axis=0)


def loud(a, mean=False):
    """Loudest 400 ms in LUFS (mean=True: whole file). Mono counts like the same signal on both speakers."""
    a = a if a.ndim == 2 else a[:, None]
    p = (kweight(a) ** 2).mean(1) * 2
    if mean:
        return -.691 + 10 * np.log10(p.mean() + 1e-12)
    n = int(.4 * SR)
    c = np.concatenate([[0], np.cumsum(np.pad(p, (0, max(0, n - len(p)))))])
    return -.691 + 10 * np.log10(((c[n:] - c[:-n]) / n).max() + 1e-12)


def db(x):
    return 20 * np.log10(max(float(x), 1e-9))


def rms(a):
    return float(np.sqrt(np.mean(np.square(a))))


def fades(a, i, o):
    i, o = min(int(i * SR), len(a) // 3), min(int(o * SR), len(a) // 2)
    if i:
        a[:i] *= np.linspace(0, 1, i)[:, None]
    if o:
        a[-o:] *= (np.cos(np.linspace(0, np.pi, o)) * .5 + .5)[:, None]
    return a


def trim(a, start_db=-30, end_db=-42):
    h = SR // 200
    n = len(a) // h
    e = np.sqrt((a[:n * h].reshape(n, -1) ** 2).mean(1))
    top = e.max()
    s = np.flatnonzero(e > top * 10 ** (start_db / 20))[0]
    t = np.flatnonzero(e > top * 10 ** (end_db / 20))[-1]
    return a[max(0, s * h - int(.006 * SR)):min(len(a), (t + 2) * h)].copy()


def level(a, cls):
    target = CLASSES[cls][0]
    a = a * 10 ** ((target - loud(a, cls in BEDS)) / 20)
    return a * min(1, PEAK / max(abs(a).max(), 1e-9))


def body(a, crest):
    """filmkit caps a cue at -15 dBFS peak, so a dry click or slap would be nearly silent. Very peaky sounds get a short
    small-room tail and soft saturation until peak minus loudness is about `crest` dB."""
    if db(abs(a).max()) - loud(a) <= crest + 1:
        return a
    rng = np.random.default_rng(3)
    n = int(.22 * SR)
    ir = filt(filt(rng.standard_normal(n), 200, "highpass"), 4500, "lowpass") * np.exp(-np.arange(n) / SR / .045)
    ir[:int(.004 * SR)] = 0
    a = np.concatenate([a, np.zeros((n, 1))])
    wet = np.fft.irfft(np.fft.rfft(a[:, 0], 2 * len(a)) * np.fft.rfft(ir, 2 * len(a)))[:len(a), None]
    a = a / abs(a).max() + wet / abs(wet).max() * .22
    for drive in (1.5, 2, 2.8, 4, 5.5):
        out = np.tanh(a / abs(a).max() * drive)
        if db(abs(out).max()) - loud(out) <= crest:
            break
    return trim(out)


def calm_loop(a, seconds=14.0):
    """Calmest part of a field recording, slow level riding, end crossfaded into the start (filmkit reads 14 s)."""
    n, x = int(seconds * SR), int(.8 * SR)
    src, r = a, np.linspace(0, 1, x)[:, None]
    while len(a) < n + x:                                   # short recording: repeat it with a crossfade
        a = np.concatenate([a[:-x], a[-x:] * (1 - r) + src[:x] * r, src[x:]])
    h = SR // 10
    e = np.sqrt((a[:len(a) // h * h].reshape(-1, h * a.shape[1]) ** 2).mean(1)) + 1e-7
    w = (n + x) // h
    if len(e) > w:
        s = min(range(0, len(e) - w, 5), key=lambda i: e[i:i + w].max() / np.median(e[i:i + w])) * h
        a = a[s:s + n + x]
    a = a[:n + x]
    e = np.sqrt((a[:len(a) // h * h].reshape(-1, h * a.shape[1]) ** 2).mean(1)) + 1e-7
    e = np.convolve(np.pad(e, 5, mode="edge"), np.ones(11) / 11, "valid")
    g = np.clip(np.median(e) / e, .35, 2.0)
    a = a * np.interp(np.arange(len(a)), (np.arange(len(g)) + .5) * h, g)[:, None]
    body = a[:n].copy()
    k = min(x, len(a) - n)
    r = np.linspace(0, np.pi / 2, k)[:, None]
    body[:k] = body[:k] * np.sin(r) + a[n:n + k] * np.cos(r)
    return body


# ── synthetic sounds (our own, no licence question) ──────────────────────────────────────────────────────────────────
def noise(rng, seconds, lo, hi):
    a = rng.standard_normal(int(seconds * SR))
    return filt(filt(a, lo, "highpass"), hi, "lowpass")


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(t / attack, 1) * np.exp(-np.maximum(t - attack, 0) / decay)


def put(dst, at, a):
    i = max(0, int(at * SR))
    k = min(len(a), len(dst) - i)
    if k > 0:
        dst[i:i + k] += a[:k]


def one_step(rng, hard=1.0):
    n = int(.22 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(85, 115)
    heel = np.sin(2 * np.pi * (f * t + 25 * (1 - np.exp(-t / .02)) * .02 * 10)) * env(n, .003, .028)
    tap = noise(rng, .22, 500, 2600) * env(n, .001, .012) * .55 * hard
    toe = np.roll(noise(rng, .22, 700, 3500) * env(n, .004, .02), int(rng.uniform(.05, .075) * SR)) * .22
    return (heel + tap + toe) * rng.uniform(.8, 1)


def sweep(rng, seconds, f0, f1, width=.7):
    """Air noise whose colour moves from f0 to f1 (block-wise band-pass in the spectrum)."""
    n, h = int(seconds * SR), 1024
    a = rng.standard_normal(n + 4 * h)
    out, win = np.zeros(n + 4 * h), np.hanning(2 * h)
    fr = np.fft.rfftfreq(2 * h, 1 / SR) + 1
    for i in range(0, n + h, h):
        c = f0 * (f1 / f0) ** min(1, i / n)
        g = np.exp(-(np.log(fr / c) / width) ** 2)
        out[i:i + 2 * h] += np.fft.irfft(np.fft.rfft(a[i:i + 2 * h] * win) * g)
    return out[:n]


def synth(name):
    rng = np.random.default_rng(sum(map(ord, name)))
    out = []
    if name in ("step_floor_walk", "step_floor_run"):
        gap, hard = (.52, 1) if name.endswith("walk") else (.31, 1.5)
        for _ in range(3):
            a = np.zeros(int(3.2 * SR))
            for k in range(int(2.9 / gap)):
                put(a, .01 + k * gap + rng.uniform(-.012, .012), one_step(rng, hard) * (1 if k % 2 else .88))
            out.append(a)
    elif name == "step_floor_one":
        out = [one_step(rng) for _ in range(4)]
    elif name == "sit_down":
        for _ in range(3):
            a = noise(rng, .7, 300, 2200) * env(int(.7 * SR), .09, .1) * .5
            put(a, .12, np.sin(2 * np.pi * 75 * np.arange(int(.3 * SR)) / SR) * env(int(.3 * SR), .012, .05) * .9)
            out.append(a)
    elif name == "cloth_move":
        for _ in range(4):
            a = np.zeros(int(.75 * SR))
            for k in range(rng.integers(2, 4)):
                d = rng.uniform(.16, .3)
                put(a, k * .17 + rng.uniform(0, .04), noise(rng, d, 600, 4200) * np.hanning(int(d * SR)) * rng.uniform(.5, 1))
            out.append(a)
    elif name == "whoosh_air":
        for d, f0, f1 in ((.9, 260, 1000), (.7, 900, 280), (1.2, 220, 800), (.6, 350, 1300)):
            a = sweep(rng, d, f0, f1)
            out.append(a * np.sin(np.pi * np.linspace(0, 1, len(a)) ** .8) ** 2)
    elif name in ("power_up", "power_down"):
        for base in (220, 262):
            n = int(1.3 * SR)
            u = np.linspace(0, 1, n)
            bend = base * 2 ** (u if name == "power_up" else -1.3 * u)
            ph = 2 * np.pi * np.cumsum(bend) / SR
            tone = sum(np.sin(ph * r) * g for r, g in ((1, 1), (1.5, .5), (2.01, .35), (3, .12)))
            air = sweep(rng, 1.3, 600, 2600) if name == "power_up" else sweep(rng, 1.3, 1800, 250)
            shape = u ** 1.2 * np.minimum(1, (1 - u) / .22) if name == "power_up" else (1 - u) ** 1.5 * np.minimum(1, u / .02)
            out.append((tone * .5 + air / rms(air) * .25) * shape)
    elif name == "board_flip":
        for count in (9, 6):
            a = np.zeros(int((count * .062 + .25) * SR))
            for k in range(count):
                c = noise(rng, .05, 900, 4500) * env(int(.05 * SR), .001, .007)
                c += np.sin(2 * np.pi * rng.uniform(300, 360) * np.arange(len(c)) / SR) * env(len(c), .001, .012) * .5
                put(a, k * .062 + (.03 if k == count - 1 else 0), c * (1.3 if k == count - 1 else rng.uniform(.5, .9)))
            out.append(a)
    elif name == "buzzer_soft":
        t = np.arange(int(.6 * SR)) / SR
        a = sum(np.sin(2 * np.pi * 155 * k * t) / k for k in (1, 2, 3, 5)) * (1 + .3 * np.sin(2 * np.pi * 27 * t))
        out.append(a * np.minimum(1, t / .02) * np.minimum(1, (.6 - t) / .06))
    elif name == "bed_waves":               # three slow swells in 14 s, periodic
        n = int(14 * SR)
        t, fr = np.arange(n) / SR, np.fft.rfftfreq(n, 1 / SR) + 1
        low, high = (np.stack([np.fft.irfft(g * np.exp(2j * np.pi * rng.random(len(fr))), n) for _ in range(2)], 1) for g in (
            (fr / 150) ** 2 / (1 + (fr / 150) ** 2) / (1 + (fr / 500) ** 1.5), (fr / 900) ** 2 / (1 + (fr / 900) ** 2) / (1 + (fr / 3500) ** 2)))
        swell = np.zeros(n)
        for at, size in ((1.6, 1), (6.4, .75), (10.9, .9)):
            d = (t - at) % 14
            swell += size * np.sin(np.pi * np.minimum(d, 3.5) / 3.5).clip(0) ** 1.5
        return [low / rms(low) * (.45 + .35 * swell)[:, None] + high / rms(high) * (.05 + .5 * swell ** 2)[:, None]]
    elif name.startswith("room_"):
        n = int(14 * SR)
        fr = np.fft.rfftfreq(n, 1 / SR) + 1
        lo, hi, hum = {"room_day": (90, 700, 0), "room_night": (70, 380, .10), "room_hall": (110, 1100, 0)}[name]
        shape = (fr / lo) ** 2 / (1 + (fr / lo) ** 2) / (1 + (fr / hi) ** 1.6) / np.sqrt(fr)
        chans = []
        for _ in range(2):      # random phase in the spectrum = perfectly periodic, loops without a seam
            s = shape * np.exp(2j * np.pi * rng.random(len(fr)))
            chans.append(np.fft.irfft(s, n))
        a = np.stack(chans, 1)
        a /= rms(a)
        if hum:
            t = np.arange(n) / SR
            a += (np.sin(2 * np.pi * 100 * t) + .4 * np.sin(2 * np.pi * 200 * t))[:, None] * hum
        return [a]
    else:
        raise KeyError(name)
    return [a[:, None] for a in out]


# ── build ────────────────────────────────────────────────────────────────────────────────────────────────────────────
@lru_cache(maxsize=1)
def originals():
    """Freesound id → (audio file, sidecar)."""
    out = {}
    for p in sorted(SRC.rglob("*")):
        if p.suffix.lower() in (".mp3", ".wav") and SHARED not in p.parents and p.name[0].isdigit():
            out.setdefault(re.split(r"[_.]", p.name)[0], p)
    return out


def build_one(name, r):
    from scipy.signal import resample_poly
    import shutil
    bed = r["cls"] in BEDS
    clips, sources = [], []
    if r["src"] == ["synth"]:
        clips = [(a, "synth") for a in synth(name)]
        sources = [dict(id="synth", licence="own, made in sound_index.py")]
    else:
        groups = [g.split() for g in r["cuts"].split(";")]
        for sid, cuts in zip(r["src"], groups, strict=True):
            path = originals()[sid]
            meta = json.loads(path.with_suffix(".json").read_text())
            assert "publicdomain/zero" in meta["license"], (sid, meta["license"])
            sources.append(dict(id=int(sid), title=meta["name"], author=meta["username"], url=meta["url"], licence="CC0"))
            full = read(path, 2 if bed else 1)
            for cut in cuts:
                a, b = (0, None) if cut in ("*", "bed") else map(float, cut.removeprefix("bed:").split("-"))
                clips.append((full[int(a * SR):None if b is None else int(b * SR)], sid))
    files, folder = [], LIB / name
    if folder.exists():
        shutil.rmtree(folder)               # only ever our own generated folder
    for i, (a, sid) in enumerate(clips, 1):
        if "pitch" in r:
            a = resample_poly(a, 100, round(100 * r["pitch"]), axis=0)
        if sid != "synth" or not bed:
            a = filt(a - a.mean(0), r.get("hp", 30), "highpass")
        if "lp" in r:
            a = filt(a, r["lp"], "lowpass")
        if bed:
            a = a if sid == "synth" else calm_loop(a[int(.3 * SR):len(a) - int(.3 * SR)])
        else:
            a = fades(body(trim(a)[:int(4.9 * SR)], 13 if r["cls"] == "impact" else 15), .003, .05)
        a = level(a, r["cls"])
        path = folder / f"{name}_{i:02}.wav"
        write(path, a)
        files.append(measure(path, a, r["cls"], sid))
    return dict(name=name, cls=r["cls"], tags=r["tags"], use=r["use"], sec=r["sec"], files=files, sources=sources,
                **mix_gain(name, r))


def measure(path, a, cls, sid):
    return dict(file=str(path.relative_to(SHARED)), source=sid, seconds=round(len(a) / SR, 2),
                lufs=round(loud(a, cls in BEDS), 1), peak_db=round(db(abs(a).max()), 1))


def crop(a, seconds):
    """Same cut as filmkit Mix.effect: a long recording keeps the part around its peak."""
    n = round(seconds * SR)
    if len(a) > n:
        k = int(np.argmax(abs(a).max(1)))
        s = max(0, min(k - n // 3, len(a) - n))
        a = a[s:s + n]
    return a


def mix_gain(name, r):
    """filmkit sets the RMS of every cue; this finds the RMS that gives the class loudness in the mix."""
    want, vals = CLASSES[r["cls"]][1], []
    for p in sorted((LIB / name).glob("*.wav")):
        a = read(p)
        a = a if r["cls"] in BEDS else crop(a, r["sec"])
        vals.append(db(rms(a)) + want - loud(a, r["cls"] in BEDS))
    g = 10 ** (float(np.mean(vals)) / 20)
    return dict(bed_level=round(g / .033, 3)) if r["cls"] in BEDS else dict(gain=round(g, 4))


def index():
    return json.loads(INDEX.read_text())


def build(names=()):
    rec = recipe()
    old = {e["name"]: e for e in index()["sounds"]} if INDEX.exists() else {}
    for name in names or rec:
        old[name] = build_one(name, rec[name])
        print(f"{name:18} {len(old[name]['files'])} files", flush=True)
    save([old[n] for n in rec if n in old] + [e for n, e in old.items() if n.startswith("music_")])


def save(sounds):
    INDEX.write_text(json.dumps(dict(
        about="Shared sounds. Folder name = category for filmkit. lufs: loudest 400 ms (beds: whole file).",
        sfx_dir="../../sfx_library/_shared/lib", excluded=OUT_OF_LIBRARY, sounds=sounds), indent=1, ensure_ascii=False) + "\n")


# ── search ───────────────────────────────────────────────────────────────────────────────────────────────────────────
SAME = {"shut": "close", "slam": "close", "auto": "car", "bicycle": "bike", "footstep": "step", "walking": "walk", "clapping": "applause",
        "scream": "scream", "yell": "scream", "sea": "sea", "ocean": "sea", "beach": "beach", "tv": "tv", "television": "tv",
        "kid": "children", "child": "children", "audience": "crowd", "flame": "fire", "burn": "fire", "tap": "knock"}
IRREGULAR = {"ran": "run", "fell": "fall", "threw": "throw", "threw": "throw", "flew": "fly", "sat": "sit", "caught": "catch", "blew": "blow",
             "wrote": "write", "broke": "break", "froze": "freeze", "frozen": "freeze", "lit": "light", "flies": "fly", "cries": "cry",
             "left": "leave", "leaves": "leave", "gave": "give", "stood": "stand", "ate": "eat", "shook": "shake", "rose": "rise"}


def stem(w):
    w = IRREGULAR.get(w, w)
    if len(w) > 5 and w.endswith("ing"):
        w = w[:-3]
        w = w[:-1] if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "ls" else w
    elif len(w) > 4 and w.endswith(("shes", "ches", "sses", "xes")):
        w = w[:-2]
    elif len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us")):
        w = w[:-1]
    elif len(w) > 4 and w.endswith("ed") and not w.endswith("eed"):
        w = w[:-2]
        w = w[:-1] if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "ls" else w
    return w[:-1] if len(w) > 4 and w.endswith("e") else w      # throw(n)e / slid(e) end up equal on both sides


def words(text):
    return [stem(w) for w in re.findall(r"[a-z]+", text.lower())]


def search(query, limit=8):
    ask = [(q, stem(SAME[w]) if w in SAME else q) for w in re.findall(r"[a-z]+", query.lower()) for q in [stem(w)]]
    hits = []
    for e in index()["sounds"]:
        name, tags, use = words(e["name"]), words(" ".join(e["tags"])), words(e["use"])
        score = sum(max(3 * (w in name) + 2 * (w in tags) + (w in use) for w in pair) for pair in ask)
        found = sum(any(w in name + tags + use for w in pair) for pair in ask)
        if score:
            hits.append((found, score, e))
    return [e for _, _, e in sorted(hits, key=lambda h: (-h[0], -h[1]))][:limit]


# ── action name → sounds. First row whose word is in the action name wins; "sound@place[,seconds]", place = fraction of the
#    shot or "0.3s" from its start. STEP / RUN pick the surface from the stage. "-" = silence on purpose.
CUE_TABLE = """
heal gold cure mend | wind_chime@.08 shimmer@.4
silence quiet hush alone listen think stare | -
genius idea solve invent realise realize remember predict | shimmer@.1
volcano erupt earthquake quake rumble | rumble_low@0,1.8
thunder lightning tornado | thunder@.05,2
explode explosion boom blast | fireworks@.05,1.6 slam_heavy@.05,.7
sneeze sniffle | sneeze@.3
cough | cough@.3
flamethrower inferno | fire_roar@0,1.8
puff fizz smoke steam smoulder extinguish vent | steam_hiss@.3
candle match campfire bonfire ignite | fire_ignite@.3
fire flame flare burn dragon fireball | fire_burst@.15
flip scoreboard ranking leaderboard board departure | board_flip@.2
kick penalty | kick_ball@.4
bounce trampoline basketball dribble | ball_bounce@.3
whistle referee coach | referee_whistle@.2
inflate pump unfold | air_pump@.05,1.6
punch boxing uppercut | punch@.4
alarm schoolbell school+bell | school_bell@.1
bell boxbell gong | bell_ring@.2
giant robot stomp stamp monster | step_giant@.35
climb ladder locker crane hinge wheel pedal lift seesaw swingset windmill | metal_creak@.3
phone call ringtone vibrate scan scanner needle meter | phone_buzz@.3
gate fence | gate_wood@.3
knock | door_knock@.2
door shut slam | door_close_wood@.4
selfie photo photograph camera paparazzi | camera_shutter@.45
message text chat notification | phone_message@.3
tv television radio static archive broadcast channel | tv_static@.05
paper page book note letter map calendar newspaper diary manual poster write draw list homework crease | paper_page@.3
rip torn | paper_rip@.3
fold unwrap wrap | paper_rustle@.3
coin money pay | coin_drop@.4
vending machine arcade claw | coin_machine@.4
key keys | keys_jingle@.3
switch button lever press click unplug plug | click_metal@.4
wrong denied fail reject error banned hazard | buzzer_soft@.3
snap | finger_snap@.4
invisible teleport vanish appear transform poof | power_down@.2
die fade weak powerless drain dead | power_down@.3
power glow charge activate superpower | power_up@.15
magic sparkle star shine wish kiss | shimmer@.3
dive swim splash flood overboard | splash_big@.4
fish drip | splash_small@.4
pebble skip stone | water_plop@.5
wave dolphin | splash_big@.3
storm hurricane | thunder@.05,2
egg+crack egg+drop egg+break egg+burst yolk | egg_crack@.4
ice freeze icicle crack | ice_crack@.2
fly soar jump leap loop glide zip zipline fast speed superspeed dodge dash launch rocket kmh | whoosh_air@.15
wind windy ledge roof cliff height | wind_gust@.1,1.6
fall trip tumble collapse faint slip | body_fall@.5
drop | hit_soft@.45
land crash impact smash | slam_heavy@.4
throw toss hurl swing spin fling | whoosh_low@.35
catch grab snatch wrist highfive slap handshake | hand_catch@.4
hit bump thud | hit_soft@.4
piano | piano_crash@.4
roll marble | ball_roll@.2
sword blade | sword_shing@.3
eat bite crisp snack chew cookie | crunch_eat@.4
lunch dinner breakfast plate tray meal | plate_set@.3
cook fry pan waffle pancake lava | sizzle_pan@.1,1.5
toast toaster | toaster_pop@.4
slime squish squelch mud tomato | squelch@.4
soup pot bowl ladle | plate_set@.3
cake food pie | splat@.4
bubble balloon | bubble_pop@.4
confetti birthday popper | party_popper@.3
firework | fireworks@.1,1.6
broom sweep chalk scratch scrape clean wash rub scrub | broom_sweep@.2
build hammer bamboo carpenter | bamboo_knock@.3
brake skid bike | car_skid@.3
bus car truck drive engine taxi motorbike | engine_run@.05,2
ferry ship | truck_horn@.2
boat | boat_motor@.05,2
helicopter | helicopter@.05,2
drone | drone_hover@.05,2
police ambulance siren firefighter | siren_far@.05,2
enter arrive leave exit | STEP@.05
bird pigeon parrot seagull wing | wings_flap@.2
chicken hen goose | chicken_scared@.2
whale | whale_song@.1,2
panic scream stampede | crowd_scream@.05
gasp shock surprise | GASP@.3
laugh joke giggle mock | crowd_laugh@.1
applause clap ovation | APPLAUSE@.1,1.6
cheer roar win winner hero fans victory celebrate champion trophy crown | crowd_cheer@.1
hug cuddle carry | cloth_move@.2 heartbeat@.35,1.3
heartbeat heart afraid scared hurt guilt sorry truth breath forgive nervous | heartbeat@.1,1.6
cape jacket coat hoodie blanket scarf shirt pillow tape dress undress bag backpack kit | cloth_move@.3
push wheelchair trolley cart stroller | STEP@.05,1.6
film record livestream | camera_shutter@.3
sit seat chair bench sofa couch bed | sit_down@.35
run chase race sprint gallop escape hurry late | RUN@.05,1.6
walk step follow come go approach pace march feet wander cross past return away | STEP@.05,1.6
float hover | shimmer@.2
memory flashback rewind dream | wind_chime@.1
morning dawn sunrise | wind_chime@.2
bark dog puppy | dog_bark@.3
meow cat kitten | cat_meow@.3
pop bulb count dot tally pick | pop_soft@.3
"""
SURFACE_SOFT = set("park forest beach island snow mountain garden yard camp jungle field meadow hill path farm desert river lake valley "
                   "shore stadium pitch".split())

# stage words → beds by day | beds at night / dusk. "+empty" removes crowd beds.
BED_TABLE = """
behind | bed_birds | bed_crickets
space moon orbit | room_hall |
underwater reef seabed aquarium | room_night |
storm tornado | bed_storm |
rain | bed_rain |
burning inferno blaze | bed_fire |
waterfall | bed_waterfall |
river stream dam valley | bed_stream bed_birds | bed_stream
harbour harbor pier | bed_waves bed_seagulls | bed_waves
beach sea ocean ferry ship boat raft lake | bed_waves | bed_waves
airport station terminal | bed_airport | bed_airport
cafeteria cafe restaurant canteen diner | bed_cafeteria | room_hall
playground courtyard schoolyard | bed_playground bed_birds | bed_wind_soft
stadium arena festival market fair carnival | bed_crowd_out | bed_wind_soft
party assembly auditorium theatre theater | bed_crowd_room | room_hall
school+front street city town square downtown road shelter bus+stop driveway | bed_city | bed_wind_soft
yard garden oak backyard front | bed_birds | bed_crickets
hallway main lobby corridor | room_hall bed_crowd_room | room_hall
gym club studio lab hospital castle museum supermarket shop | room_hall | room_night
bus car train cockpit | bed_engine |
roof rooftop cliff mountain hill high bridge volcano windmill radio zipline red sky | bed_wind_soft | bed_wind_soft
park forest jungle camp farm meadow treehouse path field academy | bed_birds | bed_crickets
night | room_night | room_night
home house room kitchen living bedroom bathroom class classroom office library door hall dinner | room_day | room_night
"""


@lru_cache(maxsize=None)
def _table(text):
    return [(["+".join(map(stem, w.split("+"))) for w in row.split("|")[0].split()], [c.strip().split() for c in row.split("|")[1:]])
            for row in text.strip().splitlines()]


def _hit(keys, have):
    """One key is enough; "a+b" needs both words."""
    return any(all(w in have for w in k.split("+")) for k in keys)


def _surface(kind, stage):
    soft = SURFACE_SOFT & set(re.findall(r"[a-z]+", stage.lower()))
    indoor = {"room", "hall", "shop"} & set(re.findall(r"[a-z]+", stage.lower()))
    return "step_snow_walk" if soft and not indoor else "step_floor_walk" if kind == "STEP" else "step_floor_run"


def cue(action, stage="", duration=3.0):
    """[(sound, fraction, seconds)] for an action name. At most two sounds; [] when nothing fits."""
    named = [w for w in words(re.sub(r"^c\d+[a-z]?_", "", action))]
    for keys, (sounds,) in _table(CUE_TABLE):
        if not _hit(keys, named):
            continue
        out = []
        for item in sounds:
            if item == "-":
                return []
            name, _, place = item.partition("@")
            place, _, seconds = place.partition(",")
            crowd = bool({stem(x) for x in "stadium arena assembly crowd all stand fans".split()} & set(named + words(stage)))
            name = {"STEP": lambda: _surface("STEP", stage), "RUN": lambda: _surface("RUN", stage),
                    "GASP": lambda: "crowd_gasp" if crowd else "gasp_one",
                    "APPLAUSE": lambda: "applause_big" if crowd else "applause_small"}.get(name, lambda: name)()
            at = float(place[:-1]) / duration if place.endswith("s") else float(place)
            length = float(seconds) if seconds else _seconds().get(name, .85)
            out.append((name, round(min(at, .9), 3), round(min(length, max(.25, duration * (1 - min(at, .9)))), 2)))
        return out
    return []


@lru_cache(maxsize=1)
def _seconds():
    return {n: r["sec"] for n, r in recipe().items()}


def bed(stage):
    return _bed(stage) or (("room_night",) if {"night", "dusk"} & set(re.findall(r"[a-z]+", stage or "")) else ("room_day",))


def _bed(stage):
    base, _, flags = (stage or "").partition("+")
    name, _, tod = base.partition(":")
    look = set(words(f"{name} {tod}"))
    dark = bool(look & {stem(w) for w in ("night", "dusk", "evening", "midnight")})
    for keys, cols in _table(BED_TABLE):
        if _hit(keys, look):
            beds = (cols[1] if dark and "crowd" not in flags and len(cols) > 1 and cols[1] else cols[0])
            if "empty" in flags:
                beds = [b for b in beds if recipe()[b]["cls"] != "crowdbed"] or ["room_hall" if "room_hall" in cols[0] else "bed_wind_soft"]
            return tuple(beds)
    return ()


class AutoCues(dict):
    """filmkit asks CUES.get(action). Hand-made entries win; the rest comes from CUE_TABLE with the shot's stage and length."""
    _shots = None

    def _shot(self, action):
        if self._shots is None:
            try:
                from filmkit import core
                self._shots = {}
                for s in core.registry().shots:
                    self._shots.setdefault(s.action, s)
            except Exception as err:                        # used outside filmkit: neutral stage, 3 s
                print(f"sound_index: no shot data ({type(err).__name__}: {err}); using 3 s and floor steps", file=sys.stderr)
                self._shots = {}
        return self._shots.get(action)

    def get(self, action, default=None):
        if action in self:
            return dict.__getitem__(self, action)
        shot = self._shot(action)
        return cue(action or "", shot.stage if shot else "", shot.duration if shot else 3.0)


class AutoBeds(dict):
    def get(self, stage, default=()):
        base = (stage or "").split("+")[0]
        for key in (stage, base, base.split(":")[0]):
            if key in self:
                return dict.__getitem__(self, key)
        return bed(stage)


def film_audio():
    """CUES, BED, BED_FILE, GAINS, BED_LEVEL for a film's audio_cfg.py."""
    sounds = index()["sounds"]
    return (AutoCues(), AutoBeds(), {}, {e["name"]: e["gain"] for e in sounds if "gain" in e},
            {e["name"]: e["bed_level"] for e in sounds if "bed_level" in e})


def draft(folder):
    """Every shot with its automatic sounds; the shots to look at by hand are listed at the end."""
    from filmkit import core, film
    film.load(folder)
    cues, bare, rows = AutoCues(), [], []
    for s in core.registry().shots:
        got = cues.get(s.action)
        rows.append(f"{s.id:14} {s.duration:4.1f}s {s.stage[:26]:26} {s.action[:28]:28} "
                    + " ".join(f"{n}@{a},{d}" for n, a, d in got) + "  | " + " ".join(bed(s.stage)))
        bare += [] if got else [s.action]
    print("\n".join(rows))
    unknown = sorted({s.stage.split("+")[0].split(":")[0] for s in core.registry().shots if not _bed(s.stage)})
    print("\nstages without a rule (get room tone; add BED[...] if outdoors): " + (" ".join(unknown) or "none"))
    print(f"\n{len(rows)} shots, {len(rows) - len(bare)} with a sound. WITHOUT (fine for talk; else add CUES[...]):\n" + " ".join(bare))


# ── calm original music (same music-box voice as island: three soft partials, about one note a second, no drums) ─────
#    PHRASES go into film.toml [audio] score (MIDI, 0 = rest, 1.12 s per note, played by filmkit under the speech).
PHRASES = {
    "warm": [62, 66, 69, 0, 73, 71, 69, 0, 64, 67, 71, 0, 69, 66, 64, 0, 59, 62, 66, 0, 71, 69, 66, 0, 67, 64, 62, 0, 62, 0, 0, 0],
    "funny": [67, 0, 71, 74, 0, 72, 69, 0, 66, 0, 69, 72, 0, 71, 67, 0, 64, 0, 67, 71, 0, 69, 66, 0, 62, 66, 0, 69, 67, 0, 0, 0],
    "tense": [57, 0, 0, 58, 57, 0, 64, 0, 57, 0, 0, 60, 58, 0, 53, 0, 55, 0, 0, 57, 55, 0, 62, 0, 53, 0, 56, 0, 57, 0, 0, 0],
    "sad": [64, 0, 67, 66, 64, 0, 59, 0, 60, 0, 64, 62, 59, 0, 0, 0, 57, 0, 60, 64, 62, 0, 59, 0, 55, 0, 59, 0, 64, 0, 0, 0],
    "triumph": [60, 64, 67, 0, 72, 0, 71, 67, 69, 0, 72, 76, 0, 74, 0, 0, 65, 69, 72, 0, 74, 0, 72, 69, 67, 0, 71, 74, 72, 0, 0, 0],
    "night": [65, 0, 72, 0, 76, 0, 72, 0, 67, 0, 74, 0, 69, 0, 0, 0, 62, 0, 69, 0, 72, 0, 71, 0, 65, 0, 69, 0, 67, 0, 0, 0]}
ROOTS = {"warm": (50, 52, 47, 50), "funny": (43, 50, 48, 43), "tense": (45, 45, 43, 45), "sad": (40, 48, 45, 40),
         "triumph": (48, 53, 53, 48), "night": (41, 48, 50, 41)}


def bell(note, seconds=2.4, soft=1.0):
    t = np.arange(int(seconds * SR)) / SR
    f = 440 * 2 ** ((note - 69) / 12)
    a = sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) * g for r, d, g in ((1, .55, 1), (2, .28, .38 * soft), (3.01, .16, .17 * soft)))
    return a * np.minimum(1, t / .015) * np.minimum(1, (seconds - t) / .3)


def music_loop(mood, notes, seconds):
    """Circular rendering: tails of the last notes ring into the start, so the loop has no seam."""
    n = int(round(seconds * SR))
    out, step = np.zeros((n, 2)), seconds / len(notes)

    def ring(at, a, pan):
        i = (int((at + .12) * SR) + np.arange(len(a))) % n
        np.add.at(out[:, 0], i, a * (1 - pan))
        np.add.at(out[:, 1], i, a * (1 + pan))
    for k, note in enumerate(notes):
        if note:
            ring(k * step, bell(note), .08 if k % 2 else -.08)
    for k in range(4):
        ring(k * seconds / 4, bell(ROOTS[mood][k], 3.2, .3) * .45, 0)
    return out


def build_music():
    entries = []
    for mood, notes in PHRASES.items():
        for name, a, path in ((f"music_{mood}", music_loop(mood, notes[:12], 14.0), LIB / f"music_{mood}" / f"music_{mood}_01.wav"),
                              (None, music_loop(mood, notes, 32 * 1.12), MUSIC / f"{mood}_long.wav")):
            a = level(a, "music")
            write(path, a)
            if name:
                files = [measure(path, a, "music", "synth")]
                entries.append(dict(name=name, cls="music", tags=["music", "calm", "loop", mood], use=f"{mood} scene, very quiet loop",
                                    sec=14, files=files, sources=[dict(id="synth", licence="own melody, made in sound_index.py")],
                                    long=f"music/{mood}_long.wav", **mix_gain(name, dict(cls="music", sec=14))))
    save([e for e in index()["sounds"] if not e["name"].startswith("music_")] + entries)
    print("music:", " ".join(PHRASES))


def score(mood, first, last):
    print(f'  {{ first="{first}", last="{last}", notes={json.dumps(PHRASES[mood], separators=(",", ":"))} }},')


# ── small copies for git, tests, table ───────────────────────────────────────────────────────────────────────────────
def pack():
    PACK.mkdir(exist_ok=True)
    paths = sorted(LIB.rglob("*.wav")) + sorted(MUSIC.glob("*.wav"))
    for p in paths:
        ff(["-y", "-i", str(p), "-map_metadata", "-1", "-c:a", "libvorbis", "-q:a", "3", str(PACK / (p.stem + ".ogg"))])
    size = sum((PACK / (p.stem + ".ogg")).stat().st_size for p in paths)
    print(f"{len(paths)} files, {size / 1e6:.1f} MB in {PACK}")


def unpack(lib=LIB, music=MUSIC):
    files = sorted(PACK.glob("*.ogg"))
    length = {Path(f["file"]).stem: round(f["seconds"] * SR) for e in index()["sounds"] for f in e["files"]}
    for p in files:
        ch = 2 if p.stem.startswith(("bed_", "room_", "music_")) or p.stem.endswith("_long") else 1
        a = read(p, ch)[:length.get(p.stem)]               # vorbis pads the end by a few ms
        write(music / f"{p.stem}.wav" if p.stem.endswith("_long") else lib / p.stem.rsplit("_", 1)[0] / f"{p.stem}.wav", a)
    print(f"{len(files)} files restored")


def test():
    """Files (level, peak, start, loop seam), references of the tables, and the level of every sound in a real filmkit mix."""
    from filmkit import audio as A
    sounds, bad, rows = index()["sounds"], [], []
    names = {e["name"] for e in sounds}
    used = {w.split("@")[0] for _, cols in _table(CUE_TABLE) + _table(BED_TABLE) for c in cols for w in c} - {"STEP", "RUN", "GASP", "APPLAUSE", "-"}
    bad += [f"table names a missing sound: {n}" for n in sorted(used - names)]
    banned = {i for k in OUT_OF_LIBRARY for i in k.split()} - {"701100"}
    _, _, _, gains, beds = film_audio()
    A.lib, A.data = (lambda: LIB), (lambda: dict(GAINS=gains, BED_LEVEL=beds, BED_FILE={}))
    for e in sounds:
        want, mixwant = CLASSES[e["cls"]]
        isbed, inmix = e["cls"] in BEDS, []
        if {str(s["id"]) for s in e["sources"]} & banned:
            bad.append(f"{e['name']}: banned source")
        for k, f in enumerate(e["files"]):
            a = read(SHARED / f["file"], 2 if isbed else 1)
            lu, pk = loud(a, isbed), db(abs(a).max())
            if pk > -2.8 or (lu < want - 1 and pk < -3.6) or lu > want + 1:
                bad.append(f"{f['file']}: {lu:.1f} LUFS (want {want}), peak {pk:.1f}")
            if isbed:
                jump = np.abs(a[0] - a[-1]).max() / np.percentile(np.abs(np.diff(a, axis=0)), 99.9)
                if jump > 2.5 or abs(len(a) / SR - 14) > .01:
                    bad.append(f"{f['file']}: loop seam {jump:.1f}")
            else:
                h = SR // 200
                env_ = np.sqrt((a[:len(a) // h * h].reshape(-1, h) ** 2).mean(1))
                if np.flatnonzero(env_ > env_.max() * .025)[0] * h / SR > .05:
                    bad.append(f"{f['file']}: starts late")
            mix = A.Mix.__new__(A.Mix)                      # only the two buffers effect()/ambience() need
            mix.beds, mix.foley = np.zeros((int(15 * SR), 2), np.float32), np.zeros((int(6 * SR), 2), np.float32)
            mix.variants, mix.cues = {e["name"]: k}, []
            if isbed:
                mix.ambience((e["name"],), 0, 14)
                inmix.append(loud(mix.beds[:14 * SR].astype(float), True))
            else:
                mix.effect(e["name"], .1, e["sec"], gains[e["name"]])
                inmix.append(loud(mix.foley[:int((e["sec"] + .6) * SR)].astype(float)))
        off = float(np.mean(inmix)) - mixwant
        note = "" if abs(off) <= 1.5 else f"  ({off:+.1f}, peak-limited by filmkit)" if off < 0 else "  LOUD"
        if off > 1.5 or off < -8:
            bad.append(f"{e['name']}: {np.mean(inmix):.1f} LUFS in the mix, want {mixwant}")
        rows.append((e, want, inmix, mixwant, note))
    lines = ["# Shared sounds: test table", "", "`lib` = LUFS in the library (beds: whole file, others: loudest 400 ms). `mix` = LUFS measured after filmkit's own",
             "effect()/ambience() with the gains from index.json; speech is near -17 there.", "",
             "| sound | class | files | length s | lib LUFS | peak dBFS | mix LUFS (want) | use |", "|---|---|---|---|---|---|---|---|"]
    for e, want, inmix, mixwant, note in rows:
        fs = e["files"]
        lines.append(f"| {e['name']} | {e['cls']} | {len(fs)} | {min(f['seconds'] for f in fs)}–{max(f['seconds'] for f in fs)} | "
                     f"{min(f['lufs'] for f in fs)}…{max(f['lufs'] for f in fs)} ({want}) | {max(f['peak_db'] for f in fs)} | "
                     f"{np.mean(inmix):.1f} ({mixwant}){note} | {e['use']} |")
    lines += ["", f"{len(rows)} sounds, {sum(len(r[0]['files']) for r in rows)} files, {len(bad)} problems."] + [f"- {b}" for b in bad]
    (SHARED / "TABLE.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[-(len(bad) + 1):]))
    return not bad


def main(cmd="help", *args):
    if cmd == "build":
        build(args)
        if not args:
            build_music()
    elif cmd == "music":
        build_music()
    elif cmd == "search":
        for e in search(" ".join(args)):
            lens = "/".join(f"{f['seconds']}" for f in e["files"])
            print(f"{e['name']:18} {e['cls']:8} {lens:24} s  {e['use']}  [{', '.join(str(s['id']) for s in e['sources'])}]")
    elif cmd == "cue":
        for a in args:
            print(a, cue(a))
    elif cmd == "bed":
        for a in args:
            print(a, bed(a))
    elif cmd == "ids":
        print(*sorted({i for r in recipe().values() for i in r["src"] if i != "synth"}))
    elif cmd in ("draft", "score", "pack", "unpack", "test"):
        return globals()[cmd](*args)
    else:
        print(__doc__)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    sys.exit(main(*sys.argv[1:]) is False)

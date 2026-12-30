"""Bodyguard's sound. One heavy warm boot, a lake that sings, and a tune that stops after three notes until she speaks.
Everything hangs on a line id and a spoken word (out/words.json), never on a shot. Manual: SOUND.md.
Check without a render: python3 audio_cfg.py [first_second last_second]"""
import json
import re
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.signal import butter, resample_poly, sosfilt

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / 'pipeline'))
from filmkit import audio, film      # noqa: E402

try:
    F = film.current()
except RuntimeError:
    film.load(HERE)
    F = film.current()
SR = audio.SR
BED, CUES = {}, {}
VOICE, ROOM, TUNE, FOLEY = .965, .88, .88, .90      # one knob for each bus
QUIET = {'c06_t2': 1.6}      # this voice file is 6 dB under all the others


@lru_cache(None)
def lines():
    timeline = json.loads((F.out / 'global.json').read_text())
    words = json.loads((F.out / 'words.json').read_text())
    result, i = {}, 0
    for row in timeline['lines']:
        j = i + len(row['words'])
        if words[i:j] != row['words'] or timeline['mode'] != 'real':
            raise ValueError('Need matching real VO alignment')
        result[row['id']] = words[i:j]
        i = j
    return result


def at(key, word='', index=0):
    """second of a word; '' = line start, '$' = line end"""
    seq = lines()[key]
    if word == '$':
        return seq[-1][1]
    if not word:
        return seq[0][0]
    hits = [a for a, b, w in seq if re.sub('[^a-z0-9]', '', w.lower()) == word]
    if len(hits) <= index:
        raise ValueError((key, word, index, [w for _, _, w in seq]))
    return hits[index]


# word:sound, a digit after the word = which time it is said, @.4 = seconds after the word (minus allowed)
CONTACTS = """
01_n1 scariest:BOOT scariest:BOOT@.55 scariest:BOOT@1.1 down:bench brought:cuff sandwich:plate
01_g1 half:bread
01_n2 sorry:rub hiding:leaf salad:leaf@.35
01_n3 hundred:spoon stopped:spoonfar alarm:bell coming:BOOT stopped2:latch
01_n4 doesnt:creak looks:cuff everybody:rub looking:spoon
01_g2 bodyguard:creak
01_b1 what:fork@.25
01_g3 eat:drag
01_n5 two:page dollars:coin
01_n6 four:lanterns standing:snow thin:crackfar run:snowrun away:crowdfar
02_n1 smallest:chalk brock:tray lunch:plate
02_n2 hide:sole room:latch under:sole2 warm:boiler nobody:drip wrote:chalk
02_n3 wrote:chalk yes:chalk
02_n4 lunch:bell greta:BOOT greta:BOOT@.55 greta:BOOT@1.1 finger:bag corridor:feet zip:zip
02_n5 stories:page notebook:book
02_z1 door:metal locker:slam@.1
02_n6 twelve:page twenty:page melted:drip@.1 april:drip
02_z2 walks:BOOTsnow frozen:SINGfar alone:wind axe:tap
02_n7 look:rub ducks:duck@.35
03_n1 throws:ball hands:ball
03_n2 teacher:page b:paper
03_n3 brings:sole sandwich:plate crusts:bread
03_n4 one:chalk two:chalk three:chalk ask:cuff lives:wind
03_g1 fine:rub there:cuff
03_n5 walks:BOOTsnow home:BOOTsnow towns:snow across:SING
03_n6 flag:flag find:snow take:flagpull@.22
03_n7 flag:wind
03_n8 opens:door up3:rub
03_g2 stranger:creak
03_t2 lantern:paper
03_n9 winks:cuff hand:cuff pulls:socks inside:BOOTin scared:heart
03_n10 night:lanterns walks:snowmany toby:socks
03_t3 promised:rub
04_n1 ten:clapone
04_n2 table:chair
04_n3 tray:tray shoe:zip laugh:laugh
04_n4 gives:cuff hat2:wool
04_z1 eleven:wool hats:wool
04_b1 presents:wool
04_n5 two:wool hands:tremble shaking:tremble
04_n6 stops:sole year:rub puts:lunchbox front:drag
04_n7 runs:run hundred:spoonfar
04_n8 chair:creak sandwich:plate hungry:rub eat:bread
04_n9 tray:tray funny:breath goes:sole goes:sole@.45
05_n1 coat:wool paper:paper faster:grab climbs:chair chair:chairstep
05_k1 paid:page tooth:laughshort
05_n2 written:page
05_n3 bought:coin laughing:laughshort spoons:spoon
05_n4 burning:heart laugh:laughfar
05_b1 need:chair somebody:rub
05_n5 quiet:spoonfar
05_n6 breaks:CUP@.05 cup:cupsoft
05_n7 shake:tremble angry:rub
05_n8 takes:wool pocket:coinsoft counts:coin table:coin tooth:tooth spent:BOOT spent:BOOTfar@.8
06_n1 two:cup big:cuplow
06_t1 wheres:socks
06_b1 why:sit
06_t2 tummy:tummy
06_n2 bus:snow walked:snow giant:BOOTsnow nobody:rub ran:snowrun
06_n3 sits:chair back:sole boiler:latch wall:boiler line:chalkghost
06_n5 receipt:page ate:spoon hour:clock
06_n6 thirty:page toby:door leaves:latch walk:snowrun shore:snow
06_n7 door:knock opens:door smallest:slippers
06_p1 must:creak
06_n8 tea:cup locker:metal locked:latch cried:sniff dog:dog
06_b2 axe:tapsoft
06_p2 knocks:KNOCKICE listens:SING walk:snowmany
06_n9 ice:KNOCKICE brick:SING warm:stream toast:crackfar flag:flagpush
06_n10 map:paper mill:creak lantern:lanterns checks:KNOCKICE told:heart
06_n11 where:flag window:wind lanterns:snowmany tobys:heart
07_n1 run:snowrun there:snow watches:lanterns
07_b1 flag:breath
07_n2 like:axe
07_g1 ice:BOOTsnow toby:BOOTsnow
07_n3 whip:WHIP@.05 floor:low crack:crackrun runs:crackrun between:crackfar boots:creakice
07_n4 band:tuba stops:clink dark:BOOTsnow coat:BOOTsnow axe:axe run:scream run:snowrun@.1
07_n5 hundred:snowrun slowly:groan down:groan bed:water
07_g2 still:crowdfar
07_n6 hears:crowdfar drops:axedrop@1.03 hundred:heart hands:tremble shaking:tremble
07_n7 know:creakice go:snow elbow:cuff
07_b2 bodyguard:crowdfar
07_n8 breathes:breath
07_g3 scared:heart walked:BOOTsnow ice:SING lie:rub bellies:snowlie lanterns:paper slide:slide way:slide
07_n9 lie:snowlie bellies:snowlie headmaster:snowlie tuba:tubabump brock:snowlie slide:slide seals:slide
07_n10 points:cuff crack:creakice table:groan floating:water
07_n11 gretas:creakice brocks:creakice smallest:rub
07_n12 go:snow belly:snowlie foot:grab gretas:grab brocks:grab half:snowmany
07_t1 came:paper
07_b3 promised:slide jump:groan@.3
07_n13 jumps:jump pull:PULL turns:water
07_n14 pull:slide shore:slide picks:BOOTsnow arm:wool long:heart midnight:clockfar
07_g4 done:rub
08_n1 morning:birds five:clockfar people:snowmany knocks:KNOCKICE listens:SING flags:flag
08_n2 hats:wool put:flagpush ice:KNOCKICE
08_n3 crossed:chalk kept:page
08_z1 lake:SINGfar
08_n4 longest:chair cafeteria:spoon soup:spoon 40:clock
08_n5 tobys:socks new:paper
08_t1 friend:page tooth:tooth
08_n6 down:sole boiler:latch chair:chair small:chalkghost
08_n7 otis:cloth lunch:lunchbox hiding:rub sit:sit
08_b1 bodyguard:creak
08_n8 give:cuff sandwich:plate whole:bread
08_n9 scariest:BOOT school:BOOT sat:benchsoft share:spoon
"""


def spots():
    for row in CONTACTS.strip().splitlines():
        key, *events = row.split()
        for token in events:
            token, _, late = token.partition('@')
            word, name = token.split(':')
            word, index = re.match(r'(\d+|.*?)(\d?)$', word).groups()      # '40' is a word, 'two2' the second two
            yield at('c'+key, word, int(index or 1)-1)+float(late or 0), name, .07*(-1)**len(word)


# library file, playback percent, low-pass Hz, seconds, relative level
FX = {
    'bench': ('sit_down', 70, 1300, .55, 1.1), 'benchsoft': ('sit_down', 70, 1100, .55, .7), 'sit': ('sit_down', 92, 1700, .5, .8),
    'creak': ('door_creak', 62, 900, .7, .55), 'chair': ('wood_rattle', 82, 1500, .5, .7), 'chairstep': ('door_knock', 70, 1300, .35, .9),
    'cuff': ('cloth_move', 126, 3700, .33, .78), 'rub': ('cloth_move', 95, 1900, .42, .62), 'wool': ('cloth_move', 80, 2400, .55, .8),
    'cloth': ('cloth_move', 88, 2600, .5, .8), 'plate': ('plate_set', 90, 2900, .42, .8), 'tray': ('plate_set', 70, 2100, .5, .85),
    'bread': ('crunch_eat', 66, 1400, .4, .42), 'leaf': ('paper_rustle', 126, 3600, .4, .6), 'spoon': ('plate_set', 168, 4300, .25, .5),
    'spoonfar': ('plate_set', 150, 2100, .25, .34), 'fork': ('keys_jingle', 92, 4200, .3, .6), 'bell': ('school_bell', 88, 1700, .7, .38),
    'latch': ('click_metal', 84, 3300, .24, .8), 'clock': ('bell_ring', 56, 1500, 1.1, .4), 'clockfar': ('bell_ring', 46, 800, 1.6, .5),
    'breath': ('gasp_one', 92, 1500, .47, .40), 'sniff': ('gasp_one', 150, 3000, .3, .45), 'drag': ('broom_sweep', 74, 1500, .45, .65),
    'page': ('paper_page', 108, 3500, .5, .74), 'paper': ('paper_rustle', 90, 3000, .55, .7), 'book': ('hand_catch', 58, 1300, .4, .9),
    'coin': ('coin_drop', 92, 4200, .4, .5), 'coinsoft': ('coin_drop', 84, 2300, .35, .4), 'tooth': ('bamboo_knock', 170, 3600, .12, .5),
    'snow': ('step_snow_walk', 96, 2600, .55, .8), 'snowrun': ('step_snow_walk', 134, 2900, 1.2, .95), 'snowmany': ('step_snow_walk', 78, 1500, 1.4, .6),
    'snowlie': ('cloth_move', 62, 1500, .7, .95), 'snowliefar': ('cloth_move', 52, 900, .9, .7), 'slide': ('broom_sweep', 60, 1500, .9, .7),
    'crackfar': ('ice_crack', 72, 1100, .6, .6), 'creakice': ('door_creak', 44, 620, .9, .6), 'groan': ('door_creak', 36, 480, 1.7, 1.),
    'crowdfar': ('crowd_scream', 86, 850, 1.1, .22), 'scream': ('crowd_scream', 96, 1500, 1.4, .34), 'laugh': ('crowd_laugh', 98, 1900, 1., .30),
    'laughshort': ('crowd_laugh', 92, 1500, .85, .32), 'laughfar': ('crowd_laugh', 84, 800, .8, .24), 'chalk': ('broom_sweep', 190, 4200, .22, .6),
    'chalkghost': ('broom_sweep', 150, 1900, .3, .4), 'clapone': ('hand_catch', 96, 2100, .25, .6), 'sole': ('step_floor_one', 98, 2600, .3, 1.),
    'sole1': ('step_floor_one', 104, 2500, .3, .9), 'socks': ('step_floor_one', 122, 1300, .25, .8), 'slippers': ('broom_sweep', 104, 1200, .35, .6),
    'feet': ('step_floor_run', 92, 1500, 1.1, .6), 'run': ('step_floor_run', 126, 2200, 1.1, .85), 'solesqueak': ('step_floor_run', 118, 2400, .6, .7),
    'boiler': ('steam_hiss', 58, 700, 1.2, .4), 'drip': ('water_plop', 118, 2200, .25, .35), 'bag': ('wood_rattle', 118, 1700, .4, .5),
    'zip': ('paper_rip', 190, 3600, .4, .5), 'metal': ('metal_creak', 88, 1700, .55, .65), 'slam': ('slam_heavy', 78, 900, .7, 1.),
    'tap': ('bamboo_knock', 100, 2300, .22, .66), 'tapsoft': ('bamboo_knock', 86, 1500, .2, .45), 'ball': ('ball_bounce', 90, 1700, .4, .8),
    'wind': ('wind_gust', 78, 1000, 1.5, .5), 'flag': ('cloth_move', 112, 3300, .45, .7), 'door': ('door_creak', 92, 1500, .7, .6),
    'lanterns': ('wind_chime', 74, 2300, 1.3, .3), 'grab': ('hand_catch', 80, 1900, .35, .95), 'lunchbox': ('click_metal', 66, 2500, .3, .7),
    'cup': ('plate_set', 112, 2600, .35, .6), 'cuplow': ('plate_set', 62, 1500, .5, .75), 'cupsoft': ('plate_set', 118, 2000, .3, .4),
    'cupcrack': ('ice_crack', 150, 3800, .3, .8), 'tummy': ('door_creak', 34, 330, .7, .5), 'knock': ('door_knock', 92, 1700, .5, .8),
    'stream': ('water_plop', 66, 900, .5, .4), 'axe': ('metal_creak', 150, 1600, .3, .4), 'axedrop': ('body_fall', 82, 1200, .5, 1.),
    'clink': ('keys_jingle', 104, 2300, .3, .3), 'heart': ('heartbeat', 104, 900, 1., .7), 'low': ('rumble_low', 80, 300, 1.6, .8),
    'water': ('water_plop', 48, 800, .7, .7), 'jump': ('whoosh_air', 90, 1900, .5, .7), 'birds': ('bed_birds', 100, 4000, 1.8, .32),
    'crackdry': ('ice_crack', 124, 5200, .5, 1.2), 'cracktail': ('ice_crack', 62, 1500, 1.1, .8), 'icetap': ('bamboo_knock', 72, 1500, .3, 1.),
    'dog': ('dog_bark', 112, 2300, .4, .38), 'crunch': ('step_snow_walk', 82, 1500, .4, .55),
}


def stack(*parts):
    parts = [(round(t*SR), x*g) for t, x, g in parts]
    out = np.zeros((max(i+len(x) for i, x in parts), 2), 'f')
    for i, x in parts:
        out[i:i+len(x)] += x
    return out


def wide(x):
    return np.column_stack((x, x)).astype('f')


def low(x, cut):
    return sosfilt(butter(2, cut, fs=SR, output='sos'), x, axis=0).astype('f')


def pitch_hz(p):
    return 440*2**((p-69)/12)


@lru_cache(None)
def boot():
    """Greta's step: a heavy sole and a warm wooden floor under it. One recording for the whole film."""
    t = np.arange(round(SR*.42))/SR
    f = 82+46*np.exp(-t/.030)
    body = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.085)
    body += .42*np.sin(2*np.pi*164*t)*np.exp(-t/.050)          # is heard on a phone, too
    body *= np.minimum(1, t/.004)
    sole = low(source('sole'), 1500)
    x = stack((0, wide(body)*.055, 1), (.004, sole, .8), (.075, sole, .32))
    return audio.fade(x, .004)


@lru_cache(None)
def singing(far=False):
    """good, thick ice: one deep tone on G and D that glides a little down and rings"""
    n = 3.4 if far else 4.6
    t = np.arange(round(SR*n))/SR
    glide = 1+.035*np.exp(-t/.55)
    x = 0
    for i, (p, a, d) in enumerate(((43, 1., 2.0), (50, .85, 1.8), (55, .80, 1.6), (62, .50, 1.3), (67, .26, 1.0), (74, .10, .7))):
        f = pitch_hz(p)*glide*(1+.0022*np.sin(2*np.pi*(.6+.17*i)*t+i))
        x = x+a*np.sin(2*np.pi*np.cumsum(f)/SR+i)*np.exp(-t/d)
    x *= np.minimum(1, t/.22)**1.5*np.minimum(1, (n-t)/.8)
    x = low(x, 420 if far else 900)
    return wide(x)*(.020 if far else .042)/abs(x).max()


@lru_cache(None)
def whip():
    """the bad ice: a dry whip, high notes first (this is how a real lake cracks), then the tail under the floor"""
    t = np.arange(round(SR*.16))/SR
    f = 260+3600*np.exp(-t/.016)
    snap = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.030)
    snap += .8*np.random.default_rng(5).standard_normal(len(t))*np.exp(-t/.0045)
    snap *= np.minimum(1, t/.0004)*np.minimum(1, (t[-1]-t)/.02)
    snap = wide(snap/abs(snap).max())
    return stack((0, snap, .16), (.012, source('crackdry'), 1.2), (.24, low(snap, 1300), .05),
                 (.10, source('cracktail'), .9), (.12, source('low'), .7))


@lru_cache(None)
def horn():
    """the tuba stops on a wrong note"""
    t = np.arange(round(SR*.75))/SR
    ph = 2*np.pi*np.cumsum(92-20*np.maximum(0, t-.32))/SR
    x = sum(np.sin(k*ph)/k**1.5 for k in range(1, 7))*np.minimum(1, t/.05)*np.minimum(1, (.75-t)/.22)
    x = low(x, 650)
    return wide(x)*.012/audio.rms(x)


@lru_cache(None)
def quack():
    """the pencil case has something to say"""
    t = np.arange(round(SR*.17))/SR
    ph = np.cumsum(620+240*np.sin(np.pi*t/.17))/SR
    x = sum(np.sin(2*np.pi*k*ph)/k for k in range(1, 6))*np.sin(np.pi*t/.17)**.7
    x = low(x, 2300)
    return wide(x)*.013/audio.rms(x)


MADE = {
    'BOOT': lambda: boot(),
    'BOOTin': lambda: boot()*.8,
    'BOOTfar': lambda: low(boot(), 500)*.55,
    'BOOTsnow': lambda: stack((0, boot(), .9), (.01, source('crunch'), .8)),
    'SING': lambda: singing(), 'SINGfar': lambda: singing(True), 'WHIP': lambda: whip(), 'tuba': lambda: horn(), 'duck': lambda: quack(),
    'tubabump': lambda: stack((0, source('snowlie'), .8), (.3, horn()[:round(SR*.3)]*np.linspace(1, 0, round(SR*.3))[:, None], .6)),
    'KNOCKICE': lambda: stack((0, source('icetap'), 1), (.30, source('icetap'), .8)),
    'CUP': lambda: stack((0, source('cupcrack'), 1), (.02, source('cupsoft'), 1)),
    'PULL': lambda: stack((0, source('slide'), 1.3), (.05, source('creakice'), .8), (.55, source('slide'), 1.2)),
    'crackrun': lambda: stack(*[(t, source('crackfar'), g) for t, g in ((0, .9), (.13, .7), (.22, .8), (.38, .6))]),
    'flagpull': lambda: stack((0, source('crunch'), .9), (.10, source('creakice'), .75), (.2, source('flag'), .9)),
    'flagpush': lambda: stack((0, source('crunch'), 1.), (.16, source('flag'), .8)),
    'tremble': lambda: stack(*[(.085*i, source('cuff')[:3600]*np.linspace(1, 0, 3600)[:, None], 1.9+.4*(i % 2)) for i in range(6)]),
    'sole2': lambda: stack((0, source('sole'), 1), (.4, source('sole1'), .85)),
}


@lru_cache(None)
def source(name):
    if name in MADE:
        return MADE[name]()
    key, speed, cut, length, level = FX[name]
    raw = audio.recording(key)
    onset = np.flatnonzero(abs(raw).max(axis=1) >= abs(raw).max()*.045)[0]
    x = resample_poly(raw[onset:onset+round(SR*length*2.2)], 100, speed, axis=0)[:round(SR*length)]
    x = low(x, cut)
    audio.fade(x, .005)
    n = min(len(x), round(SR*.075))
    x[-n:] *= np.linspace(1, 0, n)[:, None]
    return x*min(.019*level/audio.rms(x), .135/abs(x).max())


# ---- the tune, G major. Three notes (E B A) hang in the air = "never more than three words".
# The fourth, G, is home. It is heard for the first time when she says her fourth word and does not stop.
THEME = (64, 71, 69, 67, 62, 71, 69, 66, 64, 72, 71, 69, 66, 69, 67, 67)
BASS = (52, 55, 50, 47, 48, 57, 50, 55)
MID = (59, 62, 57, 54, 55, 60, 60, 59)


@lru_cache(64)
def tone(pitch, box=False, length=2.6):
    t = np.arange(round(SR*min(length, 2.6)), dtype='f')/SR
    p = 2*np.pi*pitch_hz(pitch)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(wide(x), .025)


# line, word, how many notes, seconds a note, style. Three notes only, until c07_g3.
SCORE = """
c02_n1 smallest 3 .62 box
c02_n3 best 3 .74 warm
c02_n4 opens 3 .60 box
c02_n5 collects 3 .60 box
c03_n1 amazing 3 .56 box
c03_n1 other 3 .56 box
c03_n3 brock 3 .58 box
c03_n5 kettle 3 .84 warm
c03_n5 winter 3 .84 warm
c03_n8 tobys 3 .62 box
c03_n10 lantern 3 .80 box
c03_n10 day 3 .80 box
c04_n2 brocks 3 .58 march
c04_n3 people 3 .56 march
c04_n6 small 3 .95 low
c05_n2 bottom 3 1.0 low
c05_n8 carefully 3 1.1 low
c06_n1 cocoa 3 .84 warm
c06_n2 walked 3 .84 box
c06_n2 told 3 .90 warm
c06_n5 her 3 1.0 low
c06_n7 smallest 3 .66 box
c06_n8 boy 3 .84 warm
c06_n9 brick 3 .95 low
c06_n11 out 3 1.05 low
c07_n1 watches 3 .95 low
c07_n7 stand 3 .95 low
c07_g3 please 16 1.40 full
c07_n9 people 8 .80 warm
c07_n12 go 8 .56 low
c07_n14 shore 8 .92 warm
c08_n1 now 8 .66 box
c08_n2 gave 8 .64 box
c08_n4 table 16 .62 full
c08_n6 day 3 .95 low
c08_n8 and 16 .52 final
"""
GAIN = {'box': .8, 'full': .92, 'final': .92}


def melody():
    """(second, pitch, music box?, pan, seconds, level)"""
    # The numbers she counts are the notes themselves.
    for key, words in (('c05_g1', ('i', 'thought', 'we')), ('c07_n8', ('one', 'two', 'three'))):
        for word, p in zip(words, THEME):
            yield at(key, word), p, False, 0, 1.6, .9
        # in c05_g1 there is no fourth note: it is missing on purpose
    # The lantern sinks: one soft note at a time, each deeper than the last.
    a, z = at('c07_n13', 'goes'), at('c07_n14')
    for i, p in enumerate((76, 71, 69, 67, 64, 59, 57, 55)):
        t = a+.2+i*1.45
        if t < z-.7:
            yield t, p, False, 0, min(2.6, z-t), .85
    for row in SCORE.strip().splitlines():
        key, word, count, gap, style = row.split()
        start, gap = at(key, word), float(gap)
        end = finish() if style == 'final' else at(key, '$')+.45
        for i, p in enumerate(THEME[:int(count)]):
            t = start+i*gap
            length = min(2.4, end-t)
            if length < .3:
                break
            box = style in ('box', 'march')
            yield t, p-12*(style == 'low')+12*box, box, (-1)**i*.13, length, GAIN.get(style, 1.)
            if style in ('warm', 'full', 'final', 'march') and i % 2 == 0:
                yield t, BASS[i//2], False, 0, length, .5
            if style in ('full', 'final') and i % 2 == 0:
                yield t, MID[i//2], False, .08, length, .34


def finish():
    return json.loads((F.out / 'global.json').read_text())['total']-.1


def notes():
    """no note starts in a silence and none rings into one"""
    stops = [h for h in holds() if h != sinking()]
    for t, p, box, pan, length, level in melody():
        if any(a-.05 <= t < b for a, b in stops):
            continue
        length = min([length]+[a-t for a, b in stops if t < a])
        if length >= .2:
            yield t, p, box, pan, length, level


def sinking():
    """room and foley are gone, single piano notes stay"""
    return at('c07_n13', 'lantern')+.3, at('c07_n14')


def holds():
    """real silence: only the voice"""
    return [
        (at('c01_n1', '$')+.12, at('c01_g1')),
        (at('c03_n7', '$')+.12, at('c03_n8')),
        (at('c04_n8', '$')+.12, at('c04_n9')),
        (at('c05_n5', 'fourth'), at('c05_g1')),
        (at('c05_g1', '$')+.1, at('c05_n6', 'breaks')),
        (at('c06_n3', '$')+.1, at('c06_n5')),
        (at('c07_n3')-.12, at('c07_n3', 'whip')+.05),
        (at('c07_n8', 'stop')+.2, at('c07_g3')),
        sinking(),
        (at('c08_b1', '$')+.1, at('c08_n8')),
    ]


# soft room tone indoors, soft winter wind on the lake, people only as a breath
ROOMS = """
01_n1 room_day bed_crowd_room
01_n3 room_day
01_n6 bed_wind_soft
02_n1 room_day
02_n2 room_night
02_n4 room_hall
03_n1 room_hall
03_n2 room_day
03_n5 bed_wind_soft
03_n8 room_night
04_n1 room_day bed_crowd_room
04_n6 room_day
05_n1 room_day
06_n1 room_night
06_n6 bed_wind_soft
06_n8 room_night
06_n9 bed_wind_soft
06_n10 room_night
06_n11 bed_wind_soft
07_n1 bed_wind_soft
08_n1 bed_wind_soft
08_n3 room_day
08_n4 room_day bed_crowd_room
08_n6 room_night
"""


@lru_cache(None)
def room(key):
    x = audio.recording(key, ambient=True)
    gain = .0011 if 'crowd' in key else .0060
    return .042*np.tanh(x*(gain/.042/audio.rms(x)))


def design(m, offset=0.):
    m.voice *= VOICE
    stop = offset+len(m.voice)/SR
    for key, gain in QUIET.items():
        i, j = (max(0, round((t-offset)*SR)) for t in (at(key)-.1, at(key, '$')+.12))
        m.voice[i:j] *= gain

    def put(bus, t, x, label):
        m.add(bus, t-offset, x)
        if offset <= t < stop:
            m.cues.append((round(t, 4), label))

    places = [(at('c'+k), names) for k, *names in (r.split() for r in ROOMS.strip().splitlines())]
    places[0] = (0., places[0][1])
    places.append((finish(), []))
    for (start, names), (end, _) in zip(places, places[1:]):
        for key in names:
            for t in np.arange(start, end, 13.6):
                if t < stop and t+14 > offset:
                    x = audio.loop(room(key), round(min(end-t+.2, 14)*SR))
                    put(m.beds, t, ROOM*audio.fade(x, .4), 'bed '+key)
    for t, name, pan in spots():
        if offset-5 < t < stop:
            x = source(name)*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.foley, t, FOLEY*x, name)
    for left, right in holds():
        i, j = round((left-offset)*SR), round((right-offset)*SR)
        n = round(.055*SR)
        lo, hi = max(0, i-n), min(len(m.voice), j+n)
        if hi > lo:
            k = np.arange(lo, hi)
            gain = np.maximum(0, np.maximum(i-k, k-j))/n
            gain[k >= j] = np.minimum(1, (k[k >= j]-j)/(SR*.0005))      # the first sound after a silence keeps its edge
            for bus in (m.foley, m.beds):
                bus[lo:hi] *= gain[:, None].astype('f')
    # The tune comes after the silences are cut: notes() already keeps out of them.
    for t, p, box, pan, length, level in notes():
        if offset-3 < t < stop:
            x = tone(p, box, round(length, 2))*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.beds, t, TUNE*level*x, 'tune '+str(p))


_original = getattr(audio.Mix.write, '_bg_original', audio.Mix.write)


def write(m, key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m, key)


if __name__ != '__main__' and F.dir == HERE:
    write._bg_original = _original
    audio.Mix.write = write


def db(x):
    return round(float(20*np.log10(max(1e-6, audio.rms(x)))), 1)


def check(first, last):
    """mix one part in memory and print numbers; writes nothing"""
    rows = json.loads((F.out / 'global.json').read_text())['lines']
    m = audio.Mix(last-first)
    for r in rows:
        if r['t1'] > first and r['t0'] < last:
            x = audio.voice_clip(HERE / F.cfg['timeline']['vo_dir'] / (r['id']+'.wav'))
            i = max(0, round((first-r['t0'])*SR))
            m.say(max(0, r['t0']-first), x[i:])
    design(m, first)
    env = np.minimum(sosfilt(butter(1, 10, fs=SR, output='sos'), abs(m.voice))*29, 1).astype('f')
    m.beds *= (1-.553*env[:, None])
    m.foley *= (1-.40*env[:, None])
    on = env > .55
    print(f'{first:.0f}-{last:.0f} s  voice {db(m.voice[on])}  bed {db(m.beds[on])}  foley {db(m.foley[on])}  peak {abs(m.foley).max():.3f}')
    for r in rows:
        if first <= r['t0'] and r['t1'] <= last:
            s = slice(round((r['t0']-first)*SR), round((r['t1']-first)*SR))
            v, o = db(m.voice[s][on[s]]), db((m.beds[s]+m.foley[s])[on[s]])
            if v-o < 15:
                print('  close to the voice:', r['id'], v, o)
    for a, b in holds():
        if first <= a and b <= last:
            s = slice(round((a-first)*SR), round((b-first)*SR))
            print(f'  silence {a:.2f}-{b:.2f} ({b-a:.2f} s) foley {db(m.foley[s])} bed {db(m.beds[s])}')
    return [(float(np.sum(np.square(x[on], dtype='f8')))/(x.ndim*max(1, on.sum())), int(on.sum())) for x in (m.voice, m.beds, m.foley)]


if __name__ == '__main__':
    if len(sys.argv) > 2:       # 45 s parts, so memory stays small
        first, last = float(sys.argv[1]), min(float(sys.argv[2]), finish()+.1)
        parts = [check(a, min(a+45, last)) for a in np.arange(first, last-1, 45)]
        n = sum(p[0][1] for p in parts)
        print('all: voice/bed/foley', [round(10*np.log10(sum(p[k][0]*p[k][1] for p in parts)/n+1e-12), 1) for k in range(3)])
    else:
        found = list(spots())
        print('foley', len(found), 'notes', len(list(notes())), 'silences', len(holds()), 'end', finish())

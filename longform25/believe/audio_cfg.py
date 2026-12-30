"""Red Marble's sound. A jar that will not open, a rock that rolls, and one real pop."""
import json
import re
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.signal import butter, resample_poly, sosfilt
from filmkit import audio, film

F = film.current()
SR = audio.SR
BED, CUES = {}, {}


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
    seq = lines()[key]
    if word == '$':
        return seq[-1][1]
    if not word:
        return seq[0][0]
    hits = [a for a, b, w in seq if re.sub('[^a-z0-9]', '', w.lower()) == word]
    if len(hits) <= index:
        raise ValueError((key, word, index, seq))
    return hits[index]


# word:sound, a digit after the word picks the repeated word. Everything sits on the word that is spoken.
CONTACTS = """
01_n1 truck:box shouldnt:creak that2:whoosh
01_v1 impossible:creakfar
01_n2 oh:rub everybody:swish do:swish
01_v2 kid:creakfar
01_n3 problem:creak thinks:clapsoft just:whoosh truck:TRUCKFALL@-.35
01_n4 people:feet help:chalk lose:chalk
01_n5 rock:wind roll:ROLL believe:cheer friend:cheer
02_n1 boy:drag jar:strain christmas:tap
02_n2 fan:cheer four:strain
02_o1 it:strain
02_n3 cant:flop shouting:rub
02_n4 omar:TRAIN spoon:spoon fridge:metal
02_r1 pillow:rub
02_n5 ghosts:cloth report:rub
02_n6 fridge:metal milk:glass sorry:rub fridge2:woodtap
02_n7 fridge:whoosh lighter:swish
03_n1 sofa:sofa car:creak anyway:metal
03_n2 van:skid stuck:skid kid:rub
03_n3 crane:creak
03_n4 wrestling:strain beat:SLAM@.5 again:clapsoft fly:whoosh fence:flop@-.35
03_n5 rule:chalk once:chalk
03_n9 rosie:step cream:tap scoop:plop every:plop believe:plop
03_n6 list:chalk names:chalk line:chalk everybody:chalk
03_n7 well:goat train:TRAIN piano:pianonote cactus:creakfar bride:cheer lines:chalk
03_n8 harder:drag street:cheer
04_n1 cole:sole marble:rub string:cloth
04_n2 laughs:laugh go:sole
04_n3 laugh:sole
04_n4 climb:sand night:sand push2:strain moves:grind
04_n5 enough:rub train:TRAIN
04_o1 always:step
04_n6 suitcase:creak now:TRUNK@.5
05_n1 laughs:laugh bread:strain always:sole
05_n2 bakery:sole barrel:wood goat:goat finds:step lemonade:glass
05_n4 down:glass
05_n5 rock:sand push:strain push2:strain
05_n6 him:wind
06_n1 square:crowd band:brass cake:plop
06_n2 bell:metal breath:breath believe:cheer
06_n3 pull:strain red:strain
06_n4 laughs:giggle else:laugh
06_n5 stop:feet lines:rub cake:plop
06_n7 van:rub
06_n6 ground:QUAKE
06_c1 told:creak
07_n1 breaks:CRACK leans:grind rolls:ROLL
07_n2 tower:SMASH@.35 cinema:SMASH@.6 one:crowdgasp
07_n3 runs:run
07_n4 bell:strain
07_n5 everybodys:run omars:run you:skid
07_b1 omar:rollfar
07_n6 rock:ROLL bakery:SMASH@.35
07_n7 up:rollfar big:rollfar grabs:grab
07_n9 wrong:sole
07_n10 round:sole hands:rub hands:ROLL@.3 hundred:STOP@.25
07_n11 eyes:rub whispers:rub heavier:grind
07_n12 looks:rub
07_n13 push:grind step:grind steps:ROLL edge:grind
07_n14 lands:SLAMBIG@.5 paper:rattle window:GLASS@.62
08_n1 believe:cheer truck:creak cake:strain
08_n2 cole:sole rain:rain umbrellas:cloth
08_n3 wind:wind shade:rub goat:goat
08_n7 story:laugh believes:giggle
08_n4 jar:strain hope:rub
08_o2 do2:strain
08_n5 pop:POP@.15 months:crunch power:crunch
08_r1 loosened:rub
08_n6 strongest:creak friend:rub
"""


def spots():
    for row in CONTACTS.strip().splitlines():
        key, *events = row.split()
        for token in events:
            token, _, late = token.partition('@')      # sound@.4 = .4 s after the word
            word, name = token.split(':')
            word, index = re.match(r'(.*?)(\d?)$', word).groups()
            yield at('c'+key, word, int(index or 1)-1)+float(late or 0), name, .06*(-1)**len(word)


# library file, playback percent, low-pass Hz, seconds, relative level
FX = {
    'chalk': ('broom_sweep', 190, 4200, .22, .6), 'spoon': ('keys_jingle', 88, 4200, .7, .55), 'glass': ('keys_jingle', 150, 5000, .22, .45),
    'drag': ('broom_sweep', 74, 1500, .5, .6), 'cloth': ('cloth_move', 80, 2400, .5, .8), 'step': ('step_floor_one', 108, 2700, .34, .9),
    'grind': ('wood_rattle', 34, 700, 1.3, .95), 'laugh': ('crowd_laugh', 98, 2100, 1.3, .34), 'rain': ('broom_sweep', 60, 3600, 2.0, .35),
    'plop': ('water_plop', 84, 1500, .25, .55), 'crunch': ('ice_crack', 170, 3400, .22, .55), 'poptop': ('hand_catch', 170, 3800, .16, 1.5),
    'chug': ('whoosh_air', 128, 1500, .24, .62), 'shatter': ('ice_crack', 128, 5200, .9, .95), 'rollfar': ('rumble_low', 92, 380, 2.0, .55),
    'creak': ('metal_creak', 72, 1400, .8, .7), 'creakfar': ('door_creak', 54, 700, 1.3, .55), 'groan': ('door_creak', 40, 760, 1.6, 1.15),
    'metal': ('metal_creak', 96, 1900, .6, .6), 'strain': ('door_creak', 58, 900, .8, .6), 'cat': ('cat_meow', 104, 3000, .7, .5),
    'rub': ('cloth_move', 95, 1900, .42, .66), 'cuff': ('cloth_move', 126, 3700, .33, .78), 'page': ('paper_page', 108, 3500, .5, .72),
    'boathull': ('wood_rattle', 66, 1300, .7, .8), 'whoosh': ('whoosh_air', 90, 2000, .6, .55), 'swish': ('whoosh_air', 104, 2400, .5, .8),
    'sofa': ('sit_down', 82, 1500, .5, .8), 'breath': ('gasp_one', 92, 1500, .47, .40), 'tap': ('bamboo_knock', 108, 2600, .22, .66),
    'woodtap': ('bamboo_knock', 80, 1700, .25, .7), 'slamfar': ('slam_heavy', 62, 420, .9, .55), 'wind': ('wind_gust', 80, 1100, 1.4, .55),
    'sole': ('step_floor_one', 98, 2600, .38, 1.), 'sand': ('broom_sweep', 118, 1900, .34, .8), 'feet': ('step_floor_run', 92, 1700, 1.1, .7),
    'run': ('step_floor_run', 122, 2200, 1.1, .85), 'wood': ('door_knock', 72, 1350, .45, .9), 'garage': ('metal_creak', 58, 1500, 1.2, .85),
    'flop': ('hand_catch', 62, 1100, .4, .95), 'ring': ('keys_jingle', 120, 4200, .4, .5), 'skid': ('broom_sweep', 72, 2100, .8, .8),
    'splash': ('splash_big', 96, 2200, .9, .45), 'splashlow': ('splash_big', 70, 1200, .9, .50), 'splashbig': ('splash_big', 82, 2100, 1.7, .95),
    'clock': ('bell_ring', 56, 1600, 1.1, .50), 'clapsoft': ('applause_small', 98, 1900, 1., .26), 'cheer': ('crowd_cheer', 98, 1800, 1.1, .28),
    'crowd': ('crowd_cheer', 92, 1300, 1.5, .24), 'crowdgasp': ('crowd_gasp', 98, 2100, .9, .42), 'giggle': ('crowd_laugh', 116, 2300, .9, .26),
    'box': ('hand_catch', 80, 2200, .37, .9), 'grab': ('hand_catch', 92, 2500, .35, 1.2), 'drip': ('water_plop', 116, 2400, .3, .5),
    'book': ('hand_catch', 58, 1300, .4, 1.), 'drawer': ('wood_rattle', 74, 1500, .7, .75), 'hammer': ('door_knock', 128, 2900, .3, .85),
    'crackfar': ('ice_crack', 80, 1300, .8, .7), 'crack': ('ice_crack', 88, 3200, 1.0, 1.35), 'slam': ('slam_heavy', 64, 800, 1.5, 1.5),
    'rattle': ('wood_rattle', 62, 1700, 1.8, 1.25), 'brush': ('broom_sweep', 150, 3000, .5, .6), 'stampdown': ('slam_heavy', 170, 1500, .25, 1.),
    'low': ('rumble_low', 80, 340, 2.2, 1.),
}


@lru_cache(None)
def pluck(pitch, hard=.03, dec=.5):
    t = np.arange(round(SR*1.2), dtype='f')/SR
    p = 2*np.pi*440*2**((pitch-69)/12)*t
    x = (np.sin(p)*np.exp(-t/dec)+.3*np.sin(2*p)*np.exp(-t/(dec*.6))+.12*np.sin(3*p)*np.exp(-t/(dec*.4)))
    return audio.fade(np.column_stack((x, x)).astype('f')*hard, .02)


def stack(*parts):
    parts = [(round(t*SR), x*g) for t, x, g in parts]
    out = np.zeros((max(i+len(x) for i, x in parts), 2), 'f')
    for i, x in parts:
        out[i:i+len(x)] += x
    return out


@lru_cache(None)
def source(name):
    if name == 'TRUCKFALL':
        return stack((.38, source('slam'), .8), (.42, source('rattle'), .7), (.62, source('box'), .7))
    if name == 'TRUNK':
        return stack((.22, source('box'), 1.2), (.26, source('wood'), .8))
    if name == 'SLAM':
        return stack((.18, source('box'), 1.1), (.20, source('woodtap'), .9))
    if name == 'TRAIN':
        return stack(*[(.27*i, source('chug'), .95-.07*i) for i in range(7)], (.05, source('creakfar'), .5))
    if name == 'ROLL':
        return stack((0, source('low'), .9), (0, source('grind'), .8), (.9, source('grind'), .7))
    if name == 'SMASH':
        return stack((0, source('slam'), .85), (.05, source('rattle'), 1.), (.55, source('rattle'), .5))
    if name == 'CRACK':
        return stack((0, source('crack'), 1), (.45, source('crack'), .8), (.7, source('grind'), .8))
    if name == 'STOP':
        return stack((0, source('slam'), 1.), (.10, source('low'), .5))
    if name == 'SLAMBIG':
        return stack((0, source('slam'), 1.15), (.04, source('low'), .9), (.3, source('rattle'), .7))
    if name == 'QUAKE':
        return stack((0, source('low'), 1), (.2, source('rattle'), .6), (.4, source('clock'), .7), (1.0, source('clock'), .4))
    if name == 'GLASS':
        return stack((0, source('shatter'), 1), (.22, source('shatter'), .7), (.5, source('shatter'), .5))
    if name == 'POP':
        return stack((0, source('poptop'), 1.2), (.05, pluck(79, .02, .25), 1), (.55, source('spoon'), .5))
    if name in ('goat', 'brass'):
        return voice(name)
    if name == 'pianonote':
        return stack((0, pluck(60, .022, .9), 1), (.02, pluck(64, .018, .9), 1), (.04, pluck(67, .018, .9), 1))
    key, speed, cut, length, level = FX[name]
    raw = audio.recording(key)
    onset = np.flatnonzero(abs(raw).max(axis=1) >= abs(raw).max()*.045)[0]
    x = resample_poly(raw[onset:onset+round(SR*length*2.2)], 100, speed, axis=0)[:round(SR*length)]
    x = sosfilt(butter(2, cut, fs=SR, output='sos'), x, axis=0).astype('f')
    audio.fade(x, .005)
    n = min(len(x), round(SR*.075))
    x[-n:] *= np.linspace(1, 0, n)[:, None]
    return x*min(.019*level/audio.rms(x), .135/abs(x).max())


def buzz(f, amp, cut, seed=0):
    ph = np.cumsum(f)/SR
    x = sum(np.sin(2*np.pi*k*ph)/k for k in range(1, 12))+.12*np.random.default_rng(seed).standard_normal(len(f))
    x = sosfilt(butter(2, cut, btype='band', fs=SR, output='sos'), x)*amp
    return x


@lru_cache(None)
def voice(name):
    """small animal calls and the band's horn, made here"""
    if name == 'goat':
        t = np.arange(round(SR*.75))/SR
        x = buzz(310+34*np.sin(2*np.pi*11*t)-60*t, np.sin(np.pi*t/.75)**.6*(.7+.3*np.sin(2*np.pi*11*t)), (380, 2100)); g = .011
    elif name == 'bark':
        t = np.arange(round(SR*.55))/SR
        e = np.exp(-((t-.06)/.045)**2)+.9*np.exp(-((t-.34)/.05)**2)
        x = buzz(250+190*e, e, (260, 1700), 2); g = .013
    elif name == 'gull':
        t = np.arange(round(SR*1.0))/SR
        q = (t*3) % 1
        x = buzz(1050-330*q, np.sin(np.pi*q)**1.2*(1-.6*t), (800, 3000), 3); g = .008
    else:
        t = np.arange(round(SR*1.0))/SR
        q = np.minimum((t*4).astype(int), 3)
        x = buzz(440*2**((np.array((60, 64, 67, 72))[q]-69)/12.), np.minimum(1, ((t*4) % 1)*12)*(1-(t*4) % 1*.7), (250, 1600)); g = .010
    x = audio.fade(np.column_stack((x, x)).astype('f'), .02)
    return x*g/audio.rms(x)


# ---- the song of Red Marble: A minor, slow, a little sad
THEME = (69, 72, 76, 74, 72, 71, 72, 69)


def tone(pitch, box=False, pan=0, length=2.6):
    t = np.arange(round(SR*min(length, 2.6)), dtype='f')/SR
    p = 2*np.pi*440*2**((pitch-69)/12)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(np.column_stack((x*np.sqrt(1-pan), x*np.sqrt(1+pan))).astype('f'), .025)


@lru_cache(None)
def hum(pitch, length):
    """an old man's closed mouth"""
    t = np.arange(round(SR*length), dtype='f')/SR
    f = 440*2**((pitch-69)/12)*(1+.006*np.sin(2*np.pi*4.6*t)*np.minimum(1, t*3))
    p = 2*np.pi*np.cumsum(f)/SR
    x = np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p)
    x *= np.minimum(1, t/.09)*np.minimum(1, (length-t)/.12)
    return .012*np.column_stack((x, x)).astype('f')


# line, word, notes, seconds a note, style: small quiet phrases, never under the sad silences
SCORE = """
c02_n1 weakest 6 .62 box
c02_n2 believed 6 .64 box
c02_n4 goes 6 .60 box
c02_n5 sister 6 .60 box
c03_n1 battery 8 .54 box
c03_n9 everywhere 8 .50 box
c03_n6 names 6 .60 warm
c03_n7 goat 8 .50 march
c03_n8 harder 6 .80 box
c04_n1 cole 6 .84 warm
c04_n4 night 6 .90 low
c05_n2 finds 6 .62 box
c05_n5 night 5 .95 low
c06_n1 whole 8 .46 march
c06_n7 person 6 .95 low
c07_n8 first 6 1.0 low
c07_n12 best 6 .66 box
c08_n1 now 8 .56 warm
c08_n2 cole 6 .72 box
c08_n3 still 8 .66 warm
c08_n7 vic 6 .60 box
c08_n4 evening 8 .74 box
c08_n6 choose 8 .74 full
"""


def notes():
    for row in SCORE.strip().splitlines():
        key, word, count, gap, style = row.split()
        start, end, gap = at(key, word), at(key, '$')+(2.2 if key == 'c08_n6' else .30), float(gap)
        for i, p in enumerate(THEME[:int(count)]):
            t = start+i*gap
            length = min(2.4, end-t)
            if length < .22:
                break
            yield t, p-12*(style == 'low')+(12 if style == 'box' else 0), style in ('box', 'march'), (-1)**i*.13, length, 1. if style != 'box' else .8
            if style in ('warm', 'full', 'march') and i % 2 == 0:
                yield t, (57, 53, 55, 57)[i//2 % 4], False, 0, length, .5
            if style == 'full' and i % 2 == 0:
                yield t, (60, 57, 59, 60)[i//2 % 4], False, .08, length, .36


def humming():
    return ()


def holds():
    """real silence: only the voice"""
    return [(a, b) for a, b in (
        (at('c04_n3')-.1, at('c04_n4')),
        (at('c05_b1')-.1, at('c05_n4', 'down')),
        (at('c05_r1')-.1, at('c06_n1')),
        (at('c06_n6')-.1, at('c06_n6', 'ground')),
        (at('c07_o2')-.1, at('c07_n8', 'first')),
        (at('c07_n8', '$')+.2, at('c07_n10')),
        (at('c07_n11')-.1, at('c07_n11', 'then')),
        (at('c08_b1')-.1, at('c08_n2')),
    )]


ROOMS = """
01_n1 bed_wind_soft
02_n1 bed_birds
02_o1 room_day
02_n4 bed_birds
02_r1 room_day
03_n2 bed_wind_soft
03_n6 room_day
03_n7 bed_birds
04_n1 bed_wind_soft
04_n4 bed_crickets
05_n1 bed_birds
05_n5 bed_crickets
06_n1 bed_birds
06_n6 bed_wind_soft
07_n14 bed_wind_soft
08_n2 bed_birds
08_n4 room_day
"""


@lru_cache(None)
def room(key):
    x = audio.recording(key, ambient=True)
    gain = .0036 if key == 'bed_stream' else .0045 if key in ('bed_birds', 'bed_crickets') else .0060
    return .042*np.tanh(x*(gain/.042/audio.rms(x)))


def design(m, offset=0):
    m.voice *= .953
    stop = offset+len(m.voice)/SR

    def put(bus, t, x, label):
        m.add(bus, t-offset, x)
        if offset <= t < stop:
            m.cues.append((round(t, 4), label))

    places = [(at('c'+k), names) for k, *names in (r.split() for r in ROOMS.strip().splitlines())]
    places.append((at('c08_n6', '$'), []))
    for (start, names), (end, _) in zip(places, places[1:]):
        for key in names:
            for t in np.arange(start, end, 13.6):
                if t < stop and t+14 > offset:
                    x = audio.loop(room(key), round(min(end-t, 14)*SR))
                    put(m.beds, t, .678*audio.fade(x, .4), 'bed '+key)
    for t, p, box, pan, length, level in notes():
        if offset-3 < t < stop:
            put(m.beds, t, .678*level*tone(p, box, pan, length), 'tune '+str(p))
    for t, x in humming():
        if offset-3 < t < stop:
            put(m.foley, t, .8*x, 'hum')
    for t, name, pan in spots():
        if offset-4 < t < stop:
            x = source(name)*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.foley, t, .702*x, name)
    for left, right in holds():
        i, j = round((left-offset)*SR), round((right-offset)*SR)
        n = round(.055*SR)
        lo, hi = max(0, i-n), min(len(m.voice), j+n)
        if hi > lo:
            k = np.arange(lo, hi)
            gain = np.maximum(0, np.maximum(i-k, k-j))/n
            if right == at('c06_n6', 'ground'):
                gain[k >= j] = np.minimum(1, (k[k >= j]-j)/(SR*.003))
            for bus in (m.foley, m.beds):
                bus[lo:hi] *= gain[:, None]


_original = getattr(audio.Mix.write, '_we_original', audio.Mix.write)


def write(m, key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m, key)


if F.dir == Path(__file__).resolve().parent:
    write._we_original = _original
    audio.Mix.write = write

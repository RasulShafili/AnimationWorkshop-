"""Port Penny's sound. One stamp, one hum, one old pier that groans in the water."""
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
01_n1 holding:creak bus:metal cat:cat
01_n2 you:rub borrowed:page
01_r1 card:page
01_n3 hundred:boathull lend:whoosh hands:SHAKE theirs:sofa
01_n4 got:rub rest:breath sandwich:rub
01_n5 comes:tap friday:slamfar home:creak dark:wind thief:sole
02_n1 yourself:boathull boat:boathull sofa:sofa cow:cow
02_n2 queue:feet bathroom:wood
02_n3 opens:garage cards:page shelf:woodtap stamp:STAMP@-.45 librarian:tap
02_r1 back:tap
02_n4 missing:rub printing:page fast:rub
02_n5 omar:sole looks:page gives:page
02_o1 making:cuff
02_n6 push:strain two:flop
03_n1 oven:metal finds:ring
03_n2 dog:bark walk:skid takes2:bark
03_n3 piano:strain beach:pianonote sea:splash
03_n4 six:clock shake:SHAKE home:SHAKE story:feet
03_n5 thank:clapsoft did2:cheer
03_n6 bed:rub stories:giggle
03_n7 well:rub printer:page
04_n1 borrowing:feet lunch2:box training:strain
04_n2 friday:slamfar comes:sole pier:creak
04_n3 ten:rub door:creak clock:clock
04_n4 shake:SHAKE wet:drip ten:feet running:run
04_n5 clock:clock closes:book opens:page
04_r1 overdue:book
05_n1 home:creak boats:boathull hammer:wood
05_n2 story:feet breakfast:page lunch:run
05_n4 remember:creakfar
05_n5 dance:cheer card:page rest:rub lift:strain
05_n6 clock:clock sits:rub stamp:tap
05_n7 clock:clock walk:sole faster:run
05_n8 theirs:strain
05_n9 dark:wind drawer:drawer close:garage
06_n1 out:sole tired:sand angry:sand sock:drip
06_n2 dancing:crowd band:brass jumping:crowd
06_n3 hear:rub
06_n4 black:splashlow cold:drip chest:splashlow
06_n5 pier:groan
06_n6 mend:hammer picked:creak down:strain
06_n7 waves:splashbig biscuits:rub seagull:gull took:swish
06_n8 crack:CRACK@-.5
07_n1 drops:groan stops:crowdgasp sand:splashlow
07_n2 push:splashlow got2:strain
07_n3 down:groan slowly:creak
07_n4 beach:page stamp:STAMP
07_n5 come:feet water:splashlow shoes:splashlow bakers:splashlow
07_n6 hand:SHAKE stamp:STAMP@.2 two:SHAKE stamp2:STAMP three:SHAKE
07_n7 sofa:SHAKE won:SHAKE danced:SHAKE
07_n8 twenty:SHAKE forty:SHAKE sixty:SHAKE up:groan
07_n9 shoulders:creak coat:splashlow
07_n10 screams:crowdgasp hole:crackfar
07_n11 holding:groan
07_n12 running:run jumps:swish flat:flop@.4
07_o1 jump:swish
07_n13 hand:grab dog:grab pulls:strain
07_n14 off:feet cap:rub push:groan sea:splashlow
07_n15 fall:PIERFALL sea:splashbig@.35 four:splashbig seagull:gull
08_n1 counts:page three:page
08_n2 takes:page since:sand
08_n3 back:rub
08_n4 build:hammer all:wood ton:hammer sitting:creak
08_n5 paints:brush under:brush
08_n6 rule:page late:sole
08_n7 fourteen:strain card:page
08_n8 holding:creak cats:cat likes:metal
08_r2 six:clock
08_n9 first:SHAKE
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
    # the handshake: a soft clasp and two warm little notes, always the same
    if name == 'SHAKE':
        return stack((0, source('cuff'), .9), (.03, pluck(67, .020, .3), 1), (.13, pluck(72, .020, .4), 1))
    if name == 'STAMP':
        return stack((0, source('stampdown'), 1), (.03, source('woodtap'), .8), (.16, source('page'), .4))
    if name == 'CRACK':
        return stack((0, source('crack'), 1), (.12, source('groan'), .9))
    if name == 'PIERFALL':
        return stack((0, source('groan'), 1), (.35, source('rattle'), 1), (.8, source('slam'), .8), (1.0, source('rattle'), .9), (1.5, source('low'), .8))
    if name in ('cow', 'bark', 'gull', 'brass'):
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
    if name == 'cow':
        t = np.arange(round(SR*1.1))/SR
        x = buzz(150+38*np.sin(np.pi*t/1.1), np.sin(np.pi*t/1.1)**.6, (160, 900)); g = .011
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


# ---- the song of the pier: F major, a slow little waltz. Mr. Finn hums it, the band plays it, the last scene keeps it.
THEME = (65, 69, 72, 70, 69, 67, 69, 65)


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
c01_n4 today 6 .60 box
c02_n1 used 8 .58 box
c02_n3 opens 8 .56 box
c02_n6 push 4 .62 box
c03_n1 wonderful 8 .54 box
c03_n2 today 6 .50 box
c03_n3 carries 8 .62 warm
c03_n5 something 8 .60 warm
c03_n6 bed 6 .74 box
c04_n1 august 6 .60 box
c04_n5 closes 4 .90 low
c05_n1 beds 5 .90 low
c05_n6 rosie 6 .92 low
c05_n8 because 4 1.0 low
c05_n9 waits 6 1.05 low
c06_n2 lights 8 .46 march
c06_n7 hours 6 1.05 low
c07_n5 come 8 .70 warm
c07_n7 stories 8 .62 warm
c07_n8 forty 8 .60 full
c07_n9 gently 5 .90 warm
c07_n14 cap 6 .95 low
c07_n15 quiet 5 1.0 low
c08_n2 number 6 .80 box
c08_n3 put 5 .80 warm
c08_n4 build 8 .54 full
c08_n5 under 6 .74 warm
c08_n6 late 6 .74 box
c08_n8 cats 6 .56 box
c08_n9 who 8 .60 full
"""


def notes():
    for row in SCORE.strip().splitlines():
        key, word, count, gap, style = row.split()
        start, end, gap = at(key, word), at(key, '$')+(2.2 if key == 'c08_n9' else .30), float(gap)
        for i, p in enumerate(THEME[:int(count)]):
            t = start+i*gap
            length = min(2.4, end-t)
            if length < .22:
                break
            yield t, p-12*(style == 'low')+12*(style == 'box'), style in ('box', 'march'), (-1)**i*.13, length, 1. if style != 'box' else .8
            if style in ('warm', 'full', 'march') and i % 2 == 0:
                yield t, (53, 58, 60, 53)[i//2 % 4], False, 0, length, .5
            if style == 'full' and i % 2 == 0:
                yield t, (57, 62, 64, 57)[i//2 % 4], False, .08, length, .36


def humming():
    """Under the pier: six notes, then he has seen the light and stops."""
    a, z = at('c06_n3', 'somebodys')-.1, at('c06_n4', 'middle')
    t, i = a, 0
    while t < z-.5:
        yield t, hum(THEME[i % 8]-12, .66 if i % 4 != 3 else 1.1)
        t += .72 if i % 4 != 3 else 1.2
        i += 1


def holds():
    """real silence: only the voice"""
    return [(a, b) for a, b in (
        (at('c04_n2', 'he', 1)-.05, at('c04_n3', 'ten')),
        (at('c05_n3'), at('c05_o1')),
        (at('c05_r1')-.2, at('c05_n9', 'waits')),
        (at('c06_f1', '$')+.05, at('c06_n6', 'mend')),
        (at('c06_b1')-.2, at('c06_n8', 'crack')),
        (at('c07_b1', '$')+.1, at('c07_n9', 'shoulders')),
        (at('c07_b2')-.1, at('c07_n14', 'off')),
        (at('c08_r1')-.15, at('c08_n3', 'back')),
    )]


ROOMS = """
01_n1 bed_birds
01_n3 bed_wind_soft
01_n4 room_day
02_n1 bed_birds
02_n3 room_day
02_n6 bed_wind_soft
03_n1 bed_city
03_n2 bed_birds
03_n4 room_day
04_n1 room_day
05_n1 bed_wind_soft
05_n5 room_day
05_n9 bed_crickets
06_n1 bed_wind_soft
06_n4 bed_stream
07_n4 bed_wind_soft
07_n6 bed_stream
07_n10 bed_wind_soft
07_n14 bed_wind_soft
08_n1 bed_crickets
08_n4 bed_birds
08_n6 room_day
08_n7 bed_birds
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
    places.append((at('c08_n9', '$'), []))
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
            if right == at('c06_n8', 'crack'):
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

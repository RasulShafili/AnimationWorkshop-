"""Whitepan. Word-locked mix and numerical preview. See SOUND.md."""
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


def contacts():
    for row in CONTACTS.strip().splitlines():
        key, *events = row.split()
        for token in events:
            token, _, late = token.partition('@')
            word, name = token.split(':')
            word, index = re.match(r'(\d+|.*?)(\d?)$', word).groups()
            yield at('c'+key, word, int(index or 1)-1)+float(late or 0), name, .07*(-1)**len(word)


def wide(x):
    return np.column_stack((x, x)).astype('f')


def low(x, cut):
    return sosfilt(butter(2, cut, fs=SR, output='sos'), x, axis=0).astype('f')


def pitch_hz(p):
    return 440*2**((p-69)/12)



@lru_cache(None)
def source(name):
    if name.startswith("hill_"):
        return .49*source(name[5:])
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
    return x*min(.019*level/audio.rms(x), (.185 if name == "wood" else .135)/abs(x).max())


@lru_cache(64)
def tone(pitch, box=False, length=2.6):
    t = np.arange(round(SR*min(length, 2.6)), dtype='f')/SR
    p = 2*np.pi*pitch_hz(pitch)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(wide(x), .025)


def finish():
    return json.loads((F.out / "global.json").read_text())["total"]


VOICE, ROOM, TUNE, FOLEY = .96, 1.27, .86, .96
CONTACTS = """
01_n1 morning:socks standing:socks door:rub
01_n3 hiding:wool sofa:creak scared:wool
01_n4 breakfast:bag packed:panel gone:engine dinner:salt
01_n6 wake:snowlie bed:creak salt:drag
01_n7 stop:cuff towns:salt
02_n1 people:sole polite:sole1
02_n2 shaking:chair humming:engine
02_n3 class:page a:paper asleep:snowlie football:ball coming:sole holds:grab
02_n4 cuts:snip hair:snip seconds:shut dentist:creak park:clink
02_n5 chairs:chair chew:bread
02_n6 dug:stick mines:salt
02_n7 bell:bell doors:latch lock:latch click:latch curtains:wool
02_n9 comes:door in:socks ties:rub toe:cuff goes:drag
02_n10 morning:cupsoft tired:spoon
03_n1 somebody:drag sits:sit down:creak
03_n2 headphones:rub
03_n3 plate:plate takes:leaf fries:rub
03_n4 drops:tray tray:spoon climbs:chair window:creak ground:snowlie
03_j1 loads:bread
03_n6 wrong:page beats:ball football:feet haircut:snip
03_n8 eyes:wool questions:chalk
03_j2 hiding:rub fish:paper
03_n10 bell:bell lock:latch ties:rub string:cuff up:socks
03_n11 walk:socks street:socks shoes:socks bakers:socks holes:socks stop:socks
04_n1 opened:latch door:door
04_n2 lift:cuff torch:grab string:rub
04_n3 bed:wool street:slippers slippers:slippers
04_n4 twelve:crackfar noise:sigh slowly:creak sits:chair roof:crackfar chimney:tapsoft
04_n5 chair:drag fries:plate comes:sole
04_n6 puts:book table:tapsoft presses:tap
04_n7 lifts:cuff knocks:far three:far times:far
04_n8 up:rub wall:wool
05_n1 kitchen:cupsoft off:latch
05_n3 come:sole lean:chair back:wool hands:cuff
05_n4 crying:wool
05_n5 push:drag wardrobe:creak door:chair bed:slide wardrobe2:chair nail:nail window:nail shut:nail comes:socks string:rub
05_n6 take:clink cut:snip
05_n7 picks:rub winds:cuff goes:socks bed:snowlie
05_n8 curtains:wool laughs:laughfar
05_n9 market:bag
06_n1 hits:tapsoft bigger:tap shoe:road
06_n2 wardrobe:creak milo:socks
06_n3 takes:feet lake:sole house:sole1 feet:sole step:sole1
06_n4 note:page switch:rub
06_n5 map:paper wall:tapsoft pillars:salt thinner:crackfar
06_n6 groan:salt pipes:axe
06_n7 photo:page stick:stick
06_n8 crack:crackfar knocked:wood three:wood times:wood
06_n9 thunder:salt wakes:snowlie feet:socks up2:socks
06_m2 floor:stick walls:far ceiling:stick
06_n12 map:page tunnels:drag dancing:feet
07_n1 push:latch stairs:sole fall:salt
07_n2 run:run stops:rub drum:grab trumpet:clink
07_n3 run:run home:feet lock:latch doors:shut hide:wool sofa:creak
07_n5 hand:rub go:sole nearest:sole1
07_n7 door:latch opens:door
07_n8 knocks:stick spoon:tap street:feet bus:engine barber:stick dentist:wood
07_n9 knocks:wood knocks2:far knocks3:stick open:door run:run street:crackfar sits:salt
07_n10 paper:paper
07_n11 runs:run bell:bell
07_n12 count:paper dogs:dog
07_n13 sat:sit close:rub groan:salt feet:sole up:sole1
07_n14 walk:sole slowly:sole1 middle:sole square:sole1
07_n16 picks:grab
07_n19 falling:salt heels:crackfar run:run run2:feet into:grab coat:wool
08_n1 rock:tap checked:paper twice:tap
08_n2 fish:paper come:sole
08_n3 bus:engine
08_d1 down:sit
08_n4 maths:page saved:grab shot:ball dance:feet barber:snip
08_n5 chairs:chair bring:drag fries:plate gone:bread
08_n6 up:snowlie feet:socks check:socks stand:socks
08_n8 light:latch door:door opens:creak
08_n9 blanket:wool cookie:leaf eat:bread torch:grab string:rub knot:cuff takes:socks home:socks
"""
def sigh():
    # A single descending breath from the house, through the roof disappearing.
    n = round((at('c04_n4','chimney')-at('c04_n4','noise'))*SR)
    u = np.linspace(0,1,n,dtype='f')[:,None]
    air = audio.loop(room('wind'), n)
    body = audio.loop(source('salt'), n)
    return (air*1.55+body*.64)*np.maximum(0,np.sin(np.pi*u))**.8


MADE = {'sigh': sigh}
FX = {
    'sit': ('sit_down', 92, 1700, 0.5, 0.8),
    'creak': ('door_creak', 62, 900, 0.7, 0.55),
    'chair': ('wood_rattle', 82, 1500, 0.5, 0.7),
    'cuff': ('cloth_move', 126, 3700, 0.33, 0.78),
    'rub': ('cloth_move', 95, 1900, 0.42, 0.62),
    'wool': ('cloth_move', 80, 2400, 0.55, 0.8),
    'plate': ('plate_set', 90, 2900, 0.42, 0.8),
    'tray': ('plate_set', 70, 2100, 0.5, 0.85),
    'bread': ('crunch_eat', 66, 1400, 0.4, 0.42),
    'leaf': ('paper_rustle', 126, 3600, 0.4, 0.6),
    'spoon': ('plate_set', 168, 4300, 0.25, 0.5),
    'latch': ('click_metal', 84, 3300, 0.24, 0.8),
    'drag': ('broom_sweep', 74, 1500, 0.45, 0.65),
    'page': ('paper_page', 108, 3500, 0.5, 0.74),
    'paper': ('paper_rustle', 90, 3000, 0.55, 0.7),
    'book': ('hand_catch', 58, 1300, 0.4, 0.9),
    'snowlie': ('cloth_move', 62, 1500, 0.7, 0.95),
    'slide': ('broom_sweep', 60, 1500, 0.9, 0.7),
    'crackfar': ('ice_crack', 72, 1100, 0.6, 0.6),
    'laughfar': ('crowd_laugh', 84, 800, 0.8, 0.24),
    'chalk': ('broom_sweep', 190, 4200, 0.22, 0.6),
    'sole': ('step_floor_one', 98, 2600, 0.3, 1.0),
    'sole1': ('step_floor_one', 104, 2500, 0.3, 0.9),
    'socks': ('step_floor_one', 122, 1300, 0.25, 0.8),
    'slippers': ('broom_sweep', 104, 1200, 0.35, 0.6),
    'feet': ('step_floor_run', 92, 1500, 1.1, 0.6),
    'run': ('step_floor_run', 126, 2200, 1.1, 0.85),
    'bag': ('wood_rattle', 118, 1700, 0.4, 0.5),
    'tap': ('bamboo_knock', 100, 2300, 0.22, 0.66),
    'tapsoft': ('bamboo_knock', 86, 1500, 0.2, 0.45),
    'ball': ('ball_bounce', 90, 1700, 0.4, 0.8),
    'door': ('door_creak', 92, 1500, 0.7, 0.6),
    'grab': ('hand_catch', 80, 1900, 0.35, 0.95),
    'cupsoft': ('plate_set', 118, 2000, 0.3, 0.4),
    'axe': ('metal_creak', 150, 1600, 0.3, 0.4),
    'clink': ('keys_jingle', 104, 2300, 0.3, 0.3),
    'dog': ('dog_bark', 112, 2300, 0.4, 0.38),
    'bell': ('bell_ring', 65, 1850, 1.55, .72),
    'snip': ('click_metal', 132, 4800, .17, 1.04),
    'engine': ('engine_run', 90, 550, 1.3, .55),
    'shut': ('door_close_wood', 90, 1400, .5, .84),
    'salt': ('rumble_low', 72, 255, 2.4, .68),
    'nail': ('bamboo_knock', 117, 1900, .17, .95),
    'wood': ('door_knock', 79, 1850, .255, 1.84),
    'far': ('door_knock', 79, 740, .255, .77),
    'tin': ('click_metal', 61, 2900, .21, 1.1),
    'pot': ('plate_set', 72, 2600, .24, .85),
    'panel': ('car_door', 105, 1300, .21, .89),
    'stick': ('bamboo_knock', 84, 2200, .24, .92),
    'road': ('hand_catch', 51, 940, .27, .87),
    'rim': ('plate_set', 118, 3300, .15, .75),
}
DOORS = ('c01_n2','c03_n12','c07_n6','c08_n7','c08_n10')


KNOCK_AT = (.20,.55,.90)      # same numbers as sc_kit.KNOCK_AT


def beats(key):
    if key != DOORS[-1]:      # three even knocks alone, after the last spoken word
        return [at(key,'$')+d for d in KNOCK_AT]
    return [at(key,w) for w in ('knocked','door','three')]


def spots():
    yield from contacts()
    for key in DOORS:
        for t in beats(key):
            yield t, 'wood', 0
    for t in beats('c07_n16'):
        yield t, 'tin', -.12
    # Each new face brings a different object. Fold them into one pulse.
    key = 'c07_n17'
    band = ['stick','pot','panel','rim','road','tin']
    for j,w in enumerate(('juno','mom','driver','barber','teacher','mayor')):
        yield at(key,w), band[j], (-1)**j*.45
    for j,w in enumerate(('pots','doors','road')):
        yield at(key,w), ('pot','panel','road')[j], .15
    a,b = at(key,'nine'), at(key,'knocking')
    for j,t in enumerate(np.linspace(a,b,7)):
        for k in range(min(6,j+2)):
            yield t, 'hill_'+band[k], (-1)**k*(.2+.12*k)
    for w,i in [('sound',0),('three',0),('three',1)]:
        yield at('c07_n18',w,i), 'far', .84


def holds():
    return [(beats(k)[-1]+.42 if k in DOORS else at(k,'$'),at(next_key)) for k,next_key in (
        ('c01_n2','c01_n3'),('c02_n8','c02_n9'),('c03_n12','c04_n1'),
        ('c04_n4','c04_n5'),('c07_n14','c07_n15'),('c07_n19','c07_m2'))] + [
        (at('c05_n6','cut')+.23,at('c05_b4')),
        (at('c06_n13','stops'),at('c07_n1')),
        (at('c07_n17','$'),at('c07_n18')),
        (at('c08_n10','three')+.3,finish())]


# The gap and two close notes follow the first door exactly.
SCORE = """
02_n2 seventeen 2
02_n6 whitepan 3
02_n9 milos 3
03_n2 new 2
03_n5 best 4
03_n7 laugh 2
04_n5 morning 2
05_n7 winds 2
05_n9 saturday 2
06_n7 photo 4
06_n9 slept 3
06_n10 eight 2
07_n2 run 1
07_n8 does 3
07_n12 hill 2
08_n1 new 4
"""
PHRASE = ((50,66,69,64), (47,62,66,61), (43,59,64,62), (45,61,64,62))


def notes():
    first, second, third = beats('c01_n2')
    for row in SCORE.strip().splitlines():
        key, word, count = row.split()
        start = at('c'+key,word)
        for j,(bass,*pitches) in enumerate(PHRASE[:int(count)]):
            t = start+j*2.94
            if t < 60 or t+3.4 > finish()-60:
                continue
            yield t,bass,False,-.12,2.55,.45
            for i,(pitch,delay) in enumerate(zip(pitches,(0,second-first,third-first))):
                yield t+delay,pitch,i==1,.12,2.1,(.72,.48,.61)[i]


ROOMS = """
01_n1 wind
01_n3 air
01_n4 wind
01_n6 air
01_n7 wind
02_n1 air
02_n6 wind
02_n7 air hum
03_n1 air
03_n8 wind
03_n10 air hum
03_n11 wind
04_n5 air
05_n1 air hum
05_n3 air
05_n5 air hum
05_n9 wind
06_n3 wind
06_n4 air machine
07_n1 air
07_n2 wind
08_n3 air
08_n6 wind
08_n9 air
"""


@lru_cache(None)
def room(key):
    if key in ('hum','machine'):
        t = np.arange(14*SR)/SR
        phase = 2*np.pi*88*t + .13*np.sin(2*np.pi*t)
        return wide((np.sin(phase)+.48*np.sin(2*phase)+.19*np.sin(3*phase))
                    * (.004 if key=='hum' else .009))
    if key == 'air':
        # Filmkit roomtone, using a running mean for the DC block.
        x = np.cumsum(np.random.default_rng(7).standard_normal(14*SR))
        sums = np.cumsum(np.pad(x,(2205,2205),mode='edge'))
        x = wide(x-(sums[4410:]-sums[:-4410])/4410)
    else:
        x = low(audio.recording('bed_wind_soft',ambient=True),1100)
    return .028*np.tanh(x*((.006 if key=='air' else .005)/.028/audio.rms(x)))


def design(m, offset=0.):
    m.voice *= VOICE
    stop = offset+len(m.voice)/SR

    def put(bus, t, x, label):
        m.add(bus, t-offset, x)
        if offset <= t < stop:
            m.cues.append((round(t, 4), label))

    places = [(at('c'+k), names) for k, *names in (r.split() for r in ROOMS.strip().splitlines())]
    places[0] = (0., places[0][1])
    places.append((finish(), []))
    for (start, names), (end, _) in zip(places, places[1:]):
        for key in names:
            for t in np.arange(start, end, 13.5):
                if t < stop and t+14 > offset:
                    x = audio.loop(room(key), round(min(end-t+(0 if key=="machine" else .2), 14)*SR))
                    put(m.beds, t, ROOM*audio.fade(x, .4), 'bed '+key)
    restart = at('c07_n1','starts')
    if offset-6 < restart < stop:
        put(m.beds, restart, audio.fade(room('machine')[:4*SR].copy(), .55), 'pump restart')
    for t, p, box, pan, length, level in notes():
        if offset-3 < t < stop:
            x = tone(p, box, round(length, 2))*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.beds, t, TUNE*level*x, 'tune '+str(p))
    # Leave only the isolated transients over speech.
    windows = [(at(k)-.38, beats(k)[-1]+.84) for k in DOORS]
    windows += [(at('c07_n16','knocks')-.4,at('c07_n19'))]
    for left,right in windows:
        i,j = round((left-offset)*SR),round((right-offset)*SR)
        lo,hi = max(0,i-SR//8),min(len(m.voice),j+SR//8)
        if lo < hi:
            k = np.arange(lo,hi)
            m.beds[lo:hi] *= (np.maximum(0,np.maximum(i-k,k-j))*8/SR)[:,None]
    for t, name, pan in spots():
        if offset-10 < t < stop:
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


_original = getattr(audio.Mix.write, '_sc_original', audio.Mix.write)


def write(m, key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m, key)


if __name__ != '__main__' and F.dir == HERE:
    write._sc_original = _original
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
        first, last = float(sys.argv[1]), min(float(sys.argv[2]), finish())
        parts = [check(a, min(a+45, last)) for a in np.arange(first, last, 45)]
        n = sum(p[0][1] for p in parts)
        print('all: voice/bed/foley', [round(float(10*np.log10(sum(p[k][0]*p[k][1] for p in parts)/n+1e-12)), 1) for k in range(3)])
    else:
        found = list(spots())
        print('foley', len(found), 'notes', len(list(notes())), 'silences', len(holds()), 'end', finish())

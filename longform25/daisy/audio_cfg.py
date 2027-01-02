"""Daisy. Word-locked mix and numerical preview. See SOUND.md."""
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
    if i != len(words):
        raise ValueError("Unassigned aligned words")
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


def wide(x):
    return np.column_stack((x, x)).astype('f')


def low(x, cut):
    return sosfilt(butter(2, cut, fs=SR, output='sos'), x, axis=0).astype('f')


def pitch_hz(p):
    return 440*2**((p-69)/12)



@lru_cache(None)
def source(name):
    if name.startswith("snap"):
        return pencil(name)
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


VOICE, ROOM, TUNE, FOLEY = .92, 1.52, .85, 1.09
# Library, playback %, cutoff, maximum length, relative RMS.
FX = {
 'coat': ('cloth_move',80,3100,.71,.72),
 'brush': ('broom_sweep',119,2800,.55,.69),
 'step': ('step_floor_one',105,2400,.36,.91),
 'toe': ('step_floor_one',122,1800,.29,.66),
 'boot': ('step_floor_one',69,1300,.56,1.36),
 'floor': ('door_creak',80,1200,.56,.34),
 'bend': ('door_creak',119,1950,.69,.93),
 'wood': ('bamboo_knock',88,3300,.19,1.05),
 'grain': ('wood_rattle',125,4800,.12,1.2),
 'fibre': ('ice_crack',132,5100,.105,1.4),
 'case': ('plate_set',84,3300,.46,.85),
 'bowl': ('plate_set',109,3100,.58,.85),
 'pen': ('wood_rattle',112,3400,.46,.77),
 'paper': ('paper_rustle',97,3800,.75,.82),
 'page': ('paper_page',96,3900,.59,.88),
 'chair': ('sit_down',97,1800,.73,.91),
 'door': ('door_close_wood',88,2200,.72,1.05),
 'knock': ('door_knock',86,2300,.24,1.03),
 'gate': ('gate_metal_creak',95,1800,1.1,.78),
 'hinge': ('door_creak',84,1600,.95,.68),
 'car': ('car_door',96,1700,.7,1.),
 'motor': ('engine_run',77,600,2,.68),
 'laugh': ('crowd_laugh',104,2100,1.24,.43),
 'clap': ('applause_small',98,2200,1.42,.52),
 'bell': ('school_bell',84,1750,.89,.51),
 'egg': ('egg_crack',112,3000,.18,.93),
 'keys': ('keys_jingle',89,3200,.58,.66),
 'clip': ('click_metal',90,2700,.26,.66),
 'catch': ('hand_catch',90,2800,.4,.96),
 'swing': ('whoosh_low',64,720,1.94,1.28),
 'boom': ('hit_soft',48,420,.35,2.1),
 'brick': ('wood_rattle',66,1700,.28,1.3),
 'gear': ('metal_creak',89,1550,.85,.58),
 'chain': ('metal_creak',58,1250,.75,1.31),
 'fold': ('wood_rattle',74,2300,.58,1.04),
 'clock': ('ship_bell',69,1800,.38,.86),
 'pot': ('bubble_pop',65,760,.24,.28),
}


def pencil(name):
    # One splinter transient with short resonant wood body.
    x = source('fibre').copy()
    for layer, gain in [('wood', .75), ('grain', .48)]:
        y = source(layer)[:len(x)]
        x[:len(y)] += gain*y
    speed = int(name[4:] or 100)
    y = resample_poly(x, 100, speed, axis=0)
    return y*(.146 if name == 'snap' else .066)/abs(y).max()


# Seconds after the indicated word (default first). Grouped contacts share one anchor.
CONTACTS = """
01_n1 boot:.27,1.16,3.1
01_c1 brush:.02
01_n2 coat:1.4 chair:4.4
01_n4 coat:2.6
01_n5 wood:1.66 case:1.69
01_c2 coat:2.3
01_n6 coat:3.8,9
01_n7 boot:.04,.86,1.67 coat:3.1
01_n8 chair:1.37 boot:2.41,3.26 wood:5.36
02_n1 gate:6.5
02_n2 toe:1.6,2.14,3.08,6.5,7.1 coat:9.2 catch:11
02_n4 boot:.11,.96 coat:1.72 step:2.81,3.12,3.43 page:4.18
02_c1 paper:.11,3.4
02_n5 laugh:.08 wood:1.73 chair:10
02_n6 gear:.6 page:4 motor:9.5
02_n9 bell:0 step:.8,1.12,1.46 coat:4.3 egg:egg+.59
02_n10 bowl:1.1,4.7 coat:6
02_p1 bowl:.7
02_n11 chair:.25 pen:4 page:6 keys:8
03_n2 page:1.1,4.9 chair:6
03_n3 brush:2.55,3.2,3.87 coat:7.95
03_n4 coat:.54
03_n5 bell:.65 chair:1 door:3.51 coat:5.22
03_n7 brush:1.58,2.12 toe:3.12,3.66,4.25 coat:5.54
03_n8 coat:2.13 catch:3.69
03_n9 coat:.86,1.8,2.6 pen:5.5 wood:6.2
03_n10 wood:1.66
03_n11 paper:.32,1.27 bowl:2.18 pen:3.6
03_n12 step:5.34,5.65,5.95,6.23,6.54,6.86
03_n13 toe:.74,1.35 hinge:2.31 chair:6.14
04_n1 chair:.24 page:3.14
04_n2 coat:2.3,2.68,3.22,3.61,4.1 brush:6.42
04_n3 wood:1.5 bowl:5.7
04_n4 coat:.29 pen:1.34,1.65,2.03,2.47 wood:2.88,3.27
04_n5 coat:1.5,1.83,2.08
04_n7 coat:.38,3.21,5
04_n8 coat:.38,3.74 wood:2.52 door:5.59 step:6,6.48
04_n9 clap:1
04_n10 chair:.91
05_n1 bowl:4.38
05_n3 gate:.11
05_n7 bend:snap+-0.3
05_n8 coat:.36
06_n1 door:3
06_p1 chair:.83
06_n2 bowl:.92 paper:4.23 coat:7.6 wood:11.1
06_n4 coat:.57 wood:2.14
06_n5 chair:3.5 coat:9.5
06_n6 laugh:.16,7.81
06_p3 snap:he+-0.42 coat:3.55
06_n7 page:.61 floor:2.6
06_n8 boot:3.46,4.29 gear:7.68 paper:10.16
06_n10 bowl:1.81,4.4
06_n11 coat:2.5
07_n1 motor:4.35
07_n2 page:1.71 coat:6.8
07_n3 coat:.83
07_n4 step:.34,.86,1.42 case:2.93 wood:3.02 coat:4.72
07_n5 chair:3.4,3.65,3.94,4.25
07_n7 laugh:6.36
07_c2 coat:1.35
07_n8 case:.35 boot:.64,1.44
07_n9 motor:1.33 page:4.3 keys:6.21 gear:7.26
07_n10 pen:.27
07_n11 paper:.45 page:2.16 step:5.1,5.59,6.07,6.62 gear:7.31 pen:9.62 door:shut+.21 knock:15.25,15.6 motor:15.9
07_n12 swing:0 boom:and+-0.43 brick:and+-0.35
07_n13 motor:.17 car:3 coat:6.71
07_n14 coat:4.29
07_n15 car:1.06 step:1.71,2.07,2.43,2.81,3.21,3.62,4.01,4.4 coat:2.61
07_n17 chair:1.31
07_n18 swing:.09 coat:hand+-0.26
07_c5 chain:$+.39
07_d1 coat:.48
07_n20 gear:7.63 bend:9.31
07_n21 catch:3.4 clip:4.7,5.12 step:6.7,7.14 gear:7.93
07_n22 coat:2.91,3.32 gear:4.5 swing:5.31
07_n23 coat:3.22
07_n24 coat:.63 floor:6.22 fold:7.84
07_n25 step:.37 catch:1.32 swing:1.57 fold:3.32,3.84,4.24 brick:$+.15 clock:$+.32
07_n26 bowl:7.26
07_n27 clip:.76 coat:2.58 wood:please+-0.19
07_c7 bowl:$+.26
08_n2 page:2.01 knock:knocked+.15,knocked+.48 motor:7 door:door+.16 knock:12.32,12.69
08_n3 pen:5.07,5.42
08_n4 page:.41,3.24 paper:6.13
08_n5 case:4.29
08_n6 boot:1,1.86 coat:2.64 bowl:5.4,5.83 chair:8.18
08_n7 coat:3.37
08_n10 coat:2.96
"""


def spots():
    for row in CONTACTS.strip().splitlines():
        k, *events = row.split()
        for event in events:
            name, times = event.split(':')
            for anchor in times.split(','):
                word, _, delay = anchor.rpartition('+')
                t = at('c'+k, word)+float(delay)
                yield t, name, 0. if name == 'snap' else .07
                if name == 'boot':
                    yield t+.081, 'floor', -.12
    rng = np.random.default_rng(79)
    for key in ('c02_n10','c06_n2','c06_n10'):
        for delay in (.48,1.17,3.28):
            yield at(key)+delay,'pot',-.28
    yield at('c08_n8','$')+.49,'snap',0
    start, end = at('c08_n9','$')+.27, at('c08_n10')-.29
    for t in np.linspace(start,end,29):
        yield t+rng.uniform(-.021,.021),'snap'+str(rng.integers(83,124)),rng.uniform(-.54,.54)


def holds():
    ids = list(lines())
    result = []
    for k in '01_c1 01_b1 03_n14 04_c2 04_n10 05_d2 06_n3 07_c4 07_r2 07_n27'.split():
        key = 'c'+k
        result.append((at(key,'' if k=='03_n14' else '$'), at(ids[ids.index(key)+1])))
    return result+[(at('c07_n19')-.15,at('c07_n19')+1.05),
                   (at('c08_n8'),at('c08_n8','$')+.46),
                   (at('c08_n8','$')+.64,at('c08_n9','$')+.08)]


def notes():
    # An upward sixth left hanging. Resolve to D only after the second plea.
    for k, word, bass in SCORE:
        start = at('c'+k, word)
        yield start, bass, False, -.13, 2.55, .59
        yield start, 69, False, .04, 1.94, .84
        yield start+.83, 78, True, .13, 1.53, .69
        if k.startswith('08') or k == '07_n27':
            end = at('c07_n27','please')-.19 if k == '07_n27' else start+2.28
            yield end, 74, False, .02, 2.36, .94
    yield at('c07_c5','stop')-.39, 74, True, 0, .91, .81


SCORE = (
    ('02_n1','house',50), ('02_n2','piano',55), ('02_n11','remy',50),
    ('03_n1','',55), ('03_n9','night',50), ('03_n12','',47),
    ('04_n3','',55), ('04_n6','',47), ('05_n1','',50),
    ('05_n5','',55), ('06_n2','menu',47), ('06_n5','',50),
    ('06_n8','',55), ('06_n9','',47), ('07_n2','',50),
    ('07_n7','',55), ('07_n18','magnus',47), ('07_n27','holds',50),
    ('08_n1','but',55), ('08_n2','now',50),
)
ROOMS = """
01_n1 hush
01_n2 air
02_n1 wind
02_n2 air
02_n4 hush
02_c1 air
02_n6 wind
02_n9 air
03_n13 hush
04_n1 air
04_n10 hush
05_n1 air
05_n3 wind
06_n1 air
06_n9 hush
06_b1 air
06_n11 wind
07_n1 air
07_n8 hush
07_n9 wind
07_n11 air
07_n12 wind
07_n26 hush
08_n1 wind
08_n3 air
08_n7 hush
"""
@lru_cache(None)
def room(key):
    if key == 'hush':
        return .42*room('air')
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
                    x = audio.loop(room(key), round(min(end-t+.2, 14)*SR))
                    put(m.beds, t, ROOM*audio.fade(x, .4), 'bed '+key)
    windows = [(at('c'+key),at('c'+key,'$')) for key in
               '04_n7 06_n11 07_n3 07_n14 07_d1 07_n23 08_n7 08_n10'.split()]
    windows += [(at('c06_p3','he')-.77,at('c06_p3','he')),
                (at('c07_n18','hand')-.69,at('c07_c5')),
                (at('c07_c5','stop')-.42,at('c07_n19')+1.05),
                (at('c06_n5')+8,at('c06_n6')),
                (at('c08_n8'),at('c08_n10'))]
    for left,right in windows:
        i,j = round((left-offset)*SR),round((right-offset)*SR)
        lo,hi = max(0,i-SR//8),min(len(m.voice),j+SR//8)
        if lo < hi:
            k = np.arange(lo,hi)
            m.beds[lo:hi] *= (np.maximum(0,np.maximum(i-k,k-j))*8/SR)[:,None]
    for t, p, box, pan, length, level in notes():
        if offset-3 < t < stop:
            x = tone(p, box, round(length, 2))*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.beds, t, TUNE*level*x, 'tune '+str(p))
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


_original = getattr(audio.Mix.write, '_dy_original', audio.Mix.write)


def write(m, key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m, key)


if __name__ != '__main__' and F.dir == HERE:
    write._dy_original = _original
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
    for t, name, _ in spots():
        if name.startswith('snap') or name in ('boom', 'brick', 'chain', 'clock'):
            if first <= t < last:
                i = round((t-first)*SR)
                span = m.voice[i:i+len(source(name))]
                if db(span) > -50:
                    raise ValueError(f'Check voice tail under {name} at {t:.3f}, {db(span)} dB')
    for r in rows:
        if first <= r['t0'] and r['t1'] <= last:
            s = slice(round((r['t0']-first)*SR), round((r['t1']-first)*SR))
            v, o = db(m.voice[s][on[s]]), db((m.beds[s]+m.foley[s])[on[s]])
            if v-o < 15:
                print('  close to the voice:', r['id'], v, o)
    for a, b in holds():
        if first < b and a < last:
            a, b = max(first, a), min(last, b)
            s = slice(round((a-first)*SR), round((b-first)*SR))
            assert not m.beds[s].any() and not m.foley[s].any()
            print(f'  silence {a:.2f}-{b:.2f} ({b-a:.2f} s) foley {db(m.foley[s])} bed {db(m.beds[s])}')
    return [(float(np.sum(np.square(x[on], dtype='f8')))/(x.ndim*max(1, on.sum())), int(on.sum())) for x in (m.voice, m.beds, m.foley)]


if __name__ == '__main__':
    events = list(spots())
    assert 260 <= len(events) <= 340
    snaps = sorted((t, t+len(source(n))/SR) for t,n,_ in events if n.startswith('snap'))
    assert len(snaps) == 31
    words = [w for seq in lines().values() for w in seq]
    for start, stop in snaps:
        assert not any(a < stop and b > start for a,b,_ in words), start
    assert snaps[1][1] < at('c08_n9') and snaps[2][0] > at('c08_n9','$')
    assert snaps[-1][1] < at('c08_n10')
    if sys.argv[1:] == ['contacts']:
        for start, name, pan in sorted(events):
            line = max((k for k in lines() if at(k) <= start), key=at)
            print(f'{line} +{start-at(line):.3f}  {start:.3f}  {name}')
    elif len(sys.argv) > 2:       # 45 s parts, so memory stays small
        first, last = float(sys.argv[1]), min(float(sys.argv[2]), finish())
        parts = [check(a, min(a+45, last)) for a in np.arange(first, last, 45)]
        n = sum(p[0][1] for p in parts)
        print('all: voice/bed/foley', [round(float(10*np.log10(sum(p[k][0]*p[k][1] for p in parts)/n+1e-12)), 1) for k in range(3)])
    else:
        print('foley', len(events), 'notes', len(list(notes())), 'silences', len(holds()), 'end', finish())

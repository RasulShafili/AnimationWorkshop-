"""Enemy King. Word-locked mix and numerical preview. See SOUND.md."""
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
    key, speed, cut, length, level = FX[name]
    raw = audio.recording(key, int(name == "roll"))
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


VOICE, ROOM, TUNE, FOLEY = .95, 1.56, .85, .94

# Shared recording, speed %, low pass Hz, tail limit, level.
FX = {
 'coat': ('cloth_move',80,3100,.71,.72),
 'step': ('step_floor_one',105,2400,.36,.91),
 'toe': ('step_floor_one',122,1800,.29,.66),
 'boot': ('step_floor_one',69,1300,.56,1.36),
 'floor': ('door_creak',80,1200,.56,.34),
 'bend': ('door_creak',119,1950,.69,.93),
 'wood': ('bamboo_knock',88,3300,.19,1.05),
 'case': ('plate_set',84,3300,.46,.85),
 'bowl': ('plate_set',109,3100,.58,.85),
 'paper': ('paper_rustle',97,3800,.75,.82),
 'chair': ('sit_down',97,1800,.73,.91),
 'door': ('door_close_wood',88,2200,.72,1.05),
 'knock': ('door_knock',86,2300,.24,1.03),
 'gate': ('gate_metal_creak',95,1800,1.1,.78),
 'hinge': ('door_creak',84,1600,.95,.68),
 'motor': ('engine_run',77,600,2,.68),
 'keys': ('keys_jingle',89,3200,.58,.66),
 'catch': ('hand_catch',90,2800,.4,.96),
 'swing': ('whoosh_low',64,720,1.94,1.28),
 'gear': ('metal_creak',89,1550,.85,.58),
 'chain': ('metal_creak',58,1250,.75,1.31),
 'fold': ('wood_rattle',74,2300,.58,1.04),
 'lace': ('cloth_move',126,3600,.36,1.06),
 'tug': ('cloth_move',94,2800,.49,.94),
 'pull': ('cloth_move',78,2300,.64,1.12),
 'hat': ('bamboo_knock',72,1900,.31,1.15),
 'post': ('ice_crack',59,1200,.55,.87),
 'split': ('ice_crack',73,1600,.38,.78),
 'base': ('wood_rattle',53,790,.53,.82),
 'roll': ('ball_roll',64,1500,2.36,.84),
 'drop': ('water_plop',83,1400,.42,.92),
 'mud': ('water_plop',58,800,.54,.85),
 'wet': ('splash_small',82,1400,1.12,.92),
 'slap': ('hit_soft',70,900,.31,1.1),
 'button': ('wood_rattle',137,2300,.2,.62),
}

# Offset from first aligned word, or from a named word with "+".
CONTACTS = """
01_n1 boot:.23,1.46,2.71 coat:3.94 step:6.22,6.54,6.92,7.65
01_n2 toe:.66 hat:slipped+.38 boot:5.67,7.12
01_n3 coat:1.86,4.14
01_n4 coat:.18 boot:1.64
01_n5 fold:.18 case:if+2.39
01_n6 coat:1.19 tug:4.53
01_n7 catch:if+.70 coat:if+.88 step:6.29,6.91,7.58
01_n8 post:6.45 split:7.12,7.65 base:8.2 tug:10.38
02_n2 gate:.12 toe:3.27,3.55 catch:4.11 tug:4.31 coat:7.1,9.45 hat:14.21
02_n3 toe:.48 wet:2.24 case:4.22 coat:5.08 keys:7.36
02_n4 coat:.56 wood:6.14 paper:7.44
02_n5 coat:.46
02_n6 case:.77 bowl:1.69,2.62 chair:4.64
02_n7 coat:.53 pull:6.38 toe:6.83
02_n8 chair:.62 floor:1.08 coat:4.79 hinge:7.02
03_n1 coat:3.62,5.34 boot:7.41
03_n2 toe:.44,2.21,3.93 boot:1.24,3.12,4.87
03_n3 floor:.41 wet:3.19 swing:4.16
03_n5 boot:.46,1.93,3.27 case:5.09 door:8.61 wood:11.43
03_n6 paper:.81,1.99 bowl:4.11 coat:6.49 slap:7.38,8.25,9.03
03_n7 bend:1.22 chair:2.94 coat:3.53
03_n8 bowl:1.64
03_n9 coat:1.22,3.71 lace:8.55 pull:11.78
04_n1 step:.37,1.08,1.76 toe:4.02 keys:7.22
04_n3 bend:.25
04_n4 coat:.32 chair:they+.51 keys:own+.34 floor:boat+.12
04_n5 boot:4.48 coat:5.82
04_n6 swing:1.25 coat:2.31
05_n1 bend:.65 pull:1.19 coat:6.96 chair:7.64
05_n2 step:.32,.94 bowl:4.54
05_n3 hinge:1.73 wood:3.54 coat:5.21 hat:7.73 tug:11.61
05_n5 coat:1.16 bowl:2.79 catch:shoulder+.42 coat:they+.17
05_n6 pull:.64 floor:2.13 step:3.48 case:5.79 boot:7.11
05_n9 coat:3.47 tug:4.86
06_n1 toe:3.03,3.34,3.68 door:5.21 coat:6.67
06_n2 toe:.98 hat:2.63 wood:4.31 step:5.04 fold:7.86,9.17,10.64,12.31
06_n4 gate:.73 pull:2.57 step:3.25,4.16 floor:8.18 boot:15.91
06_n5 coat:.87 tug:3.21
06_n6 lace:.74,1.65,2.77
06_n7 split:5.11 base:5.2
06_n8 knock:2.62,2.96 door:4.91 chair:7.27
07_n1 motor:3.31,5.23,7.13 floor:10.72
07_n2 toe:5.17
07_n3 coat:.19 hat:1.36 coat:1.94
07_n4 motor:.19,2.09
07_n5 step:.11,.46,.73 coat:3.27 catch:7.47 bend:10.87 base:11.38 gear:11.72 wet:12.61
07_n6 floor:2.51 bend:6.17
07_n7 hat:helmet+.84 gear:2.21 base:5.11 bowl:6.13
07_n8 step:4.94 split:5.91 base:6.01 wet:6.26 catch:7.99 pull:8.25
07_n9 coat:.33,1.22 tug:2.37 catch:3.74
07_n10 coat:.33 chair:1.29 case:off+.85 roll:off+.94 drop:drops+.46
07_n11 tug:.67 bend:1.53 wet:3.02 floor:5.34
07_n12 chair:.54 catch:1.77 coat:3.09,4.27 paper:5.62 floor:8.68
07_n13 coat:.67 bend:4.93
07_n14 tug:.44,1.25,2.11,3.02 swing:5.42 catch:8.71
07_n16 post:.76 base:.84 wet:2.10 chain:6.25 pull:6.07
07_m1 catch:.11
07_n17 coat:.75,2.28 hat:4.55 floor:7.38
07_n18 bend:1.31 button:1.47,2.39 chair:3.27 case:5.08
07_n22 tug:1.66,5.48 pull:8.47
07_n23 pull:.59 wet:1.47 mud:you+.04,king+.04,ruby+.04,baker+.04,teacher+.04,town+.04 fold:10.62 gear:11.15
07_n25 coat:.84 boot:2.12
07_n26 coat:1.56 lace:3.11 tug:3.82 pull:4.65
08_n1 coat:.82 floor:4.89 knock:8.68,9.1 hinge:11.65
08_n2 toe:2.03,2.36,2.69
08_n3 step:.81,1.41,2.01 catch:3.04
08_n4 bend:1.3 chair:5.42 coat:7.64 catch:8.49
08_n5 bend:1.13 wood:3.14 bowl:5.62 paper:7.39
08_n6 gear:.42 base:1.37 case:7.83 chair:6.89 bowl:8.54,9.28
08_n7 toe:.72
08_n8 coat:.34
08_n9 tug:.34 toe:2.49,2.88,3.25,3.59,3.94
"""

# Each pull starts a note. The everyday attempt stops at two.
def knots():
    yield '01_n3', [at('c01_n3','hes')+d for d in (.36,.92,1.59)]
    yield '02_n7', [at('c02_n7','tie')+.54,at('c02_n7','laces')+1.28]
    yield '05_n4', [at('c05_n4',w)+d for w,d in [('know',.03),('knot',.33),('foot',.02)]]
    for k in ['06_k2','07_n15','08_b1']:
        yield k, [at('c'+k,w)+d for w,d in zip(('over','under','once'),(.12,.14,.21))]


def spots():
    for row in CONTACTS.strip().splitlines():
        k, *events = row.split()
        for event in events:
            name, times = event.split(':')
            for j, anchor in enumerate(times.split(',')):
                word, _, delay = anchor.rpartition('+')
                t = at('c'+k,word)+float(delay)
                yield t,name,(-.14 if j%2 else .12)
                if name == 'boot' and k != '07_n25':
                    yield t+.081,'floor',-.12
    for _, times in knots():
        for t,name in zip(times,('lace','tug','pull')):
            yield t,name,0
    for i,d in enumerate((.68,2.03,2.45,2.86,3.28,4.11,4.53,4.94)):
        t = at('c07_n4','first')+d
        pan = -.42+.12*i
        yield t,'post' if i%2==0 else 'split',pan
        yield t+.054,'base',pan


def holds():
    ids = list(lines())
    for k in '01_n4 02_b2 04_r4 05_m3 05_n10 06_k4 07_b1 07_n10 07_n16 07_n25 07_n26'.split():
        key = 'c'+k
        yield at(key,'$'), at(ids[ids.index(key)+1])


# Original piano phrases. A descending third and an upward fourth return in the lace.
SCORE = (
 ('02_n1', (50,57,64,62,69,66)), ('02_n6',(55,62,71,69,64)),
 ('03_n2',(52,59,66,67,71,69)), ('03_n7',(50,57,66,64,62)),
 ('03_n9',(47,54,62,61,57)), ('04_n4',(52,59,67,66,62)),
 ('05_n1',(47,54,61,62,57)), ('05_n5',(55,62,71,66,69)),
 ('05_n9',(50,57,64,62)), ('06_n4',(52,59,66,64,62,59)),
 ('06_n6',(47,54,62,61)), ('07_n12',(52,59,67,69,64)),
 ('07_n19',(47,54,62,64,66)), ('07_n26',(55,62,69,71)),
 ('08_n1',(50,57,66,69,71,74)), ('08_n2',(55,62,71,69,66,62)),
)


def notes():
    for _, times in knots():
        for t,p in zip(times,(71,67,72)):
            yield t,p,True,0,1.53,.86
    for k, phrase in SCORE:
        for j,(d,p) in enumerate(zip((.31,.98,1.41,2.36,3.64,4.48),phrase)):
            yield at('c'+k)+d,p,False,(-.12 if j<2 else .09),2.5,(.55 if j<2 else .78)


ROOMS = """
01_n1 river
02_n6 air
03_n1 river
03_n7 air
03_n9 river
04_n3 air
04_n4 river
04_n4:they air
04_n4:gave river
04_n4:he air
04_r3 river
05_n1 air
05_n5:then river
05_b2 air
06_n1 river
06_n1:tell air
06_n4 river
07_n1 storm
07_n25 river
08_n4 air
08_n5 river
08_n6:house air
08_n7 river
"""
@lru_cache(None)
def room(key):
    if key == 'air':
        # Filmkit roomtone, using a running mean for the DC block.
        x = np.cumsum(np.random.default_rng(7).standard_normal(14*SR))
        sums = np.cumsum(np.pad(x,(2205,2205),mode='edge'))
        x = wide(x-(sums[4410:]-sums[:-4410])/4410)
    else:
        x = low(audio.recording('bed_stream',ambient=True),520 if key=='river' else 820)
    return .028*np.tanh(x*((.006 if key=='air' else .005)/.028/audio.rms(x)))


def design(m, offset=0.):
    m.voice *= VOICE
    stop = offset+len(m.voice)/SR

    def put(bus, t, x, label):
        m.add(bus, t-offset, x)
        if offset <= t < stop:
            m.cues.append((round(t, 4), label))

    places = [(at(*('c'+k).split(":")), names) for k, *names in (r.split() for r in ROOMS.strip().splitlines())]
    places[0] = (0., places[0][1])
    places.append((finish(), []))
    for (start, names), (end, _) in zip(places, places[1:]):
        for key in names:
            for t in np.arange(start, end, 13.5):
                if t < stop and t+14 > offset:
                    x = audio.loop(room(key), round(min(end-t+.2, 14)*SR))
                    put(m.beds, t, ROOM*audio.fade(x, .4), 'bed '+key)
    for t, p, box, pan, length, level in notes():
        if offset-3 < t < stop:
            x = tone(p, box, round(length, 2))*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.beds, t, TUNE*level*x, 'tune '+str(p))
    for t, name, pan in spots():
        if offset-10 < t < stop:
            x = source(name)*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.foley, t, FOLEY*x, name)
    # The crown disappears before the narrator finishes the verdict.
    quiet = [(at("c07_n10","drops")+.92,at("c07_n11"))]
    for left, right in list(holds())+quiet:
        i, j = round((left-offset)*SR), round((right-offset)*SR)
        n = round(.055*SR)
        lo, hi = max(0, i-n), min(len(m.voice), j+n)
        if hi > lo:
            k = np.arange(lo, hi)
            gain = np.maximum(0, np.maximum(i-k, k-j))/n
            gain[k >= j] = np.minimum(1, (k[k >= j]-j)/(SR*.0005))      # the first sound after a silence keeps its edge
            for bus in (m.foley, m.beds):
                bus[lo:hi] *= gain[:, None].astype('f')


_original = getattr(audio.Mix.write, '_ek_original', audio.Mix.write)


def write(m, key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m, key)


if __name__ != '__main__' and F.dir == HERE:
    write._ek_original = _original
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
    assert abs(m.voice).max() <= .89, "Filmkit would reduce global VO gain"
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
        if first < b and a < last:
            if first <= a and b <= last:
                silent = m.voice[round((a-first)*SR):round((b-first)*SR)] == 0
                edges = np.flatnonzero(np.diff(np.r_[False, silent, False]))
                assert len(edges) and max(edges[1::2]-edges[::2]) > .15*SR
            a, b = max(first, a), min(last, b)
            s = slice(round((a-first)*SR), round((b-first)*SR))
            assert not m.beds[s].any() and not m.foley[s].any()
            print(f'  silence {a:.2f}-{b:.2f} ({b-a:.2f} s) foley {db(m.foley[s])} bed {db(m.beds[s])}')
    return [(float(np.sum(np.square(x[on], dtype='f8')))/(x.ndim*max(1, on.sum())), int(on.sum())) for x in (m.voice, m.beds, m.foley)]


if __name__ == '__main__':
    events = list(spots())
    assert 260 <= len(events) <= 340
    assert all(0 <= t < finish() and name in FX for t,name,_ in events)
    assert not any(a <= t < b for a,b in holds() for t,_,_ in events)
    assert [len(ts) for _,ts in knots()] == [3,2,3,3,3,3]
    assert all(t in {n[0] for n in notes()} for _,ts in knots() for t in ts)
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
        print('foley', len(events), 'notes', len(list(notes())), 'silences', len(list(holds())), 'end', finish())

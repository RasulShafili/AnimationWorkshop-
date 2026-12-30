"""Little Kettle's sound. One triangle, one door groan, one tune that the band finds in chapter 6."""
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
    same = ('ting', 'ding') if word == 'ting' else (word,)
    hits = [a for a, b, w in seq if re.sub('[^a-z0-9]', '', w.lower()) in same]
    if len(hits) <= index:
        raise ValueError((key, word, seq))
    return hits[index]


# word:sound, digits select a repeated word. Everything sits on the word that is spoken.
CONTACTS = """
01_n1 holding:creak one:strain everybodys:camera filming:camera
01_n2 cant:rub crane:metal right:engine tree:leaf hand:cuff hello:horn
01_n3 strong:shoe trying:shoe door:groan five:shoe minutes:cuff
01_n4 lunch:plate million:camera truck:plate dinner:page sign:iron home:tap
01_n5 cable:snap break:slam hanging:creak valley:wind shout:cheer
02_n1 morning:birds towns:feet front:shoe right:cuff truth:breath
02_b1 really:rub crane:camera
02_y1 strong:chain modest:chain
02_n2 love:clap more:cheer
02_n3 inside:sole pull:tap push:groan door:wood falls:groan hall:slam@.05
02_n4 screams:scream omar:rub door:creak screwdriver:screw trying:screw fix:latch
02_o1 anything:cuff walk:wood
02_n5 lift:strain bag:wool cat:cat band:hall triangle:TING choose:box lightest:rub
02_n6 one:page note:TING time:cuff
02_n7 louder:tap pizza:box ask:rub week:page
03_n1 pizza:plate front:shoe bus:brake steals:skid brings:roll cleaned:rub
03_n2 ahead:ladder lean:cuff lamp:creak lies:beam down:slam looking:camera ladder:ladder eating:plate
03_n3 strongest:giant country:giant sits:creak elbow:slam
03_n4 slept:clock look:rub yawn:breath
03_n5 calm:rub sweat:drip oven:plate home:feet
03_n6 boy:sole follows:sole2 names:tap towel:wool cape:rub
03_n7 big:flag kettle2:flag valley:wind tug:rope lost:splash years:page
03_n8 year:flag fifty:giant biggest:giant ones:giant
03_n9 kettle:flag you:shoe
04_n1 bridge:river team:rope river:splash pick:rope hard:strain fifty:breath pull:strain lives:strain
04_n2 nose:rub itches:sniff let:cuff go:rope
04_n3 fifty:cheer land:splash@.4 river:drip
04_n4 crying:breath kisses:pop rope:rope idea:chain
04_y1 pay:page crane:page
04_n5 sell:metal crane2:engine stuck:creak money:page balloon:air big:rubber muscles:rubber looks:rubber
04_n6 hung:rope thank:rub
04_n7 turns:page four:page shouts:wind pip:tap edge:creak towel:flag
04_n8 scared:wind spreads:wool jumps:swish
04_n9 run:feet hold:cuff straight:swish paper:rip
04_n10 leaves:leafpile pile:leaf finished:tap
04_n11 sits:leaf laughing:giggle again:leaf
04_n12 shaking:rub minute:breath
05_n1 get:sole stage:wood balloon:rubber tell:cuff crane:camera door:farslam@.55 nose:sniff
05_n2 take:drag chair:drag lift:strain knees:strain
05_y1 look:chain gently:tapsoft
05_n4 clap:applause minutes:applause alone:breath
05_n5 ladder:ladder making:screw lamp:screw falls:screw
05_n6 screwdriver:box evenings:breath tired:breath
05_n7 goes:sole home:ladder lamp:tapsoft
05_n8 talk:creak gone:farladder sister:bench talking:zip
06_n1 towns:feet party:cheer square:clap sit:creak triangle:rub
06_n2 terrible:tap
06_n3 job:cuff
06_n4 tuba:page
06_n5 looks:cuff rosie:rub cable:creak hear:rub waves:cuff
06_n6 wave:cuff smiles:rub
06_n7 crack:crack@.45
07_n1 wheel:creak breaks:slam drops:swish floor:swish floors:swish rescue:snap catches:strain swinging:wind nothing:creak
07_n2 holding:drag running:chain square:drag loop:chain loop2:chain snake:drag home:chain
07_n3 exactly:wind crane:wind
07_n4 turns:feet looks:breath valley:wind shout:farcheer
07_n5 run:feet grab:box hands:cuff pulls:swish belly:drag duster:leaf
07_y1 letting:chain tired:chain
07_b1 no:drag hold:strain
07_n6 crying:breath mayor:chain
07_n7 moves:drag jumps:cuff ladder:slam grabs:box behind:strain
07_n8 mayor:box band:box lund:tap rake:tap ties:rope war:rope room:feet hundred:feet pull:strain
07_n9 slips:drag now:strain later:strain drums:shoe tubas:strain
07_n10 know:rub
07_n11 let:cuff rope:rope take:feet microphone:mic triangle:rub door:tapsoft
07_b3 pull:groan
07_n12 ting:TING hundred:strain same:shoe cable:chain stops:latch
07_n13 ting:TING step:march back:rope ting2:TING more:march big:giant behind:strain forty:feet kettle:flag pulling:strain same:march way:march
07_n14 ting:TING cabin:creak fog:wind ting2:TING towel:flag ting3:TING face:rub
07_n15 step:creak rope:strain thread:fibre another:fibre breathing:breath time:breath
07_n16 ting:TING
08_n1 thirty:latch climb:feet last:sole looks2:wind stairs:sole2
08_n2 hugs:wool back:strain ting:TING
08_n3 buys:engine crane:horn whole:clap
08_n4 tug:rope kettle:flag everybodys:strain rope:strain lose:splash@.4 best:giggle
08_n5 carry:ladder ladder:wood takes:ladder both:sole
08_n6 sign:iron home:wool weakest:clap letters:tapsoft
08_n7 pull:tapsoft push:groan
08_n8 call:latch own:softopen
"""


def spots():
    for row in CONTACTS.strip().splitlines():
        key, *events = row.split()
        for token in events:
            token, _, late = token.partition('@')      # sound@.4 = .4 s after the word
            word, name = token.split(':')
            m = re.match(r'(.*?)(\d?)$', word)
            word, index = m.group(1), int(m.group(2) or 1)-1
            pan = {'01': .05, '07': .12}.get(key[:2], 0)*(-1)**len(word)
            yield at('c'+key, word, index)+float(late or 0), name, pan
    # three even hits in the school band's saddest minute
    for i in range(3):
        yield at('c06_n3', 'ting', i), 'TING', 0


# library file, playback percent, low-pass Hz, seconds, relative RMS
FX = {
    'creak': ('metal_creak', 74, 1500, .9, .8), 'strain': ('door_creak', 56, 900, 1.0, .8), 'camera': ('camera_shutter', 97, 3100, .4, .72),
    'rub': ('cloth_move', 95, 1900, .42, .66), 'cuff': ('cloth_move', 126, 3700, .33, .78), 'wool': ('cloth_move', 80, 2400, .55, .74),
    'metal': ('click_metal', 60, 2800, .36, .8), 'engine': ('bed_engine', 92, 900, 1.5, .72), 'leaf': ('paper_rustle', 118, 3300, .5, .7),
    'horn': ('truck_horn', 118, 1700, .75, .62), 'shoe': ('broom_sweep', 140, 2600, .36, .84), 'plate': ('plate_set', 90, 2900, .42, .66),
    'page': ('paper_page', 108, 3500, .5, .78), 'iron': ('slam_heavy', 78, 900, .7, 1.1), 'tap': ('bamboo_knock', 112, 3000, .22, .78),
    'tapsoft': ('bamboo_knock', 90, 1700, .2, .5), 'snap': ('metal_creak', 170, 3400, .5, 1.15), 'slam': ('slam_heavy', 68, 850, 1.2, 1.45),
    'farslam': ('slam_heavy', 60, 380, .9, .7), 'wind': ('wind_gust', 80, 1200, 1.6, .7), 'cheer': ('crowd_cheer', 98, 1900, 1.2, .32),
    'farcheer': ('crowd_scream', 88, 900, 1.3, .30), 'birds': ('bed_birds', 100, 4200, 1.6, .42), 'feet': ('step_floor_run', 97, 1900, 1.2, .9),
    'chain': ('keys_jingle', 74, 3000, .5, .68), 'clap': ('applause_small', 98, 2100, 1.4, .34), 'sole': ('step_floor_one', 98, 2700, .38, 1.15),
    'low': ('rumble_low', 80, 360, 1.3, .9), 'scream': ('crowd_gasp', 105, 2300, .9, .42), 'screw': ('click_metal', 128, 3300, .2, .7),
    'latch': ('click_metal', 84, 3500, .24, .84), 'wood': ('door_knock', 72, 1350, .45, 1.), 'cat': ('cat_meow', 104, 3000, .7, .5),
    'hall': ('room_hall', 100, 1700, 1.4, .4), 'box': ('hand_catch', 80, 2200, .37, 1.), 'brake': ('steam_hiss', 88, 2300, .7, .5),
    'skid': ('car_skid', 128, 2500, .55, .55), 'roll': ('bike_bell', 98, 3600, .6, .45), 'ladder': ('wood_rattle', 92, 2200, .6, .85),
    'farladder': ('wood_rattle', 84, 900, .6, .5), 'beam': ('door_creak', 40, 740, 1.6, 1.05), 'giant': ('step_giant', 100, 700, .8, 1.1),
    'clock': ('bell_ring', 56, 1600, 1.1, .55), 'breath': ('gasp_one', 95, 1600, .47, .44), 'drip': ('water_plop', 118, 2400, .3, .5),
    'flag': ('cloth_move', 60, 2300, .8, .8), 'rope': ('broom_sweep', 74, 1900, .7, .86), 'splash': ('splash_big', 92, 2400, 1.5, .85),
    'river': ('bed_stream', 100, 1700, 1.6, .5), 'sniff': ('gasp_one', 150, 3000, .3, .5), 'pop': ('pop_soft', 100, 2600, .25, .5),
    'air': ('air_pump', 100, 2300, .8, .62), 'rubber': ('squelch', 62, 1500, .6, .5), 'swish': ('whoosh_air', 86, 2100, .6, .85),
    'rip': ('paper_rip', 96, 3600, .6, 1.05), 'leafpile': ('paper_rustle', 58, 1900, 1.2, 1.15), 'giggle': ('crowd_laugh', 122, 2500, .9, .30),
    'drag': ('broom_sweep', 58, 1500, .9, .95), 'applause': ('applause_big', 98, 1900, 1.6, .38), 'bench': ('sit_down', 96, 1800, .5, .7),
    'zip': ('paper_rip', 190, 3600, .4, .5), 'crack': ('ice_crack', 96, 3600, .8, 1.15), 'mic': ('hit_soft', 84, 980, .29, .74),
    'fibre': ('paper_rip', 160, 3200, .22, 1.), 'groan': ('door_creak', 88, 1500, 1.15, 1.),
}


@lru_cache(None)
def triangle():
    """Bright and short, always the same."""
    t = np.arange(round(SR*1.5), dtype='f')/SR
    x = sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t/d) for i, (f, a, d) in enumerate(
        ((1760, .34, .55), (3990, .30, .38), (5270, .24, .30), (6840, .15, .21), (8900, .07, .12))))
    x += .12*np.random.default_rng(4).standard_normal(len(t))*np.exp(-t/.004)
    x = np.column_stack((x, x)).astype('f')
    x[:48] *= np.linspace(0, 1, 48)[:, None]
    x[-2400:] *= np.linspace(1, 0, 2400)[:, None]
    return .055*x/abs(x).max()


@lru_cache(None)
def source(name):
    if name == 'TING':
        return triangle()
    layers = {
        'march': [('shoe', 0, 1), ('sole', .07, 1)],
        'sole2': [('sole', 0, 1), ('sole', .42, .8)],
        'softopen': [('latch', 0, .8), ('wood', .10, .5)],
    }
    if name in layers:
        parts = [(round(t*SR), source(k)*g) for k, t, g in layers[name]]
        x = np.zeros((max(i+len(y) for i, y in parts), 2), 'f')
        for i, y in parts:
            x[i:i+len(y)] += y
        return x
    key, speed, cut, length, level = FX[name]
    raw = audio.recording(key)
    onset = np.flatnonzero(abs(raw).max(axis=1) >= abs(raw).max()*.045)[0]
    x = resample_poly(raw[onset:onset+round(SR*length*2.2)], 100, speed, axis=0)[:round(SR*length)]
    x = sosfilt(butter(2, cut, fs=SR, output='sos'), x, axis=0).astype('f')
    audio.fade(x, .005)
    n = min(len(x), round(SR*.075))
    x[-n:] *= np.linspace(1, 0, n)[:, None]
    return x*min(.019*level/audio.rms(x), .135/abs(x).max())


# ---- the tune: C major, eight even notes; the triangle's beat carries two of them
THEME = (67, 64, 65, 69, 67, 72, 71, 72)


def tone(pitch, box=False, pan=0, length=2.6):
    t = np.arange(round(SR*min(length, 2.6)), dtype='f')/SR
    p = 2*np.pi*440*2**((pitch-69)/12)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(np.column_stack((x*np.sqrt(1-pan), x*np.sqrt(1+pan))).astype('f'), .025)


@lru_cache(None)
def brass(pitch, length=.42, dark=False):
    t = np.arange(round(SR*length), dtype='f')/SR
    f = 440*2**((pitch-69)/12)
    p = 2*np.pi*f*t+.05*np.sin(2*np.pi*5.3*t)
    n = 5 if dark else 7
    x = sum(np.sin(k*p)/k**(1.7 if dark else 1.15) for k in range(1, n))
    e = np.minimum(1, t/.035)*np.minimum(1, (length-t)/.09)*(1-.25*t/length)
    x = sosfilt(butter(2, 700 if dark else 1900, fs=SR, output='sos'), x*e).astype('f')
    return .030*np.column_stack((x, x))/abs(x).max()


@lru_cache(None)
def drum():
    t = np.arange(round(SR*.16), dtype='f')/SR
    x = np.sin(2*np.pi*(150+60*np.exp(-t/.02))*t)*np.exp(-t/.045)
    x += .22*np.random.default_rng(2).standard_normal(len(t))*np.exp(-t/.03)
    x = sosfilt(butter(2, 1800, fs=SR, output='sos'), x).astype('f')
    return .034*np.column_stack((x, x))/abs(x).max()


def far(x, cut):
    return sosfilt(butter(2, cut, fs=SR, output='sos'), x, axis=0).astype('f')


def band():
    """(time, sound, label): everybody wrong, then one after another right."""
    beat = .98
    zero = at('c06_n3', 'ting')
    a, z = at('c06_n1', 'bands'), at('c06_n7', 'crack')
    join = {'drum': at('c06_n4', 'drum'), 'trumpet': at('c06_n4', 'trumpets'), 'tuba': at('c06_n4', 'tuba')}
    away = at('c06_n5', 'only')
    back = at('c06_n6')
    quiet = lambda t: .55 if away <= t < back else 1

    def shade(t, x):
        return far(x, 1100)*.7 if away <= t < back else x
    first = zero-beat*np.floor((zero-a)/beat)
    for t in np.arange(a, join['drum'], beat/2.7):          # too fast
        yield t, drum()*.8, 'drum early'
    for i, t in enumerate(np.arange(first, join['trumpet'], beat)):      # too late
        yield t+.42, brass(THEME[(2*i) % 8], .5), 'trumpet late'
        if i % 2:
            yield t+.57, brass(THEME[(2*i) % 8]-5, .4)*.7, 'trumpet later'
    for i, t in enumerate(np.arange(a+.3, join['tuba'], beat*1.31)):     # another song
        yield t, brass((43, 46, 42, 49, 45)[i % 5], .55, True), 'tuba lost'
    n = lambda t: int(round((t-zero)/(beat/2)))
    for t in np.arange(zero+beat*np.ceil((join['drum']-zero)/beat), z-.1, beat/2):
        yield t, shade(t, drum()*(1 if n(t) % 2 == 0 else .55)), 'drum in time'
    for t in np.arange(zero+beat*np.ceil((join['trumpet']-zero)/beat), z-.1, beat/2):
        yield t, shade(t, brass(THEME[n(t) % 8], .40)), 'trumpet in time'
    for t in np.arange(zero+beat*np.ceil((join['tuba']-zero)/beat), z-.1, beat):
        yield t, shade(t, brass((48, 41, 48, 43)[(n(t)//2) % 4], .6, True)), 'tuba in time'


# line, word, notes, seconds a note, style: small quiet phrases, never under the sad silences
SCORE = """
c01_n4 lunch 8 .62 box
c02_n1 morning 6 .74 box
c02_n2 love 4 .60 box
c02_n7 pizza 5 .62 box
c03_n1 good 8 .58 box
c03_n2 omars 8 .58 box
c03_n5 sweat 5 .52 low
c03_n6 boy 8 .60 box
c03_n7 day 8 .50 march
c03_n8 year 8 .46 march
c04_n1 bridge 6 .52 march
c04_n4 forty 6 .74 warm
c04_n5 sell 6 .66 low
c04_n7 week 5 .90 low
c05_n4 never 5 1.05 low
c05_n7 home 4 1.05 low
c07_n12 cable 4 .98 low
c07_n13 for 8 .49 full
c07_n14 cabin 4 .60 warm
c08_n1 hurt 8 .74 warm
c08_n3 town 5 .60 box
c08_n4 year 8 .50 march
c08_n5 carry 8 .54 box
c08_n6 sign 6 .74 warm
c08_n8 who 8 .49 full
"""


def notes():
    for row in SCORE.strip().splitlines():
        key, word, count, gap, style = row.split()
        start, end, gap = at(key, word), at(key, '$')+(2.2 if key == 'c08_n8' else .25), float(gap)
        for i, p in enumerate(THEME[:int(count)]):
            t = start+i*gap
            length = min(2.4, end-t)
            if length < .22:
                break
            yield t, p-12*(style == 'low')+12*(style == 'box'), style in ('box', 'march'), (-1)**i*.13, length, 1. if style != 'box' else .8
            if style in ('warm', 'full', 'march') and i % 2 == 0:
                yield t, (48, 53, 48, 55)[i//2 % 4], False, 0, length, .5
            if style == 'full' and i % 2 == 0:
                yield t, (64, 60, 64, 62)[i//2 % 4], False, .08, length, .36


def balloon():
    """Three days of a very rude noise."""
    a, z = at('c08_n3', 'balloon'), at('c08_n3', '$')+.35
    t = np.arange(round(SR*(z-a)), dtype='f')/SR
    p = t/(z-a)
    f = 128-52*p+13*np.sin(2*np.pi*1.1*t)+9*np.sin(2*np.pi*3.7*t)
    ph = np.cumsum(f)/SR
    x = np.exp(-((ph % 1)-.12)**2/.006)-.2
    x *= .6+.4*np.sin(2*np.pi*np.cumsum(17+6*np.sin(2*np.pi*.7*t))/SR)
    x *= np.clip(np.sin(2*np.pi*.55*t+.8)*3+1.6, 0, 1)*(1-.45*p)
    x = sosfilt(butter(2, (170, 1500), btype='band', fs=SR, output='sos'), x).astype('f')
    x = np.column_stack((x, x))
    return a, audio.fade(.017*x/audio.rms(x), .05)


def holds():
    """real silence: only the voice"""
    out = [(a, b) for a, b in (
        (at('c01_n3', '$')+.1, at('c01_r1')),
        (at('c02_y1', '$'), at('c02_n2')),
        (at('c03_n8', '$')+.1, at('c03_n9', 'you')),
        (at('c04_n2', 'nose')-.35, at('c04_n2', 'nose')),
        (at('c04_n8', 'got'), at('c04_n8', 'jumps')),
        (at('c04_n12', 'one'), at('c05_n1')),
        (at('c05_n3')-.3, at('c05_y1')),
        (at('c05_o1'), at('c05_n6')),
        (at('c07_n6', 'once'), at('c07_n7', 'moves')),
        (at('c07_n16', 'ting')-.42, at('c07_n16', 'ting')),
        (at('c08_n7', '$')+.3, at('c08_b1')),
    )]
    return out


ROOMS = """
01_n1 bed_birds
01_n4 room_day bed_city
01_n5 bed_wind_soft
02_n1 bed_birds
02_n3 room_day
02_n5 room_hall
02_n7 room_day
03_n1 bed_city
03_n3 room_hall
03_n6 bed_birds
03_n7 bed_wind_soft
04_n1 bed_stream bed_wind_soft
04_n5 bed_city
04_n7 bed_wind_soft
05_n1 bed_crickets
05_n8 bed_crickets
06_n1 bed_crowd_out
06_n5 bed_wind_soft
06_n6 bed_wind_soft
07_n1 bed_wind_soft
07_n3 bed_wind_soft
08_n1 bed_birds
08_n4 bed_stream bed_crowd_out
08_n5 bed_birds
08_n7 bed_birds
"""


@lru_cache(None)
def room(key):
    x = audio.recording(key, ambient=True)
    gain = .001 if 'crowd' in key else .0045 if key in ('bed_stream', 'bed_birds', 'bed_crickets') else .0060
    return .042*np.tanh(x*(gain/.042/audio.rms(x)))


def design(m, offset=0):
    m.voice *= .953
    stop = offset+len(m.voice)/SR

    def put(bus, t, x, label):
        m.add(bus, t-offset, x)
        if offset <= t < stop:
            m.cues.append((round(t, 4), label))

    places = [(at('c'+k), names) for k, *names in (r.split() for r in ROOMS.strip().splitlines())]
    places.append((at('c08_n8', '$'), []))
    for (start, names), (end, _) in zip(places, places[1:]):
        for key in names:
            for t in np.arange(start, end, 13.6):
                if t < stop and t+14 > offset:
                    x = audio.loop(room(key), round(min(end-t, 14)*SR))
                    put(m.beds, t, .678*audio.fade(x, .4), 'bed '+key)
    for t, p, box, pan, length, level in notes():
        if offset-3 < t < stop:
            put(m.beds, t, .678*level*tone(p, box, pan, length), 'tune '+str(p))
    for t, x, label in band():
        if offset-3 < t < stop:
            put(m.beds, t, .62*x, label)
    t, x = balloon()
    if offset-12 < t < stop:
        put(m.foley, t, .702*x, 'balloon')
    for t, name, pan in spots():
        if offset-3 < t < stop:
            x = source(name)*np.sqrt(np.array([1-pan, 1+pan], dtype='f'))
            put(m.foley, t, .702*x, name)
    for left, right in holds():
        i, j = round((left-offset)*SR), round((right-offset)*SR)
        n = round(.055*SR)
        lo, hi = max(0, i-n), min(len(m.voice), j+n)
        if hi > lo:
            k = np.arange(lo, hi)
            gain = np.maximum(0, np.maximum(i-k, k-j))/n
            if right in (at('c07_n16', 'ting'), at('c04_n8', 'jumps')):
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

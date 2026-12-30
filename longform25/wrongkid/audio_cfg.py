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
    result = {}
    i = 0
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
    hits = [a for a,b,w in seq if re.sub('[^a-z0-9é]', '', w.lower()) == word]
    if len(hits) <= index:
        raise ValueError((key, word, seq))
    return hits[index]


# Each token is a real alignment anchor. Digits select repeated words.
CONTACTS = """
01_n1 birthday:air family:wool anvil:iron
01_n2 grandma:tap strong:wood
01_n3 four:clock grab:cuff pull:shoe crying:breath
01_r1 homework:paper
01_n5 picks:wood takes:page
01_n6 superpower:iron box:latch roof:beam down:snow cheese:paper sandwich:wool
02_n1 cape:rub knitted:tap ben:cuff
02_n2 stairs:sole tractor:wood train:creak
02_n3 dad:plate cake:air
02_n4 holds:cuff squeezes:shoe flat:tap
02_n5 front:creak door:wood
02_m1 stay:wind
02_n6 looks:cuff box:latch handles:keys list:paper
02_b1 here:metal
03_n1 leans:metal throws:swish@.6 snowball:snow town:snow
03_n2 eggs:page twelve:egg eggs2:egg survivors:egg egg:tap lives:wool
03_n3 write:pen door:page hug:wool page:page
03_n4 pulls:cuff plough:strain river:snow pushes:wood train:strain
03_n5 runs:sole run:sole box:latch
03_n6 rink:hall run:sole dive:slide slide:glide door:snow
03_r1 three:breath
03_n7 loves:cheer pizza:page photo:camera take:camera
03_n8 stairs:creak taking:metal off:rub frame:tap
04_n1 television:camera microphone:rub
04_h1 who:mic
04_n2 opens:breath
04_n3 again:latch
04_n4 school:hall
04_n5 holding:strain machine:creak coin:coin hungry:low
04_n6 laughs:laugh
04_b1 carry:rub
04_n7 floor:box walk:sole out:sole ten:sole twenty:sole thirty:sole
04_n8 step:sole falls:slam@.5 down:low
04_n9 under:strain hands:breath pick:rub again:creak
05_n1 walk:sole room:creak lifts:strain bed:wood sock:rub works:wool
05_n2 television:camera million:clap stage:cuff home:hall sofa:creak steve:plate
05_n3 car:creak pulls:strain
05_h1 maybe:mic
05_n5 laughs:laugh
05_n6 notebook:box egg:page door:pen train:page page:page
05_o1 fell:paper
05_b1 walking:creak
05_o2 far:tap
05_n7 steps:sole
05_n8 once:paper two:tap
06_n1 locks:metal door:wood box:latch stairs:creak photo:wool
06_n2 walked:sole edge:rub frame:paper
06_n3 lunch:metal years:tap sea:wind
06_n4 chair:creak retired:breath
06_g3 knew:wool
06_n5 photos:wood tractor:rub flour:wool dad:paper
06_b1 wheres:breath
06_n6 rink:hall town:cheer cheer:clap snowing:wind roof:beam
07_n1 clapping:clap plough:rub rosie:breath doors:creak
07_n2 come:snow door:wood steps:sole
07_n3 crack:egg egg:giant
07_n4 roof:beam down:low bends:beam rows:metal
07_n5 runs:sole puts:cuff hands:snow knows:breath
07_n6 running:feet running2:sole in:latch
07_n7 eighty:sole steps:sole sixty:sole forty:sole the:sole down:beam thirty:sole it:sole touches:rub thirty2:sole
07_n8 thirty:sole stands:beam up:low roof:snow
07_r1 ben:breath
07_n9 people:feet doors:wood holding:strain open:creak minutes:low stand:rub next:latch
07_r2 fall:wood
07_n10 piece:snow lands:slam@.3 legs:shoe open:latch
07_b2 cheese:paper
07_r3 cheese:box
07_n11 person:sole steve:plate disappear:beam mountain:low snow:snow roof:creak
07_n12 door:wind lets:beam down:wood
07_n13 ice2:glide home:slide
07_r4 three:breath
07_n14 throws:beam up:snow grab:cuff sleeve:rub run:sole running:sole fastest:shoe
07_n15 throw:box ice:shoe dive:slide slide:glide down:beam row:row row2:row row3:row
07_n16 shoot:swish door:snow
08_n1 nobody:hall glass:tap
08_n2 microphone:mic
08_n3 writes:pen train:air sandwiches:paper
08_n4 picks:strain train:metal
08_n5 list:pen longer:page draws:pen egg:tap
08_n6 stairs:sole last:sole frame:tap
08_n7 four:clock anvil:iron homework:paper
08_r2 here:shoe
08_n8 cape:cuff ben:wool
"""


def spots():
    for row in CONTACTS.strip().splitlines():
        key, *events = row.split()
        for token in events:
            token, _, late = token.partition('@')      # sound@.4 = .4 s after the word
            word, name = token.split(':')
            index = int(word[-1])-1 if word[-1].isdigit() else 0
            t = at('c'+key, word.rstrip('123'), index)
            pan = 0
            if name == 'sole' and key in ('04_n7','07_n7'):
                pan = {'walk':-.4,'out':-.2,'ten':0,'twenty':.2,'thirty':.4,
                       'eighty':.4,'steps':.31,'sixty':.2,'forty':0,'the':-.1,'it':-.3}.get(word,-.4)
                if key == '07_n7' and word == 'thirty':
                    pan = -.2
            yield t+float(late or 0), name, pan


# library folder, playback percent, low-pass Hz, seconds, relative RMS
FX = {
    'air': ('steam_hiss',80,2600,.68,.45),
    'wool': ('cloth_move',82,2500,.55,.74),
    'iron': ('slam_heavy',54,420,1.16,1.48),
    'tap': ('bamboo_knock',116,3200,.22,.78),
    'wood': ('door_knock',70,1350,.45,1),
    'rub': ('cloth_move',96,1800,.42,.67),
    'clock': ('bell_ring',55,1800,1.22,.69),
    'cuff': ('cloth_move',127,3900,.34,.79),
    'shoe': ('broom_sweep',132,2500,.39,.81),
    'breath': ('gasp_one',96,1600,.47,.43),
    'paper': ('paper_rustle',90,3100,.65,.68),
    'page': ('paper_page',110,3500,.49,.79),
    'latch': ('click_metal',85,3600,.24,.84),
    'beam': ('door_creak',39,730,1.74,1.11),
    'snow': ('step_snow_walk',61,1500,.88,.85),
    'sole': ('step_floor_one',96,2700,.38,1.19),
    'creak': ('door_creak',75,1400,.91,.78),
    'plate': ('plate_set',88,2900,.43,.65),
    'wind': ('wind_gust',82,1200,1.69,.72),
    'keys': ('keys_jingle',82,3300,.65,.7),
    'metal': ('click_metal',61,2900,.36,.76),
    'swish': ('whoosh_air',87,2100,.58,.85),
    'egg': ('egg_crack',100,4000,.47,.98),
    'shell': ('egg_crack',36,1300,1.3,.95),
    'pen': ('paper_rip',140,2800,.26,.55),
    'strain': ('metal_creak',56,950,1.17,.88),
    'hall': ('room_hall',100,1700,1.48,.42),
    'glide': ('broom_sweep',58,3400,1.47,.88),
    'cheer': ('crowd_cheer',98,1900,1.2,.32),
    'camera': ('camera_shutter',93,2900,.45,.73),
    'mic': ('hit_soft',84,980,.29,.74),
    'coin': ('coin_drop',92,3400,.72,.73),
    'low': ('rumble_low',78,350,1.48,.95),
    'laugh': ('crowd_laugh',100,2300,1.14,.39),
    'box': ('hand_catch',78,2200,.37,1.03),
    'slam': ('slam_heavy',72,940,1.19,1.48),
    'clap': ('applause_small',98,2100,1.5,.36),
    'feet': ('step_floor_run',98,1800,1.33,.87),
}


@lru_cache(None)
def source(name):
    layers = {
        'giant': [('egg',0,1),('shell',.04,1),('beam',.18,.77)],
        'slide': [('shoe',0,1),('shoe',.135,.91),('box',.23,.84)],
        'row': [('wood',0,.71),('low',.04,.51),('snow',.12,.57)],
    }
    if name in layers:
        parts = [(round(t*SR),source(k)*g) for k,t,g in layers[name]]
        x = np.zeros((max(i+len(y) for i,y in parts),2),'f')
        for i,y in parts:
            x[i:i+len(y)] += y
        return x
    key,speed,cut,length,level = FX[name]
    raw = audio.recording(key)
    onset = np.flatnonzero(abs(raw).max(axis=1) >= abs(raw).max()*.045)[0]
    x = resample_poly(raw[onset:],100,speed,axis=0)[:round(SR*length)]
    x = sosfilt(butter(2,cut,fs=SR,output='sos'),x,axis=0).astype('f')
    audio.fade(x,.005)
    n = min(len(x),round(SR*.075))
    x[-n:] *= np.linspace(1,0,n)[:,None]
    return x*min(.019*level/audio.rms(x),.135/abs(x).max())


THEME = (62,69,66,64,71,67,69,62)
RHYTHM = (0,.72,1.85,2.65,4.18,5.38,6.12,7.58)


def notes():
    for cue in F.cfg['audio']['score']:
        k, style = cue['first'], cue['style']
        start = at(k,cue['word'])
        end = at(cue['last'],'outside' if style == 'resolve' else '$')
        pitches = THEME[-3:] if style == 'resolve' else THEME
        for i,p in enumerate(pitches[:cue['count']]):
            t = start + RHYTHM[i]*cue['step']
            length = min(2.6,end-t)
            if length < .22:
                break
            yield t,p-12*(style=='low'),style=='box',(-1)**i*.13,length,1.
            if style in ('full','warm','resolve') and (i%2==0 or i==7):
                yield t, p-12,False,0,length,.62 if style=='full' else .34
            if style=='full' and i in (0,4,7):
                yield t, (57,55,57)[(0,4,7).index(i)],False,.08,length,.4


def tone(pitch, box=False, pan=0, length=2.6):
    # Filmkit decaying partials. Longer fundamental for felt piano.
    t = np.arange(round(SR*min(length,2.6)),dtype='f')/SR
    p = 2*np.pi*440*2**((pitch-69)/12)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(np.column_stack((x*np.sqrt(1-pan),x*np.sqrt(1+pan))).astype('f'),
                      .025)




def holds():
    lift = at('c01_n5','picks')
    return [
        (at('c01_n3','$'),at('c01_r1')),
        (lift-.4,lift),
        (at('c03_n8','trying'),at('c04_n1')),
        (at('c04_n6','very'),at('c04_n6','laughs')),
        (at('c05_n3','$'),at('c05_h1')),
        (at('c06_g2'),at('c06_g2','$')+.45),
        (at('c06_g3','proud'),at('c06_n5')),
        (at('c07_b1'),at('c07_n10')),
        (at('c08_h1','$'),at('c08_n3')),
    ]


ROOMS = """
01_n1 room_day
02_n5 bed_wind_soft
02_m1 room_hall
03_n1 bed_wind_soft
03_n2 room_day
03_n4 bed_wind_soft
03_n6 room_hall
03_n7 bed_wind_soft
03_n8 room_night
04_n1 room_hall
04_n3 room_day
04_n4 room_hall bed_cafeteria
04_r1 room_hall
05_n1 room_night
06_n6 bed_wind_soft
07_n1 room_hall bed_crowd_room
07_n2 room_hall
07_n9 room_hall bed_crowd_room
07_r2 room_hall
07_n16 bed_wind_soft
08_n3 room_day
"""


@lru_cache(None)
def room(key):
    x = audio.recording(key,ambient=True)
    gain = .001 if key in ('bed_crowd_room','bed_cafeteria') else .0064
    return .042*np.tanh(x*(gain/.042/audio.rms(x)))


def design(m,offset=0):
    m.voice *= .953
    stop = offset+len(m.voice)/SR

    def put(bus,t,x,label):
        m.add(bus,t-offset,x)
        if offset <= t < stop:
            m.cues.append((round(t,4),label))

    places = [(at('c'+k),names) for k,*names in
              (r.split() for r in ROOMS.strip().splitlines())]
    places.append((at('c08_n9','$'),[]))
    for (start,names),(end,_) in zip(places,places[1:]):
        for key in names:
            if key=='-':
                continue
            for t in np.arange(start,end,13.6):
                if t<stop and t+14>offset:
                    x = audio.loop(room(key),round(min(end-t,14)*SR))
                    put(m.beds,t,.678*audio.fade(x,.4),'bed '+key)
    for t,p,box,pan,length,level in notes():
        if offset-3<t<stop:
            put(m.beds,t,.678*level*tone(p,box,pan,length),'snowford '+str(p))
    for t,name,pan in spots():
        if offset-3<t<stop:
            x = source(name)*np.sqrt(np.array([1-pan,1+pan],dtype='f'))
            put(m.foley,t,.702*x,name)
    for left,right in holds():
        i,j = round((left-offset)*SR),round((right-offset)*SR)
        n = round(.055*SR)
        lo,hi = max(0,i-n),min(len(m.voice),j+n)
        if hi>lo:
            k = np.arange(lo,hi)
            gain = np.maximum(0,np.maximum(i-k,k-j))/n
            if right in (at('c01_n5','picks'),at('c04_n6','laughs')):
                gain[k >= j] = np.minimum(1,(k[k >= j]-j)/(SR*.003))
            for bus in (m.foley,m.beds):
                bus[lo:hi] *= gain[:,None]


_original = getattr(audio.Mix.write,'_wk_original',audio.Mix.write)


def write(m,key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m,key)


if F.dir == Path(__file__).resolve().parent:
    write._wk_original = _original
    audio.Mix.write = write

"""Drawn v4 (engine from healer). Filmkit's ordinary shot buses stay empty until Mix.write."""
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
THEME = (67, 71, 74, 72, 69, 71, 66, 67)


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


def holds():
    # Last word or earlier through the following pickup, including VO padding.
    for key, word, resume in [
        ('01_n4','problem','01_o1'), ('02_n11','answer','02_n11:you'),
        ('05_o2','','05_n7'), ('05_t2','','05_n8'),
        ('06_n3','sofa','06_b1'), ('06_r2','','06_n4'),
        ('07_n6','lines','07_n6:yours'), ('07_b2','','07_n11'),
        ('08_b1','','08_n6')]:
        if ':' in resume:
            k,w = resume.split(':')
            yield at('c'+key, word), at('c'+k, w)
            continue
        yield at('c'+key, word), at('c'+resume)


def notes():
    for row in F.cfg['audio']['score']:
        a = at(row['first'], row['cue'])
        b = at(row['last'], row.get('until', '$'))
        beats = np.array([0,1,2,3,4,5,6,7.5])[:row['count']]
        times = a + beats * min(row['step'], (b-a-.42)/max(1,beats[-1]))
        for i,t in enumerate(times):
            yield t, THEME[i]-row.get('low',0), row.get('box',False), 0, b-t


def tone(pitch, box=False, pan=0, length=2.6, touch=False):
    # Filmkit decaying partials. A felt attack and a longer fundamental for TOUCH.
    t = np.arange(round(SR*min(length,2.6)),dtype='f')/SR
    p = 2*np.pi*440*2**((pitch-69)/12)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(np.column_stack((x*np.sqrt(1-pan),x*np.sqrt(1+pan))).astype('f'),
                      .074 if touch else .025)


# word:sound. A suffix 2 or 3 selects repeated words. Only secondary
# movements use offsets. The same two spatially separated notes recall pizza.
ACTIONS = """
01_n1 draw:pen hands:pen
01_n2 sits:rub peels:zip waves:pop
01_n3 faints:gasp clay:squash
01_n4 comes:pop
01_o1 cat:meow
01_n5 terrible:page
01_n6 opens:latch hands:door
01_n7 thirty:page dragon:thunder
02_n8 lunch:room van:latch interview:laugh
02_n1 rain:bell
02_n2 pen:paper snacks:crunch
02_o1 taller:tap
02_n9 rules:pen ink:pop tear:rip
02_n10 bored:clock
02_n3 inside:page family:paper
02_n4 draw:pen worst:pen bananas:squash
02_o2 friend:crunch
02_n11 answer:shipbell
03_n1 draw:pen excited:bikebell stop:wheel
03_n2 chase:steps draw:pen stops:creak
03_n3 sandwich:pen hungry2:growl eats:crunch
03_n4 pony:pen sleepy:rub woken:snore
03_n5 scissors:keys eraser:tap cheese:cup
03_n6 door:knock
03_n7 roll:rail proud:brush sneezed:sneeze
03_n8 stands:rumble very2:creak
03_n9 statue:cloth keeps:dull
03_n10 draw:pen chimney:steam
03_n11 lonely:whale sings:whale
03_o1 seat:cloth
03_n12 sixteen:page moon:pop
04_n1 moons:cheer tickets:keys
04_n2 draw:pen cheering:cheer comes:pop
04_n3 beautiful:chime
04_n4 pulls:low pulling:low
04_n5 climbs:rumble harbour2:wave
04_n6 down:wave café:plop
04_n7 chairs:dull one:plop
04_n8 run:wade gold:dull
04_m1 tickets:paper
04_n9 shouting:cheer
04_n10 standing:squish shoes:squish
05_o1 sweeping:brush
05_n1 mop:wood goes:steps
05_n2 pen:click draw:pen
05_n3 taller:pop cooler:cloth
05_n4 laughs:laugh bananas:squash
05_n5 sitting:creak
05_n6 looks:tap
05_n7 puts:paper leaves:steps seat:cloth
05_n8 first:page
05_n9 saturday:click million:static
06_n1 breakfast:chime sofa:cloth
06_n2 finds:page
06_n3 rip:bigrip waves:rub halves:paper
06_n4 grab:paper falls:page scribble:scribble harder:scribble
06_n5 angry:heart
06_n6 opens:rumble eats:growl climbs:slam sea:splash
06_n7 look:horn pencil:pen forty:page
06_n8 right:page
06_l1 there:cup
06_n9 moons:cheer something:rumble
07_n1 climbs:growl wraps:rail turns:gasps
07_n2 seen:growl
07_n3 tear:paper draw:pen hides:tin
07_n4 draw:pen joins:pop
07_n5 empty:click comes:rumble
07_n7 fixed:creak
07_n8 pushes:cloth stepladder:wood wet:squish
07_o1 free:click
07_n9 holds:creak down:low right:wave smell:air
07_n11 draw:pen lines:pen
07_n12 tip:brow monster:whale
07_n13 picks:wave holds:cloth
07_n14 inside:door tears:bigrip
08_n1 sea:wave
08_n2 lighthouse:shipbell lonely:whale
08_n3 found:paper taped:zip
08_t1 cakes:cup
08_n4 save:cloth
08_n5 draw:crayon
08_n6 crayon:crayon
08_n7 drew:click first:roll
"""

GROUPS = {
    'pen': ('scratch',3,.23), 'crayon': ('scratch',2,.31), 'scribble': ('scratch',6,.17),
    'steps': ('shoe',3,.34), 'wade': ('plop',3,.36), 'squish': ('mud',2,.42), 'clock': ('tick',3,.5),
}


# seconds after the spoken word at which the picture does it (checked with synccheck, 2026-12-28)
LATE = {'02_n9 tear':.7,'05_n3 taller':1.1,'06_n3 rip':.1,'07_n14 tears':.65,'05_n9 saturday':.48}

def spots():
    for row in ACTIONS.strip().splitlines():
        key,*events = row.split()
        for event in events:
            word,group = event.split(':')
            idx = int(word[-1])-1 if word[-1].isdigit() else 0
            t = at('c'+key,(word if word=='café' else word.rstrip('23')),idx)+LATE.get(key+' '+word,0)
            if group in ("left","right"):
                yield t,"heal",(-.44 if group=="left" else .44)
                continue
            name,count,step = GROUPS.get(group,(group,1,0))
            for i in range(count):
                pan = (-.44 if i%2==0 else .44) if group=="rally" else 0
                yield t+i*step,name,pan


# category, speed %, low pass, maximum length, relative level
FX = {
    'rub': ('cloth_move',120,2200,.34,.86),
    'cloth': ('cloth_move',89,3100,.66,1),
    'creak': ('door_creak',126,1600,.58,.81),
    'rail': ('metal_creak',146,2100,.61,.86),
    'axle': ('metal_creak',84,1700,1,.8),
    'wheel': ('wood_rattle',75,1800,1.31,.84),
    'wood': ('wood_rattle',116,2400,.52,1),
    'cup': ('plate_set',118,3700,.31,1),
    'dull': ('plate_set',77,1100,.31,.84),
    'tick': ('bamboo_knock',140,1700,.095,.58),
    'stick': ('bamboo_knock',81,2500,.28,1),
    'click': ('click_metal',98,2800,.14,.75),
    'latch': ('click_metal',70,2000,.32,1),
    'keys': ('keys_jingle',98,3200,.37,.7),
    'tap': ('hand_catch',92,2300,.28,1),
    'drop': ('body_fall',103,1400,.68,1),
    'shoe': ('step_floor_one',94,2400,.36,1),
    'swish': ('whoosh_air',115,2100,.54,.83),
    'zip': ('paper_rip',162,3100,.29,.86),
    'paper': ('paper_rustle',94,3000,.65,1),
    'page': ('paper_page',103,2700,.54,1),
    'foil': ('paper_rustle',136,4300,.52,.68),
    'rip': ('paper_rip',99,2800,.46,.92),
    "dawn": ("bed_birds",100,3400,.37,.46),
    "bird": ('bed_birds',100,3400,1.65,.46),
    'gull': ('bed_seagulls',100,2700,1.65,.37),
    'snore': ('broom_sweep',60,670,.96,.73),
    'air': ('gasp_one',92,1700,.63,.62),
    'yawn': ('gasp_one',63,1100,1.73,.9),
    'hic': ('pop_soft',91,1800,.16,.93),
    'laugh': ('crowd_laugh',107,2100,.75,.32),
    'clap': ('applause_small',94,2500,1.12,.44),
    'door': ('door_creak',85,2300,.86,.86),
    'ball': ('ball_bounce',145,2400,.23,.88),
    'crunch': ('crunch_eat',103,3100,.49,.82),
    'cough': ('cough',100,2100,.72,.56),
    'siren': ('siren_far',86,920,1.7,.38),
    'heart': ('heartbeat',102,450,.81,.87),
    'chirp': ('squirrel_chirp',81,3300,.6,.72),
    'horn': ('car_horn',76,960,.57,.56),
    'gate': ('gate_wood',112,2100,.74,.92),
    'crack': ('ice_crack',70,2600,1.16,1.07),
    'rumble': ('rumble_low',84,490,2.2,.93),
    'splash': ('splash_big',78,2400,1.95,.91),
    'mud': ('squelch',116,2100,.36,.87),
    'scratch': ('broom_sweep',190,4300,.2,.62),
    'brush': ('broom_sweep',96,2600,.8,.8),
    'pop': ('pop_soft',86,2300,.22,.95),
    'gasp': ('gasp_one',100,2300,.6,.8),
    'gasps': ('crowd_gasp',92,2100,1.2,.7),
    'squash': ('squelch',88,1700,.5,.95),
    'meow': ('cat_meow',88,2600,.9,.55),
    'thunder': ('thunder',84,700,2.4,.95),
    'room': ('bed_cafeteria',100,2000,1.6,.3),
    'bell': ('ship_bell',92,1900,1.3,.42),
    'shipbell': ('ship_bell',84,1700,1.7,.45),
    'bikebell': ('bike_bell',98,3000,.8,.6),
    'growl': ('rumble_low',118,620,.95,1),
    'low': ('whoosh_low',78,560,1.6,.9),
    'knock': ('door_knock',96,1900,.9,1),
    'sneeze': ('sneeze',100,2600,.8,.62),
    'steam': ('steam_hiss',92,1900,.9,.5),
    'whale': ('whale_song',96,1500,2.3,.62),
    'cheer': ('crowd_cheer',92,1900,1.9,.42),
    'chime': ('wind_chime',92,2700,1.5,.45),
    'wave': ('splash_big',62,1300,2,.72),
    'plop': ('splash_small',88,1700,.55,.72),
    'static': ('tv_static',90,2200,.4,.42),
    'bigrip': ('paper_rip',84,3600,.9,1.2),
    'slam': ('body_fall',72,900,.9,1.1),
    'tin': ('plate_set',62,2300,.4,.7),
    'brow': ('wood_rattle',62,900,.6,.7),
    'roll': ('ball_roll',140,2400,1.1,.6),
}


@lru_cache(52)
def source(name):
    if name in ('heal','tail'):
        x = tone(62,touch=True)
        return x*1.46 if name=='heal' else audio.fade(x[:SR//3].copy(),.07)*.7
    if name=='hum':
        return audio.fade(tone(50,length=1.44)[::-1].copy(),.22)*.86
    key,speed,cut,length,level = FX[name]
    x = resample_poly(audio.recording(key),100,speed,axis=0)[:round(SR*length)]
    x = sosfilt(butter(2,cut,fs=SR,output='sos'),x,axis=0).astype('f')
    audio.fade(x,min(.035,length*.055))
    if name == "yawn":
        # A single intake shared by voices at slightly different pitches.
        dry = x.copy()
        for ratio,pan in [(94,.52),(106,-.52),(112,.21),(87,-.21)]:
            layer = resample_poly(dry,100,ratio,axis=0)
            n = min(len(layer),len(x))
            x[:n] += layer[:n]*np.array([1-pan,1+pan],dtype="f")
        audio.fade(x,.12)
    return x*min(.019*level/audio.rms(x),.115/abs(x).max())


# Changes of environment follow line pickups. A dash leaves the VO dry.
ROOMS = """
01_n1 bed_rain
01_n7 bed_storm
02_n8 room_hall
02_n1 bed_waves bed_seagulls
02_n2 room_night
02_n4 room_night
02_o2 bed_waves bed_rain
03_n1 bed_wind_soft
03_n3 bed_waves
03_n4 bed_birds
03_n6 bed_rain
03_n7 bed_waves
03_n10 room_night
03_n11 bed_waves
03_o1 room_night
03_n12 room_day
04_n1 bed_crowd_out
04_n2 bed_wind_soft
04_n3 bed_waves bed_crowd_out
04_n6 bed_stream
04_n8 room_night
05_o1 room_day
05_n1 bed_stream
05_n2 room_night
05_n4 bed_birds
05_n5 room_hall
05_o2 -
05_n7 room_hall
05_b2 room_night
05_n8 -
05_n9 room_day
06_h1 room_day
06_r1 -
06_n2 room_day
06_r2 -
06_n4 room_day
06_n6 bed_rain
06_n7 bed_rain
06_n8 room_night
06_n9 bed_storm
07_n1 bed_storm bed_crowd_out
07_n6 -
07_n7 bed_storm
07_n10 bed_rain
07_b2 -
07_n11 bed_rain
07_n13 bed_rain
08_n1 bed_waves bed_seagulls
08_n3 room_day
08_n4 room_night
08_n5 room_day
"""


@lru_cache(10)
def room(key):
    x = audio.recording(key,ambient=True)
    gain = {'bed_crowd_out':.0011,'bed_seagulls':.0018,'bed_birds':.003,'bed_storm':.008}.get(key,.0063)
    return .042*np.tanh(x*(gain/.042/audio.rms(x)))


def design(m,offset=0):
    m.voice *= .932
    stop = offset+len(m.voice)/SR

    def put(bus,t,x,label):
        m.add(bus,t-offset,x)
        if offset <= t < stop:
            m.cues.append((round(t,4),label))

    places = [(at('c'+k),names) for k,*names in
              (r.split() for r in ROOMS.strip().splitlines())]
    places.append((at('c08_n7','$'),[]))
    for (start,names),(end,_) in zip(places,places[1:]):
        for key in names:
            if key=='-':
                continue
            for t in np.arange(start,end,13.6):
                if t<stop and t+14>offset:
                    x = audio.loop(room(key),round(min(end-t,14)*SR))
                    put(m.beds,t,.91*audio.fade(x,.4),'bed '+key)
    for t,p,box,pan,length in notes():
        if offset-3<t<stop:
            put(m.beds,t,.91*tone(p,box,pan,length),'giving '+str(p))
    for t,name,pan in spots():
        if offset-3<t<stop:
            x = source(name)*np.sqrt(np.array([1-pan,1+pan],dtype='f'))
            put(m.foley,t,.78*x,name)
    for left,right in holds():
        i,j = round((left-offset)*SR),round((right-offset)*SR)
        n = round(.095*SR)
        lo,hi = max(0,i-n),min(len(m.voice),j+n)
        if hi>lo:
            k = np.arange(lo,hi)
            gain = np.maximum(0,np.maximum(i-k,k-j))/n
            for bus in (m.foley,m.beds):
                bus[lo:hi] *= gain[:,None]


_original = getattr(audio.Mix.write,'_dr_original',audio.Mix.write)


def write(m,key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m,key)


if F.dir == Path(__file__).resolve().parent:
    write._dr_original = _original
    audio.Mix.write = write

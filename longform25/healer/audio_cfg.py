"""Healer v4. Filmkit's ordinary shot buses stay empty until Mix.write."""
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
THEME = (62, 69, 66, 64, 71, 69, 64, 62)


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
    hits = [a for a,b,w in seq if re.sub('[^a-z0-9]', '', w.lower()) == word]
    if len(hits) <= index:
        raise ValueError((key, word, seq))
    return hits[index]


def holds():
    # Last word or earlier through the following pickup, including VO padding.
    for key, word, resume in [
        ('01_n5','you','01_n6'), ('02_b1','','02_n8'),
        ('05_n3','down','05_n4'), ('05_n7','eleven','05_r2'),
        ('06_b1','','06_n5'), ('06_n6','out','06_n7'),
        ('07_b2','','07_n9'), ('07_n13','piece','07_n14'),
        ('08_n5','nothing','08_r1')]:
        yield at('c'+key, word), at('c'+resume)


def notes():
    for row in F.cfg['audio']['score']:
        k = row['first']
        a = at(k, row['cue'])
        b = at(row['last'], row.get('until', '$'))
        if row.get('relay'):
            times = [a, *(at(k,'hand',i) for i in range(3)),
                     *(at(k,w) for w in ('down','riverbank','lighting','candles'))]
        else:
            beats = np.array([0,1,1.75,3,4.5,5.5,6.25,7.5])[:row['count']]
            times = a + beats * min(row['step'], (b-a-.42)/max(1,beats[-1]))
        for i,t in enumerate(times):
            relay = row.get('relay')
            box = bool(i%2) if relay else row.get('box',False)
            yield t, THEME[i], box, (i-3.5)*.133 if relay else 0, b-t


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
01_n1 morning:tick finger:rub arm:creak
01_n2 gold:hum anymore:heal
01_n3 five:cup hospital:dull wakes:dull drum:solo
01_o1 $:strays
01_n4 heal:rail arm:heal hip:stick hiccups:hic seconds:watch
01_n6 knee:heal yawn:air arm:cloth nap:snore
01_o2 ben:rub $:snore
01_n7 six:page hundred:foil hands:air
02_n1 laundry:gull push:wheel soup:cup pike:axle
02_pk1 faster:swish younger:wheel
02_n2 hip:creak grabs:tap wrist:hum
02_n3 up:heal walks:steps away:creak
02_o1 new:shoe soup2:cup
02_n4 best:tap only:heal
02_a1 gloves:keys ben:cloth july:tap
02_n6 wear:rub knitted:knit fingers:cloth
02_n7 puppet:cloth kids:laugh
02_r1 them:cloth
02_n8 three:tick fever:air held:hum hand:heal night:snore
02_n9 jumping:creak four:dawns
02_n10 week:wood knew:click everyone:rail
03_n4 hiccups:hic finally:heal sleep:snore
03_n7 cupboard:door lift:click soup:cup packs:zip sandwiches:paper megaphone:wood
03_n8 stairs:steps fixed:left husbands:right holding:tap
03_o3 $:paper
03_n10 foot:heal run:steps cries:air tie:rub
03_n12 prize:clap finished:cup
03_n13 empty:rally tired:air
03_n14 then:tap walks:shoe counting:pencils
04_v1 empty:creak
04_n1 patients:dull money:rip close:switches
04_n2 cook:cloth cardboard:paper carries:steps
04_n4 letter:page
04_a1 years:cup fits:keys
04_o1 fixed:hum
04_n5 leaves:steps kit:axle sandwich:crunch
04_n6 hospital:siren sick:cough stop:tap
04_n7 coughs:cough curtain:rail
04_n8 gloves:rub voss:click counting:rip
04_n9 curtain:cloth shoes:axle
05_n1 curtain:rail lungs:air puppet:rub
05_n2 show:tap live:click followers:laugh laundry:wheel
05_n3 stops:heart doctor:heart
05_n4 door:heart pull:cloth teeth:rub
05_n5 gold:hum ivy:heal breath:air
05_n6 hits:tap
05_r1 was:air
05_n7 nod:cloth
05_r2 people:cloth
05_n8 home:rub
05_n9 breakfast:bird
06_n1 noon:latch
06_n2 worst:heal ones:heal pushes:cloth paper:page
06_n3 parrot:chirp cars:horn
06_n4 sandwiches:dull shaking:hum
06_r1 go:gate
06_n5 hurt:air
06_n6 knees:cloth fold:drop gold:hum
06_n7 sleep:days parrot:chirp
06_n8 you:air
06_n8b day:page sandwiches:paper anyway:creak
06_o1 $:cloth
06_n9 sits:rub knitting:knit terrible:tick
06_b2 sorry:air
06_n10 windows:wood shake:wheel footbridge:crack falls:rumble river:splash
07_n1 runners:foil ambulances:siren
07_r1 no:shoe ben:creak
07_b1 know:rub
07_n6 takes:latch brake:drop bed:wheel on:drop
07_n3 hand:tap gold:hum stands:heal up:shoe two:tap go:siren
07_n4 ankles:heal knees:cloth flicker:hum
07_n5 nap:air megaphone:zip
07_n7 stairs:left husband:right
07_n8 taken:tails
07_n9 it:tap grabs:cloth grabs2:tap grabs3:tap
07_n10 line:mud suit:cloth
07_n12 gold:hum jumps:heal
07_n13 price:click line:cloth everybody:swish
07_n14 yawn:yawn time:chirp
07_n15 holding:cloth both:tap $:clap
08_n1 town:steps hands:heal
08_n2 changed:page empty:creak bed:stick
08_n3 amara:keys soup:cup
08_n4 parrot:chirp desk:click car:chirp
08_n5 trip:shoe hospital:drop
08_r1 plaster:paper
08_n6 sticks:rip week:page
08_n7 knitting:rub gloves:cloth both:cloth
08_r2 winter:rub
"""

GROUPS = {
    "dawns": ("dawn",4,.42), "tails": ('tail',3,.38),
    'solo': ('cup',5,.157), 'strays': ('cup',2,.14),
    'watch': ('tick',3,.21), 'days': ('tick',12,.305),
    'pencils': ('tick',6,.17), 'switches': ('click',4,.115),
    'steps': ('shoe',2,.36), 'knit': ('tick',2,.19),
    'rally': ('ball',4,.47),
}


def spots():
    for row in ACTIONS.strip().splitlines():
        key,*events = row.split()
        for event in events:
            word,group = event.split(':')
            idx = int(word[-1])-1 if word[-1].isdigit() else 0
            t = at('c'+key,word.rstrip('23'),idx)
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
01_n1 room_night
01_n7 bed_stream
02_n1 room_day
02_r1 bed_wind_soft
02_b1 -
02_n8 room_night
03_n4 room_hall
04_n2 bed_wind_soft
04_n4 room_day
04_a1 -
04_n5 room_hall
04_n8 bed_rain
05_n1 room_night
05_n5 -
05_r2 bed_wind_soft
05_b1 -
05_n8 room_night
06_n1 bed_wind_soft bed_crowd_out
06_r1 -
06_n7 room_night
06_r2 -
06_n10 room_day
07_n1 bed_stream bed_crowd_out
07_r1 room_day
07_n6 bed_wind_soft
07_n3 bed_stream
07_o1 -
07_n9 bed_stream bed_crowd_out
07_o2 -
07_n10 bed_wind_soft
07_n12 bed_stream
07_n14 -
07_n15 bed_stream
08_n1 room_day
08_n5 bed_waves
08_r1 -
08_n6 bed_waves
"""


@lru_cache(10)
def room(key):
    x = audio.recording(key,ambient=True)
    gain = .0011 if key=='bed_crowd_out' else .0063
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
    places.append((at('c08_n8','$'),[]))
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


_original = getattr(audio.Mix.write,'_he_original',audio.Mix.write)


def write(m,key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m,key)


if F.dir == Path(__file__).resolve().parent:
    write._he_original = _original
    audio.Mix.write = write

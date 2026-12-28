"""Sister (engine from healer and drawn, own melody and sounds, follows SOUND_PLAN.md). Filmkit's ordinary shot buses stay empty until Mix.write."""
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
THEME = (65, 69, 72, 77, 76, 72, 74, 69)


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
        ('01_b1','','01_n5'), ('03_b1','','03_n4'), ('03_r1','','03_n9'),
        ('04_b1','','04_n6'), ('04_b2','','04_n8'), ('05_r1','','05_n1'),
        ('05_b1','','05_n6'), ('06_n5','monday','06_n7'), ('07_r3','','07_n16'),
        ('07_b1','','07_n17'), ('08_b1','','08_n6')]:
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
01_n1 morning:steps back:steps three:steps
01_r1 tired:cloth
01_n2 legs:steps
01_n3 empty:rail rolls:wheel straight:engine
01_n4 hand:cloth stops:slam holding:latch
01_n5 staring:gasps notebook:page ticks:pen
01_n6 secretly:page twelve:tap for2:slam2
02_n1 dries:wind
02_n2 van:cloth arm:zip again:brush
02_n3 lift:creak uncle:snore wake:snore
02_n4 quietly:mud2 every:steps
02_n5 four:whistletap next:steps every:steps
02_n6 peas:pop peas2:pop hated:roll hit:air
02_n7 game:cheer jump:swish land:drop
02_n8 had:latch
03_n1 shopping:rub street:cloth
03_n2 man:bell autograph:scribble hug:cloth
03_n3 shoe:hand melon:hand2 bigger:swish catch:hand3
03_o1 cactus:tin
03_n4 run:wood tops:wood sock:splashlet
03_n5 party:cheer sunday:cloth cake:mud
03_n6 cake:cup puts:tap counts:heart one:heart tonight:heart
03_n7 breath:air tunnel:run again:cloth piano:tock
03_n8 hide:scatter eleven:steps find:cheer four:click
04_n1 falls:drop pick:keys notebook:page
04_n2 one:page two:page ninety:pages
04_n3 every:pages sunday:page
04_n4 comics:paper says:page
04_n5 laughed:laugh until:laugh says:page
04_n6 thread:rub
04_n7 last:page sunday:page
04_n8 mountain:low
05_n1 museum:steps dinosaur:gasps wall:shoe
05_n2 dates:tap ten:pen sunday:pen
05_n3 teacher:rub mayor:rub drawing:paper cute:laugh
05_n4 home:door person:paper
05_n4b nearly:air nobody:paper
05_n5 comics:paper voices:laugh wrote:bigpaper
05_b1 rosie:page
05_n6 walks:steps herself:steps legs:shoe tired:air
05_n7 mayor:cheer laughs:laugh sit:drop
05_y1 sock:plop
05_n8 nine2:laugh stand:laugh
06_n1 open:creak beginning:page
06_n2 page:page mountain:crayon town:crayon boy:crayon
06_n3 hand:tap
06_n4 jam:cupl drew:crayon
06_n5 turn:pages after:page
06_n7 run:run bed:shoe whistle:creak
06_n8 socks:flame fire:flame
07_n1 rumble:rumble drummer:snare orange:roar
07_n2 runs:run lava:roar town:rumble wrong:gasps
07_n3 whistle:whistle old:shipbell
07_n4 feet:shoe
07_n5 roof:shoe lamp:tin bus:slam statue:hand fallen:drop
07_n6 rock:roar duck:cloth pull:cloth pea:plop
07_n7 smoke:steam breath:air carrying:tock
07_n8 two:creak five:creak family:creak shopping:rub
07_n9 omar:pen stops:pen
07_n10 dark:low sneezes:sneeze that:shoe
07_n11 eleven:cheer minutes:click
07_n12 boat:wood nothing:wind fire:roar
07_n13 trained:wind comes:heart
07_n14 run:run
07_n15 gap:skid shed:swish land:drop
07_n16 back:steps street:runlong jump:swish
07_r4 now:cloth
07_n17 lift:cloth jump:swish foot:drop sister:laughlet
08_n1 nobody:cheer socks:peg
08_n2 town:wood carry:creak houses:steps
08_n3 mayor:scribble
08_n4 goldfish:bubble tell:cloth
08_n5 full:page whistle:keys gives:whistletap
08_r1 legs:cloth
08_n6 arms:cloth she2:latch
08_n7 carry:steps three:steps pea:air hits:pop
08_n7b catch:cloth sniper:cloth
08_n8 game:steps small:steps really:peas
"""

GROUPS = {
    'pen': ('scratch',3,.23), 'crayon': ('scratch',2,.31), 'scribble': ('scratch',6,.17),
    'steps': ('shoe',3,.34), 'wade': ('plop',3,.36), 'squish': ('mud',2,.42), 'clock': ('tick',3,.5),
    'run': ('shoe',5,.24), 'runlong': ('shoe',9,.21), 'scatter': ('shoe',7,.13), 'pages': ('page',4,.19),
    'hand2': ('hand',1,0), 'heart': ('heart',2,.7), 'snare': ('tick',9,.055), 'peas': ('peg',4,.3),
}


# seconds after the spoken word at which the picture does it (checked with synccheck, 2026-12-28)
LATE = {}
# word:sound -> (shot, share of the shot) where the picture does it
HITS = {'02_n6 hit':('c02_n6_03',.79),'02_n7 land':('c02_n7_03',.667),'03_n3 shoe':('c03_n3_01',.667),'03_n3 melon':('c03_n3_02',.667),
        '03_n3 catch':('c03_n3_03',.667),'04_n1 falls':('c04_n1_01',.38),'07_n5 lamp':('c07_n5_01',.83),'07_n5 bus':('c07_n5_02',.81),
        '07_n5 statue':('c07_n5_03',.79),'07_n5 fallen':('c07_n5_04',.47),'07_n6 pea':('c07_n6_03',.4),'07_n10 sneezes':('c07_n10_02',.57),'08_n7 hits':('c08_n7_02',.42),
        '01_n4 stops':('c01_n4_01',.8)}

@lru_cache(None)
def shot_at():
    from filmkit import core
    return {s.id:(s.start/30,s.duration) for s in core.registry().shots}


def spots():
    for row in ACTIONS.strip().splitlines():
        key,*events = row.split()
        for event in events:
            word,group = event.split(':')
            idx = int(word[-1])-1 if word[-1].isdigit() else 0
            t = at('c'+key,(word if word=='café' else word if word=='cupl' else word.rstrip('23')),idx)+LATE.get(key+' '+word,0)
            hit=HITS.get(key+' '+word)
            if hit:
                a,d=shot_at()[hit[0]];t=a+hit[1]*d
            if group in ("left","right"):
                yield t,"heal",(-.44 if group=="left" else .44)
                continue
            name,count,step = GROUPS.get(group,(group,1,0))
            for i in range(count):
                pan = (-.44 if i%2==0 else .44) if group=="rally" else 0
                yield t+i*step,name,pan


# category, speed %, low pass, maximum length, relative level
FX = {
    'engine': ('metal_creak',62,1300,1.2,1),
    'slam2': ('plate_set',70,1500,.35,1),
    'mud2': ('squelch',70,1300,.6,.7),
    'hand': ('hand_catch',86,2300,.3,1.1),
    'hand3': ('hand_catch',62,1500,.42,1.35),
    'whistle': ('referee_whistle',108,3600,.85,.95),
    'whistletap': ('click_metal',140,3300,.12,.7),
    'splashlet': ('splash_small',120,2300,.5,.6),
    'wind': ('wind_gust',90,1300,1.9,.6),
    'tock': ('bamboo_knock',74,2100,.24,1),
    'bigpaper': ('paper_rustle',72,2600,1,1.2),
    'cupl': ('plate_set',150,3900,.3,.7),
    'flame': ('fire_ignite',88,2300,1.4,.95),
    'roar': ('fire_roar',84,1300,2.1,.9),
    'skid': ('step_snow_walk',90,2600,.6,1),
    'laughlet': ('crowd_laugh',150,2800,.6,.2),
    'peg': ('bamboo_knock',165,3500,.12,.75),
    'bubble': ('bubble_pop',92,2600,.6,.7),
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
01_n1 bed_wind_soft bed_birds
01_n3 bed_wind_soft
01_n5 bed_crowd_out
01_n6 bed_birds
02_n1 bed_wind_soft bed_seagulls
02_n2 bed_birds
02_o1 bed_waves bed_seagulls
02_n5 bed_birds
02_n6 room_day
02_n7 bed_birds
03_n1 bed_crowd_out
03_n4 bed_waves
03_n5 bed_crowd_out
03_n6 bed_wind_soft
03_n7 room_hall
03_n8 bed_crickets
03_n9 room_night
04_n1 room_night
04_n3 bed_rain
04_n4 room_day
04_n5 room_day
04_r1 room_night
05_r1 -
05_n1 room_hall
05_n3 room_day
05_n5 room_night
05_b1 -
05_n6 bed_wind_soft
05_n7 bed_crowd_out
06_n1 room_night
06_n4 room_day
06_n5 room_night
06_n6 -
06_n7 bed_birds
06_n8 bed_fire
07_n1 bed_crowd_out
07_n2 bed_fire bed_storm
07_n7 bed_fire
07_n8 bed_fire bed_storm
07_n10 bed_fire
07_n12 bed_waves bed_fire
07_n14 bed_fire
07_b1 -
07_n17 bed_fire
08_n1 bed_waves bed_seagulls
08_n2 bed_birds
08_n4 room_day
08_n5 bed_wind_soft bed_seagulls
"""


@lru_cache(10)
def room(key):
    x = audio.recording(key,ambient=True)
    gain = {'bed_crowd_out':.0011,'bed_seagulls':.0018,'bed_birds':.003,'bed_storm':.0045,'bed_fire':.006,'bed_crickets':.002}.get(key,.0063)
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


_original = getattr(audio.Mix.write,'_si_original',audio.Mix.write)


def write(m,key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m,key)


if F.dir == Path(__file__).resolve().parent:
    write._si_original = _original
    audio.Mix.write = write

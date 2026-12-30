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



@lru_cache(None)
def air():
    # Keep room phase, replace every spectral magnitude with a smooth envelope.
    from scipy.fft import rfft, irfft, rfftfreq
    x = audio.recording('room_day', ambient=True)[:8*SR]
    z = rfft(x,axis=0)
    f = rfftfreq(len(x),1/SR)
    curve = (1-np.exp(-(f/350)**6))*np.exp(-(f/2200)**2)
    curve[f<130] = 0
    y = irfft(z/np.maximum(abs(z),1e-8)*curve[:,None],n=len(x),axis=0).astype('f')
    return y*(.005/audio.rms(y))

def atmosphere(m, offset):
    x = air()
    for i in range(0,len(m.beds),len(x)):
        j = (round(offset*SR)+i)%len(x)
        m.add(m.beds,i/SR,np.roll(x,-j,axis=0))

# Bellwater, two uneven four-note phrases
THEME = (62,69,66,64,71,66,64,62)

def notes():
    for row in F.cfg['audio']['score']:
        a = at(row['first'],row['cue'])
        b = at(row['last'],row.get('until','$'))
        for i,beat in enumerate((0,1.5,2,3,5,6,7.5,9)[:row['count']]):
            t = a+beat*row['step']
            if t+.26 < b:
                yield t,THEME[i],row['style'],b-t,i

def tone(pitch, box=False, pan=0, length=2.6, touch=False):
    # Filmkit decaying partials. A felt attack and a longer fundamental for felt piano.
    t = np.arange(round(SR*min(length,2.6)),dtype='f')/SR
    p = 2*np.pi*440*2**((pitch-69)/12)*t
    x = (np.sin(p)*np.exp(-t/(.56 if box else .94))
         + (.37 if box else .18)*np.sin(2*p)*np.exp(-t/.39)
         + (.14 if box else .045)*np.sin(3.01*p)*np.exp(-t/.23))
    x *= .039 if box else .032
    return audio.fade(np.column_stack((x*np.sqrt(1-pan),x*np.sqrt(1+pan))).astype('f'),
                      .074 if touch else .025)


def music(m,offset):
    for t,p,style,length,i in notes():
        if offset-3<t<offset+len(m.voice)/SR:
            x = tone(p,style=='pluck',.09*(-1)**i,length,style=='felt')
            if style in ('full','warm') and i in (0,3,4,7):
                x += .52*tone(p-12,False,0,length,True)
            m.add(m.beds,t-offset,x)
            if t>=offset:
                m.cues.append((round(t,4),'Bellwater '+str(p)))

# Word, optional occurrence, then source. $ marks a line release.
ACTIONS = """
01_n1 $first:power strongest:lift
01_n2 pick:lift truck:hub ball:ball cat:cat
01_n3 likes:cloth good:pad down:land
01_n4 open:button box:button
01_r1 $:pop
01_n5 nothing:button
01_n6 weeks:page wheel:hub roll:wheel
02_n1 clap:power fridge:seal door:hub comes:rattle
02_n2 heavy:lift lands:land foot:pad
02_n3 sister:jar opens:pop jam:cloth
02_n4 stopwatch:button tests:page week:page
02_o1 ten:button
02_n5 midnight:page
02_n6 before:page after:page asleep:cloth
02_n7 concert:cheer birthday:swish mosquito:swish
02_n8 hands:cloth pockets:pouch jokes:page

02_n9 july:pop
03_n1 day:page plans:button
03_n2 stuck:seat lift:lift out:land turn:ball round:pad
03_n3 tree:rattle throw:swish away:page running:run
03_n4 carry:seat up:step third:step second:seat zero:land

03_n6 newspaper:page cut:button hide:cloth bed:seat tries:button paper:rip
03_n7 building:tap wheel:hub spanner:hub bolt:button twice:button
03_n8 stage:tap jokes:laugh
03_r1 hit:swish
03_n9 laugh:laugh jump:pouch pockets:cloth
04_n1 first:button fair:crowd arm:land bear:cloth

04_n2 laughs:laugh hands:pouch
04_n3 clap:power three:seat lands:land@.5 candyfloss:cloth
04_n4 claps:cheer best:applause
04_n5 carrying:step bear:pouch roll:ball
04_n6 inside:seat looking:rattle sauce:ball
04_n7 drop:land run:run clap:dry clap2:dry clap3:dry down:dry
04_n8 cube:splash
04_n9 climbs:seal window:pad hat:drip van:hub
04_y1 $:drip
04_n10 rule:page
05_n1 show:crowd chairs:seat pockets:pouch
05_r1 jam:jar $:laugh
05_n2 love:laugh end:crowd claps:cheer ida:applause bell:drip
05_n3 rosie:applause you:cloth

05_n5 waits:applause
05_r2 bad:seat
05_b1 no:cloth
05_n6 swings:seat run:run
05_n7 spider:pop
05_n8 come:step back:step dark:seal ticket:page chair:seat crossed:page
05_n9 midnight:button saved:seat
06_n1 last:button sit:pad steps:cloth everybody:crowd
06_o1 know:page
06_o2 seconds:cloth strong:tap
06_n2 up:step run:run
06_n3 stage:seat quiet:button
06_n4 wheel:hub cabin:seat
06_n5 falls:land@.72 grass:cloth bolt:hub
06_n6 spanner:hub wheel:lift turns:rattle leaves:wheel
07_n1 rolls:wheel gate:hub cabins:wheel swinging:seat people:crowd
07_n2 street:wheel bottom:hub
07_o1 tons:run rolls:wheel
07_b1 omar:step
07_n3 watch:cloth
07_n4 minute:button run:run wheel:wheel
07_n5 post:hub sign:rip shouting:crowd wait:wheel
07_n6 cabin:hub hands:cloth clapping:applause
07_n7 clap:power jump:swish front:land shoes:pad cut:pad street:wheel tower:hub past:wheel lake:pad stops:land
07_n8 leaning:lift open:jar
07_n9 roll:wheel strikes:bell
07_n10 go:cloth clap:power catch:land push:wheel back:pad hill:wheel tower:hub stone:pad steps:land
07_n11 climb:step out:button another:button door:button swings:seal shoes:swish street:pad
07_n12 run:run hundred:step steps:step lean:cloth catch:pouch arm:cloth ledge:pad

07_n14 street:crowd
07_n15 let:seat
07_n16 street:crowd shaking:cloth ida:step reaches:step pulls:pouch both:land in:pad
08_n1 fix:button
08_n2 mosquito:swish bear:cloth pockets:pouch she:jar opens:pop
08_n3 pull:lift you:splash@.1 lake:hub@.4
08_n4 bear:pouch
08_n5 people:crowd ticket:page chair:seat name:page jam:laugh

08_n7 hands:pouch pockets:cloth
08_n8 clapping:power world:cheer hats:swish curtain:rattle again:page
08_n9 over:seat still:dry clapping:dry
08_r1 you:dry stop:dry now:dry
08_b1 no:dry
08_n10 so:applause seconds:cloth
"""

def first():
    # Picture contact at 24% of the opening insert, within spoken clap.
    return max(.4, .24*at("c01_n1","and"))

def spots():
    for row in filter(str.strip,ACTIONS.splitlines()):
        key,*items = row.split()
        for item in items:
            item,_,late = item.partition('@')      # sound@.4 = .4 s after the word
            word,name = item.split(':')
            w,number = re.fullmatch(r'([^0-9]+)([0-9]?)',word).groups()
            t = first() if w=='$first' else at('c'+key,w,int(number or 1)-1)
            yield t+float(late or 0),name,at("c"+key,"and") if key=="07_n9" else at("c"+key,"$")

def holds():
    yield first()-.4, first()
    for k,w,end in [
        ('01_n4','zero','01_n4 open'),('02_b1','','02_n9'),
        ('03_n9','stop','04_n1'),('05_n5','stops','05_r2'),
        ('05_n9','for','06_n1'),('07_o2','','07_n7'),
        ('07_n8','zero','07_n8 leaning'),('07_b2','','07_n14'),
        ('07_o3','','07_n16'),('08_n2','sorry','08_n2 then')]:
        line,*word=end.split()
        yield at('c'+k,w),at('c'+line,*word)

# recording, playback percent, lowpass, max duration, relative level
FX = {
 'dry':('hand_catch',91,4900,.21,1.85),
 'bloom':('hit_soft',66,340,.42,1.03),
 'grit':('cloth_move',84,2400,.39,.48),
 'wood':('wood_rattle',61,1100,.94,.87),
 'iron':('metal_creak',66,820,.85,.56),
 'bell':('ship_bell',68,1950,1.85,.96),
 'lift':('metal_creak',77,1300,.73,.82),
 'hub':('click_metal',54,1850,.39,1.02),
 'button':('click_metal',107,3500,.18,.78),
 'land':('hit_soft',81,1400,.44,1.22),
 'pad':('step_floor_one',92,2400,.36,.86),
 'step':('step_floor_one',105,3000,.36,.85),
 'run':('step_floor_run',107,2300,.82,.86),
 'tap':('door_knock',110,2000,.24,.82),
 'seat':('door_creak',87,1480,.46,.68),
 'seal':('door_creak',106,2100,.48,.81),
 'jar':('door_creak',138,2600,.24,.8),
 'cloth':('cloth_move',95,3800,.46,.69),
 'pouch':('cloth_move',79,2900,.55,1),
 'page':('paper_page',100,3000,.44,.71),
 'rip':('paper_rip',89,2700,.47,.93),
 'swish':('net_swish',92,3100,.42,.72),
 'rattle':('wood_rattle',106,3000,.53,.91),
 'ball':('ball_roll',86,1500,.66,.86),
 'cat':('cat_meow',97,2800,.61,.64),
 'pop':('pop_soft',87,2700,.29,.89),
 'splash':('splash_big',82,2300,1.12,1.02),
 'drip':('water_plop',102,2400,.24,.49),
 'crowd':('bed_crowd_room',100,1550,.97,.22),
 'laugh':('crowd_laugh',101,2100,.86,.53),
 'cheer':('applause_big',99,2300,1.63,.73),
 'applause':('applause_small',99,1900,1.09,.48),
}


@lru_cache(None)
def source(name):
    if name in ('power','wheel'):
        layers = ('dry','bloom','grit') if name=='power' else ('wood','iron')
        parts = [source(k) for k in layers]
        y = np.zeros((max(map(len,parts)),2),'f')
        for x in parts:
            y[:len(x)] += x
        return y
    key,speed,cut,length,level = FX[name]
    x = resample_poly(audio.recording(key)[:round(SR*length*speed/100)],100,speed,axis=0)
    x = sosfilt(butter(4,[108,cut],fs=SR,btype='bandpass',output='sos'),x,axis=0).astype('f')
    onset = np.flatnonzero(abs(x).max(axis=1)>.08*abs(x).max())[0]
    x = x[max(0,onset-96):]
    audio.fade(x,.002)
    n = min(len(x)//3,round(.09*SR))
    x[-n:] *= np.linspace(1,0,n)[:,None]
    return x*min(.022*level/audio.rms(x),.17/abs(x).max())

def design(m,offset=0,score=True,effects=True):
    m.voice *= .93
    atmosphere(m,offset)
    if score:
        music(m,offset)
    m.beds *= .702
    if effects:
        for t,name,end in spots():
            if offset-2<t<offset+len(m.voice)/SR:
                x = source(name)
                if name=="wheel" and end-t < len(x)/SR:
                    x = audio.fade(x[:round((end-t)*SR)].copy(),.035)
                m.add(m.foley,t-offset,.72*x)
                if t>=offset:
                    m.cues.append((round(t,4),name))
    for left,right in holds():
        i,j = round((left-offset)*SR),round((right-offset)*SR)
        n = round(.055*SR)
        lo,hi = max(0,i-n),min(len(m.voice),j+n)
        if hi>lo:
            k = np.arange(lo,hi)
            gain = np.maximum(0,np.maximum(i-k,k-j))/n
            for bus in (m.foley,m.beds):
                bus[lo:hi] *= (np.where(k>=j,1,gain) if right==first() else gain)[:,None]


_original = getattr(audio.Mix.write,'_ts_original',audio.Mix.write)


def write(m,key):
    if film.current().dir == F.dir:
        design(m)
    return _original(m,key)


if F.dir == Path(__file__).resolve().parent:
    write._ts_original = _original
    audio.Mix.write = write

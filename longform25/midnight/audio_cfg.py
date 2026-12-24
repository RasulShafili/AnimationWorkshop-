"""Midnight. All times in seconds, relative to a shot or locked line."""
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pipeline"))
from filmkit import audio, core, film

try:
    film.current()
except RuntimeError:
    film.load(HERE)
F = film.current()
R = core.registry()
L = R.lines
from filmkit.lib import M, A, SL, K
SHOTS = {s.action:s for s in R.shots}
CUES = {}
GAINS = {k:v*1.4 for k,v in dict(
    bamboo_knock=.009, metal_creak=.006, wood_rattle=.008, paper_page=.006,
    paper_rustle=.006, crunch_eat=.007, broom_sweep=.004, car_door=.009,
    engine_run=.006, hit_soft=.015, door_creak=.006, net_swish=.006,
    click_metal=.009, whoosh_low=.009, car_skid=.006, crowd_cheer=.005,
    hand_catch=.009, siren_far=.005, car_horn=.004, bed_birds=.005,
    step_snow_walk=.006, phone_buzz=.006, heartbeat=.007, body_fall=.013,
    wind_gust=.009, door_close_wood=.011, keys_jingle=.004, plate_set=.004,
    camera_shutter=.005, ice_crack=.007, sneeze=.006, finger_snap=.007,
    gate_metal_creak=.006, crowd_laugh=.003, wings_flap=.004,
    rumble_low=.009, sword_shing=.005, slam_heavy=.011).items()}


def spot(key, sound, t=0., length=.65):
    s = SHOTS[key]
    assert 0 <= t < s.duration and sound in GAINS, (key,t,s.duration)
    CUES.setdefault(key,[]).append((sound,t/s.duration,length))


def word(line, token, n=0):
    return [a for a,_,w in L[line]["words"] if w.lower().strip(".,!?…")==token][n]


def on(line, token, sound, delay=0., length=.65, n=0):
    # Resolve again after a recut, including events that carry over a cut.
    when = word(line,token,n)+delay
    s = next(s for s in R.shots if s.start/F.fps <= when < s.stop/F.fps)
    spot(s.action,sound,when-s.start/F.fps,length)

BED_FILE = {k:("bed_wind_soft_01","bed_wind_soft")
            for k in ("room_day","room_night","room_hall","snow_air")}
BED_LEVEL = {k:v*1.5 for k,v in dict(
    room_day=.085, room_night=.065, room_hall=.115, snow_air=.115,
    bed_wind_soft=.17, bed_city=.14, bed_engine=.13, bed_crowd_room=.085,
    bed_crowd_out=.085, bed_rain=.23, wind_gust=.205, bed_storm=.21).items()}

import numpy as np
from scipy.signal import butter, sosfilt
import mn_kit as q

def location(s,prev):
    p=s.stage.split(':')[0][3:]
    if p in ('phone','list','watch'): return prev
    return dict(kitchen=('room_day',),hall=('room_hall','bed_crowd_room'),
        stairs=('room_night','party'),bedroom=('room_night',),
        porch=('snow_air',),street=('bed_wind_soft','bed_city'),
        park=('snow_air','bed_crowd_out'),checkout=('room_day','bed_crowd_room'))[p]

BED={}
BED_LEVEL['party']=.085
BED_FILE['party']=('bed_crowd_room_01','bed_crowd_room')
switch=word('c07_n4','off')
def beds(m):
    from itertools import groupby
    prev=('room_day',)
    plan=[]
    for s in R.shots:
        prev=location(s,prev)
        plan.append((prev,s))
    for names,group in groupby(plan,lambda x:x[0]):
        shots=[s for _,s in group]
        a=max(0,shots[0].start/F.fps-.18)
        b=min(len(m.voice)/audio.SR,shots[-1].stop/F.fps+.18)
        for j,name in enumerate(names):
            x=audio.loop(audio.recording(BED_FILE.get(name,(None,name))[1],ambient=True),round((b-a)*audio.SR))
            if j:
                x=sosfilt(butter(2,340 if name=='party' else 1350,fs=audio.SR,output='sos'),x,axis=0).astype('f')
            x*= (.033,.016)[j]*BED_LEVEL[name]/max(audio.rms(x),1e-6)
            if name=='bed_crowd_room' and b>switch:
                i=max(0,round((switch-a)*audio.SR))
                x[i:]*=.24
                n=min(len(x)-i,round(.18*audio.SR))
                x[i:i+n]*=np.linspace(1/.24,1,n)[:,None]
            m.add(m.beds,a,audio.fade(x,.36))

GAINS.update({k:v*1.4 for k,v in dict(cloth_move=.005,coin_flip=.005,coin_drop=.005,
    bell_ring=.005,bike_bell=.006,ship_bell=.006,dog_bark=.005,pop_soft=.006,
    step_floor_run=.006,step_floor_one=.005,phone_message=.004,board_flip=.006,
    lock=.009,marker=.005,tick=.005,murmur=.005,puff=.007,sputter=.006,
    rubber=.006,latch=.007,ringback=.004).items()})

def beat(key,name,u=.1,d=.5):
    spot(key,name,SHOTS[key].duration*u,d)

def at(t,name,d):
    s=next(s for s in R.shots if s.start/F.fps<=t<s.stop/F.fps)
    spot(s.action,name,t-s.start/F.fps,d)

for k in ('mn007','mn041','mb60','c05_n6_1','c08_n3_1'):
    spot(k,'lock',.79,.097)
on('c04_n5','why','lock',-.04,.097)

for n,name in {
  1:'plate_set',3:'paper_rustle',4:'net_swish',5:'cloth_move',8:'paper_page',9:'bamboo_knock',
  10:'cloth_move',11:'tick',13:'latch',14:'paper_page',15:'paper_rustle',16:'cloth_move',
  18:'marker',20:'metal_creak',22:'latch',25:'pop_soft',28:'cloth_move',
  31:'latch',32:'bell_ring',33:'hand_catch',34:'hand_catch',35:'latch',
  36:'car_door',39:'metal_creak',40:'tick',42:'paper_page',43:'coin_flip',
  45:'bamboo_knock',47:'latch',51:'paper_rustle',53:'hand_catch',54:'step_floor_run',
  55:'cloth_move',56:'coin_flip',57:'wind_gust',59:'step_snow_walk',64:'phone_message',
  65:'latch',68:'wings_flap',69:'bamboo_knock',72:'bamboo_knock',
  73:'paper_rustle',74:'crunch_eat',75:'bell_ring',76:'dog_bark',78:'paper_page',
  79:'paper_rustle',80:'crowd_laugh',81:'wind_gust',83:'paper_page',84:'coin_flip',
  85:'hand_catch',88:'latch',89:'paper_page',90:'cloth_move',91:'paper_page',92:'wind_gust',
  93:'phone_buzz',96:'marker',97:'latch',98:'hand_catch',100:'paper_page',103:'wood_rattle',
  104:'paper_rustle',105:'paper_page',107:'crowd_laugh',109:'dog_bark',110:'coin_flip'
}.items():
    beat(f'mn{n:03}' if n<57 else f'mb{n}',name,.09,.12 if name in ('tick','latch') else .78)
beat('mn047','rubber',.28,.24)
on('c02_n9','milk','sputter',0,.32)
on('c03_n2','one','net_swish',.04,.23)
for token,name in zip('sign bin bus all four of them'.split(),['bike_bell','ship_bell','hit_soft']+['puff']*4):
    on('c03_n2',token,name,0,.14 if name=='puff' else .35)
beat('mb66','phone_message',.32,.24)
beat('mb67','sneeze',.56,.75)
for k,name,u,d in [
 ('c05_n1_2','cloth_move',.2,.5),('c05_n1_3','crowd_cheer',.1,1),
 ('c05_n2_1','camera_shutter',.12,.4),('c05_n2_3','cloth_move',.15,.4),
 ('c05_n7_1','latch',.57,.14),('c05_n7_2','marker',.08,.43),('c05_n7_2','marker',.5,.43),
 ('c06_n3_1','cloth_move',.35,.5),('c06_n3_2','hand_catch',.2,.22),
 ('c06_n5_2','cloth_move',.12,.42),('c06_n6_2','wind_gust',.1,1.1),
 ('c06_n8_2','phone_buzz',.29,.25),('c06_n8_3','marker',0,.42),('c06_n8_3','marker',.56,.5),
 ('mn7_n1_1','paper_rustle',.15,.6),('mn7_n1_2','paper_page',.1,.8),
 ('mn7_n2_1','step_floor_one',.2,.4),('mn7_n2_2','cloth_move',.23,.4),
 ('mn7_n3_1','metal_creak',.23,.58),('mn7_b1_1','cloth_move',.2,.4),
 ('mn7_n8_1','paper_rustle',.15,1.1),('mn7_n9_0','paper_rustle',.03,.82),
 ('mn7_n14_1','crowd_laugh',.08,1.7),
 ('c08_n1_1','plate_set',.1,.36),('c08_b1_2','rubber',.2,.28),
 ('c08_n2_3','tick',.57,.12),('c08_n4_1','phone_buzz',.02,.95),
 ('c08_n5_1','plate_set',.15,.4),('c08_n5_2','hit_soft',.45,.3),
 ('c08_n6_1','tick',.1,.12),('c08_n6_2','bamboo_knock',.24,.19),
 ('c08_n6_3','dog_bark',.4,.4),('c08_n8_2','cloth_move',.25,.5),
 ('c08_n9_1','ringback',.05,.7),('c08_n9_1','ringback',.58,.7),('c08_n9_2','latch',0,.1)]:
    beat(k,name,u,d)
for k,u in [('c06_n4_1',.01),('c06_n4_2',.01),('c06_n5_1',.01),('c06_n6_3',.41),('c06_n7_2',.01)]:
    beat(k,'bell_ring',u,.78)
on('c06_n6','door','door_close_wood',-.07,.44)
at(switch,'latch',.13)
on('c07_n5','jumps','hit_soft',0,.29)
for number,t in q.count_cues().items():
    if number: at(t,'murmur' if number>3 else 'tick',.46 if number>3 else .12)
on('c07_n13','mouth','rubber',-.09,.25)
on('c07_n14','fall','body_fall',.57,.48)

SOURCE=dict(cloth_move='net_swish',step_floor_run='step_snow_walk',step_floor_one='hand_catch',lock='click_metal',marker='broom_sweep',tick='bamboo_knock',
    murmur='bed_crowd_room',puff='step_snow_walk',sputter='splat',
    rubber='metal_creak',latch='click_metal',ringback='phone_message')

def effect(m,name,start,duration,gain):
    source=SOURCE.get(name,name)
    x=audio.recording(source,int(name=='latch'))
    n=round(audio.SR*duration)
    if name=='murmur':
        i=int(start*audio.SR)%max(1,len(x)-n)
        x=sosfilt(butter(2,730,fs=audio.SR,output='sos'),x[i:i+n],axis=0).astype('f')
    else:
        peak=np.argmax(abs(x).max(axis=1))
        i=max(0,min(peak-round(.012*audio.SR),len(x)-n))
        if name in ('bell_ring','phone_buzz','crowd_laugh','crowd_cheer','paper_rustle','wind_gust','marker'):
            i=0
        x=x[i:i+n]
    y=x*min(gain/max(audio.rms(x),1e-6),.18/max(float(abs(x).max()),1e-6))
    m.add(m.foley,start,audio.fade(y,.125 if name=='murmur' else .006))
    m.cues.append((round(start,3),name))

def holds():
    yield L['c05_n3']['t0'],L['c05_n7']['t0']
    yield L['c06_n7']['t1'],L['c06_n8']['t0']
    yield q.count_cues()[3],L['c07_n10']['t0']
    yield L['c07_n11']['t0'],word('c07_n14','laugh')

def shape(m):
    beds(m)
    for a,b in holds():
        i,j=round(a*audio.SR),round(b*audio.SR)
        n=round(.24*audio.SR)
        m.beds[i-n:i]*=np.linspace(1,0,n)[:,None]
        m.beds[i:j]=0
        m.beds[j:j+n]*=np.linspace(0,1,n)[:,None]

_write=getattr(audio.Mix.write,'_mn_original',audio.Mix.write)
def write(m,key):
    shape(m)
    underscore(m)
    # Calibrated on the locked Midnight dialogue before 24-bit quantization.
    original=audio.ff
    def trimmed(args):
        if 'pcm_s24le' in args and '-af' in args:
            args=list(args)
            args[args.index('-af')+1]+=',volume=0.13dB'
        return original(args)
    try:
        audio.ff=trimmed
        return _write(m,key)
    finally:
        audio.ff=original

if __name__!='__main__' and F.dir==HERE:
    write._mn_original=_write
    audio.Mix.write=write
    audio.Mix.effect=effect

def underscore(m):
    """Music-box phrases of film.toml ("tune"), after the silences; none in the first or last 5 s."""
    end=len(m.voice)/audio.SR-5
    for p in F.cfg['audio']['score']:
        start=L[p['first']]['t0']; stop=min(L[p['last']]['t1']+.3,end)
        assert start>=5
        kept=[n for i,n in enumerate(p['tune']) if n and start+i*1.12+1.08<=stop]
        if len(kept)<sum(map(bool,p['tune'])): print('tune cut',p['first'],len(kept),flush=True)
        m.score(start,stop,[n or None for n in p['tune']])

def audit():
    """Run python3 audio_cfg.py after fk . audio. Measure without remixing."""
    import json
    import wave
    import numpy as np
    from scipy.io import wavfile
    from scipy.signal import butter, sosfilt, welch
    sr, raw = wavfile.read(F.out / "audio_premaster.wav", mmap=True)
    assert sr == audio.SR and len(raw) == round(R.shots[-1].stop*sr/F.fps)
    cues = sorted([round(s.start/F.fps+t*s.duration, 3), name]
                  for s in R.shots for name, t, _ in CUES.get(s.action,()))
    assert cues == json.loads((F.out / "audio_cues.json").read_text())
    from collections import Counter
    print("placements",dict(Counter(s.line["id"][:3] for s in R.shots for _ in CUES.get(s.action,()))))
    assert sum(name=="lock" for _,name in cues)==6
    margins = {}
    mastered = []
    assert json.loads((F.out / "words.json").read_text()) == [
        w for line in R.lines.values() for w in line["words"]]
    voice = np.zeros(len(raw), np.float32)
    for line in R.lines.values():
        i = round(line["t0"]*sr)
        x = audio.voice_clip(HERE / F.cfg["timeline"]["vo_dir"] / (line["id"]+".wav"))
        voice[i:i+len(x)] += x
    voice *= min(1., .89/np.max(abs(voice)))

    def db(x):
        return round(float(20*np.log10(max(1e-6, float(x)))), 1)

    def level(x):
        return db(audio.rms(x))

    with wave.open(str(F.out / "audio.wav")) as master:
        assert (master.getframerate(), master.getsampwidth(), master.getnchannels()) == (sr, 3, 2)
        assert abs(master.getnframes()-len(raw)) < sr/100
        for name, line in R.lines.items():
            i, j = [round(line[t]*sr) for t in ("t0", "t1")]
            v = voice[i:j]
            bg = raw[i:j] - v[:, None]
            active = sosfilt(butter(1, 10, fs=sr, output="sos"), abs(v)) * 29 > .55
            assert active.any(), name
            master.setpos(i)
            data = np.frombuffer(master.readframes(j-i), np.uint8).reshape(-1, 3)
            x = (data @ np.array([1, 256, 65536], np.int32) + 8388608) % 16777216 - 8388608
            x = x.astype(np.float32)/8388608
            margins[name] = level(v[active])-level(bg[active])
            mastered.append(level(x))
            print("line", name, level(v[active]), level(bg[active]), level(x), db(max(abs(x.max()), abs(x.min()))))
    worst = min(margins,key=margins.get)
    print("lines",len(margins),"min voice margin",worst,round(margins[worst],1),"master RMS",min(mastered),max(mastered))
    index = json.loads((audio.lib().parent/"index.json").read_text())
    sources = {x["name"]:x["files"] for x in index["sounds"]}
    used = {SOURCE.get(name,name) for _,name in cues}
    used.update(BED_FILE.get(k,(None,k))[1] for names in BED.values() for k in names)
    assert all(f["source"].isdigit() for k in used for f in sources[k])
    print("recorded categories",len(used),"events",len(cues))
    # Power by frequency band and 100 ms RMS curves, without the voices.
    for key in ("mn007","mn050","mb61","c05_o3_1","c06_n6_3","mn7_n4_0","mn7_n7_0","mn7_n9_0","mn7_n11_0","mn7_n14_0"):
        shot = SHOTS[key]
        trigger = next((t*shot.duration for name,t,d in CUES.get(key,()) if name!="whoosh_low"),.25)
        i = round((shot.start/F.fps+max(0,trigger-.25))*sr)
        bg = raw[i:i+2*sr]-voice[i:i+2*sr, None]
        freq, power = welch(bg.mean(axis=1), sr, nperseg=4096)
        bands = [db(np.sqrt(power[(freq>=lo)&(freq<hi)].sum()*freq[1]))
                 for lo, hi in ((0,250),(250,4000),(4000,24001))]
        print(key, bands, ' '.join(str(round(level(x))) for x in np.split(bg, 20)))
    for a,b in holds():
        i,j = round(a*sr),round(b*sr)
        bg = raw[i:j]-voice[i:j,None]
        for t,name in cues:
            if a-.9<t<b:
                assert name in ("tick","paper_rustle","lock","rubber","murmur","bell_ring"), name
                bg[max(0,round((t-a-.002)*sr)):max(0,round((t-a+1.11)*sr))]=0
        assert not bg.any(), (a,b,level(bg))
        print("hold",round(b-a,2),"s")
    blocks = raw[:len(raw)//480*480].reshape(-1, 960)
    quiet = (blocks.max(axis=1)<.0001) & (blocks.min(axis=1)>-.0001)
    edges = np.flatnonzero(np.diff(np.r_[False, quiet, False])).reshape(-1, 2)
    print("holes below -80 dBFS >=100 ms", [(int(i)/100, int(j)/100) for i,j in edges if j-i>=10])


if __name__ == "__main__":
    audit()

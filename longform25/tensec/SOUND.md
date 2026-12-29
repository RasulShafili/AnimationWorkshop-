# Ten Seconds | Bellwater

Use the usual `longform25/pipeline/fk tensec audio` once picture is locked.
The film module layers the mix once at Mix.write. Empty notes arrays bypass the
stock score player. Run from the workspace root to inspect just midnight.

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/tensec"); import audio_cfg as a; m=audio.Mix(10); a.design(m,a.at("c07_n9")); print(sorted(m.cues))'
```

## Cue map

All 99 real lines match the flat word stream. ACTIONS uses line ID without
initial c and word with optional occurrence number. $ means final word release.
The first clap is inside 0.26–0.62 at 0.400 s, the earliest possible after
400 ms of silence on both backing buses. The opening shot's 24% contact
estimates 0.365 s. Keep the gap if the picture changes.

The six activations combine hand_catch_01 with low hit_soft and cloth.
Four c04_n7 retries use the identical hand alone. The last show expands through
applause_big then returns to dry hands. The rim pairs slowed wood_rattle with
filtered metal_creak for at most 925 ms, clipped to line end or the c07_n9
clock cut. A single slowed ship_bell_01 hits “strikes” at 526.26 s.
No ticking, buzzes, hums, liquid pours, alarms or sustained roll.
Crowd is a short low-level spot only. Owner exclusions override SOUND_PLAN.

Bellwater is D4 A4 F#4 E4 | B4 F#4 E4 D4 on beats 0 1.5 2 3 | 5 6 7.5 9.
274 attacks use the repo's decaying piano partials. Short plucks in c01–03,
slower solo felt in c05–06, octave support in c07 and gentle returns in c08.
The final phrase ends before the second question. Holds in audio_cfg mute
both buses while speech continues. All eleven intervals tested sample-zero.

## Measurements before mastering

20 s in-memory blocks through 682 s (timeline 681.99 s), all vo16 lengths
checked, Filmkit sidechain reset each block. Active RMS dBFS at envelope >.55
was −22.48 voice, −48.00 music plus air, −48.03 foley. Absolute peaks
0.7601, 0.0569, 0.1224 respectively. 249 foley placements.

Air keeps only room_day phase. A smooth magnitude curve removes recorded
tones and zeros bins below 130 Hz. Tested after speech ducking with speech
and music muted and foley isolated away. Each channel used consecutive
1 s Hann FFTs at 48 kHz. Compare each bin against mean power 2–10 Hz
either side. Strongest minimum over four consecutive windows was +5.14 dB.
Zero sustained peaks above +10 dB. Integrated power below 90 Hz was
−64.98 dB relative to total air power including fades and ducking.
This measures the air bus only. No listening pass, finished picture sync
review or mastered export was performed.

## Reproduce from the workspace root

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B - <<'PY'
from filmkit import film,audio
f=film.load("longform25/tensec")
import numpy as np,json
from scipy.signal import sosfilt,butter
from scipy.fft import rfft
from scipy.ndimage import uniform_filter1d
audio.data()
import audio_cfg as a
print(audio.Mix.write==a.write)
doc=json.loads((f.out/'global.json').read_text())
S=audio.SR
power=np.zeros(3); count=0; peaks=np.zeros(3); prev=[]; worst=0; low=total=0; hits=0
for o in range(0,682,20):
 m=audio.Mix(min(20,682-o))
 for l in doc['lines']:
    if l['t0']<o+20 and l['t1']>o:
        x=audio.voice_clip(f.dir/'vo16'/(l['id']+'.wav'))
        assert abs(len(x)/S-l['t1']+l['t0'])<=1/S
        m.say(l['t0']-o,x)
 a.design(m,o)
 hits+=sum(not k.startswith('Bellwater') for t,k in m.cues)
 for u,v in a.holds():
    for bus in (m.beds,m.foley):
        assert not bus[max(0,round((u-o)*S)):max(0,round((v-o)*S))].any()
 env=np.minimum(1,29*sosfilt(butter(1,10,fs=S,output='sos'),abs(m.voice)))
 active=env>.55;count+=active.sum()
 m.beds*=1-.553*env[:,None];m.foley*=1-.40*env[:,None]
 for i,x in enumerate([m.voice,m.beds,m.foley]):
    peaks[i]=max(peaks[i],abs(x).max())
    power[i]+=np.square(x[active]).sum(dtype='d')/(1 if i==0 else 2)
 m.beds.fill(0);m.voice.fill(0);m.foley.fill(0)
 a.design(m,o,score=False,effects=False)
 m.beds*=1-.553*env[:,None]
 for x in m.beds.reshape(-1,S,2):
    p=abs(rfft(x*np.hanning(S)[:,None],axis=0))**2
    low+=p[:90].sum(); total+=p.sum()
    avg=(uniform_filter1d(p,21,axis=0)*21-uniform_filter1d(p,3,axis=0)*3)/18
    prev.append(np.where(p>1e-12,p/np.maximum(avg,1e-15),0))
    if len(prev)==4:
        worst=max(worst,np.min(prev,axis=0).max());prev.pop(0)
print(hits,peaks,10*np.log10(power/count),10*np.log10(worst),10*np.log10(low/total))
PY
```

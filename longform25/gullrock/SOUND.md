# Gull Rock sound

From the workspace root, inspect a window around 212 in memory.

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/gullrock"); import audio_cfg as a; m=audio.Mix(12); a.design(m,1216); print(sorted(m.cues))'
```

For the lead's full build once shots exist and RAM is available, use `longform25/pipeline/fk longform25/gullrock audio` outside the helper memory cap. The default buses are empty. Filmkit loads audio_cfg, whose Mix.write hook adds design once before ducking and mastering. Calling design manually and then writing that mix would double the cues. The review command above omits VO. The measurement command below includes it.

## Counting home

F4 E4 A4 G4 D4 E4 F4. First a falling half step, then a reach up and a lower answer. The lamp, garden, knitting, door rehearsal, breakfast and race get successively one through six notes. No score from the end of the race phrase through the fog. In c12 the first six attacks follow One, Click, Click, Click, ten, eleven. The slow recount has only mechanical clicks on fifty and eighty. The last F waits 56.19 s after eleven and lands at 1221.528 on twelve. Arthur's thirteen adds C5 at 1247.488. The full warm phrase starts at 1297.518 when Arthur remembers to open the door himself. No score under the final question.

The click is the first 94 ms of click_metal_01, ramped at both ends. All 23 placements use the same sample before ducking. Follow the distinguishing word of each number for the digits. Badge references, the empty yard's zero, Holt's childhood count and Rosie's Three have no click. Arthur's single press is delayed from the description to his number. The 150 ms edge fades affect added sound only.

## Holds in seconds

| Anchor | Start | Resume |
|---|---:|---:|
| c01_n2 oil to Arthur | 12.34 | 13.50 |
| c07_n8 including lead-in | 564.87 | 567.87 |
| after c07_w2 | 584.29 | 585.14 |
| after c08_w2 through the look | 691.65 | 697.08 |
| c09_n5 isn't | 745.45 | 747.26 |
| after c10_n5 | 850.29 | 851.12 |
| c10_n7 | 867.93 | 876.54 |
| c12_n6 | 1120.53 | 1126.58 |
| c12_n11 | 1167.21 | 1169.66 |
| c12_w3 after the short F | 1222.01 | 1223.38 |
| before and through c13_r1 | 1360.22 | 1363.57 |

## Picture and listening pass

ACTIONS omits the c prefix. A word selects its first occurrence. A contact can repeat with *count/spacing and shift by @seconds. PLACES crossfades environments. The slide starts .18 s before each new chapter and catches .18 s into it except c13, which opens freely. Confirm these against the final edits.

- Check the hook strain, remembered squeak, oil pause and c08 return. Listen for distant gulls and whether the pedal rattle and pitched door squeak read as a swan.
- Check the same three shoe contacts at both doors. Match the twelve scarf turns, four pairs of socks, toaster, pan clinks and sponge sweeps to hands.
- Check rain loops and speech clarity through c09–11. Confirm rubble precedes water, the hand crank fits the three-second beam, and the low creak with cloth reads as tension. The kitchen pan and rescue signal use a slowed plate. The clock uses a lowered ship bell.
- Check on phone and headphones that clicks stay distinct from consonants, the recalled count feels slow, 212 rings briefly before quiet, and the higher 213 and warm door phrase remain audible. Confirm the opening and ending music balance by ear.

## Numeric review

58 contiguous windows up to 24 s. Active RMS uses Filmkit's speech mask and ducking. Voice peak stays below .89 so no voice trim is needed. The spectrum is a coarse left-channel FFT energy check with edges near 152, 1500 and 6000 Hz. No mastering or picture required.

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
export PYTHONPATH=longform25/pipeline; python3 -B - <<'PY'
from filmkit import film,audio
film.load('longform25/gullrock')
import audio_cfg as a
import numpy as np,json
from scipy.signal import butter,sosfilt
S=a.SR
W=json.load(open(a.F.out/'words.json'))
print('words',len(W),sum(any(abs(t-w[0])<.0001 for w in W) for k,t in a.clicks()),flush=True)
P=np.zeros(3); N=0; peak=np.zeros(4); B=np.zeros((3,4)); seen=0
db=lambda x:np.round(10*np.log10(x),2)
assert len(list(a.notes()))==36 and len(list(a.spots()))==464
assert audio.data()["CUES"] == {} and audio.Mix.write == a.write
for off in range(0,1371,24):
 m=audio.Mix(min(24,a.timeline['total']-off))
 for k,l in a.L.items():
  if l['t1']>off and l['t0']<off+24:
   m.say(l['t0']-off,audio.voice_clip(a.F.dir/'vo16'/(k+'.wav')))
 a.design(m,off)
 seen+=sum(not n.startswith(('bed ','home ')) for t,n in m.cues)
 for l,r in a.holds():
  i,j=max(0,round((l-off)*S)),min(len(m.voice),round((r-off)*S))
  if i<j: assert not (m.beds[i:j].any() or m.foley[i:j].any())
 sc=np.minimum(1,29*sosfilt(butter(1,10,fs=S,output='sos'),abs(m.voice)))
 m.beds*= (1-.553*sc[:,None])
 m.foley*= (1-.40*sc[:,None])
 active=sc>.55;N+=active.sum()
 for j,x in enumerate((m.voice[:,None],m.beds,m.foley)):
  P[j]+=np.sum(x[active]**2,dtype=float)/x.shape[1]
  peak[j]=max(peak[j],abs(x).max())
  h=abs(np.fft.rfft(x[:len(x)//4096*4096,0].reshape(-1,4096),axis=1))**2
  B[j]+= [v.sum() for v in np.split(h,[13,128,512],axis=1)]
 peak[3]=max(peak[3],abs(m.voice[:,None]+m.beds+m.foley).max())
 if off%360==0: print(off,db(P/N),flush=True)
print(seen,db(P/N),db(peak**2),np.round(B/B.sum(axis=1)[:,None]*100,2))
print([(k,round(audio.rms(v),4)) for k in a.ROOMS if (v:=a.source(k)) is not None])
PY
```

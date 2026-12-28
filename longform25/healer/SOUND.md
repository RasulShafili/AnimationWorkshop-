# Healer v4 sound

Filmkit loads audio_cfg through audio.data() during fk audio. Empty BED and CUES disable automatic shot sounds. The TOML score has empty stock notes and specifies the word, prefix length and articulation for each custom phrase. Like Gull Rock, a film-local Mix.write hook calls design once before ducking. Never write a manually designed preview mix through that hook. It would double the design and trim VO twice. The .932 voice trim is in memory only.

## Giving

D4 A4 F♯4 E4 B4 A4 E4 D4. The fifth opens outward, then the melody comes down in steps. The first statement waits for “six” in c01_n7. The phrase loses its last note at each cost milestone. Pike leaves seven, Rosie's fever six, the sleeping places five, the couple four, Nia three, the viral video two. No music in c06 or the first part of c07. At c07_n12 soft piano and box alternate across the stereo field.

| Word | Start s | Voice |
|---|---:|---|
| jumps | 486.815 | piano |
| hand | 488.255 | box |
| hand | 488.675 | piano |
| hand | 489.215 | box |
| down | 489.855 | piano |
| riverbank | 490.655 | box |
| lighting | 492.215 | piano |
| candles | 492.475 | box |

One note on “tiny”, then space for the yawn. Piano returns in c07_n15. The last phrase ends before c08_n8, leaving surf under the question.

## Contacts

ACTIONS keys omit the initial c. Word numbers select occurrences, e.g. grabs2. $ means final word release. Only secondary beats such as drum strokes use relative intervals. Each line uses its own slice of words.json, checked against real global.json. A mismatch stops the design. The stair pair and recall both place the same warm D4 left then right on fixed/husband's and stairs/husband. The two intervals differ by 40 ms following VO. TOUCH has a 74 ms attack, one pitch and a decaying tail. No TOUCH on Ben's own knee. Key releases are anymore, up, Ivy, stands and jumps. Match the animation to these words. The grabs in c07_n9 land at 468.005, 469.185, 470.905 and 474.125 s including “takes”.

## Holds

Both added buses fade for 95 ms outside each interval. VO remains audible. Rounded seconds shown for the current read.

| Line | From | Through |
|---|---:|---:|
| c01_n5 | 27.810 | 29.280 |
| c02_b1 | 103.390 | 105.890 |
| c05_n3 | 267.010 | 268.070 |
| c05_n7 | 293.315 | 297.425 |
| c06_b1 | 341.925 | 346.035 |
| c06_n6 | 353.615 | 355.205 |
| c07_b2 | 464.895 | 467.805 |
| before c07_n14 | 498.335 | 499.595 |
| c08_n5 | 540.155 | 544.325 |

## Review

From workspace root, run this in memory. It measures Filmkit's active speech RMS in dBFS before loudnorm. Expected approximately −22.43 / −48.12 / −48.11, 257 effects, 117 music attacks. Window boundaries reset the 10 Hz sidechain. Full-film mastering and listening against the finished cut remain with the lead.

```bash
ulimit -v 1500000
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B - <<'PY'
from filmkit import film,audio
film.load("longform25/healer")
import audio_cfg as a, numpy as np
import json
from scipy.signal import butter,sosfilt
S=audio.SR
g=json.loads((a.F.out/'global.json').read_text())
power=np.zeros(3); total=0; peak=0; hits=0
for start in range(0,int(np.ceil(g['total'])),30):
 m=audio.Mix(min(30,g['total']-start))
 for r in g['lines']:
  if r['t0']<start+30 and r['t1']>start:
   m.say(r['t0']-start,audio.voice_clip(a.F.dir/'vo16'/(r['id']+'.wav')))
 a.design(m,start)
 for l,h in a.holds():
  for x in (m.foley,m.beds):
   assert not x[max(0,round((l-start)*S)):max(0,round((h-start)*S))].any()
 hits+=sum(' ' not in n for _,n in m.cues)
 peak=max(peak,abs(m.voice).max())
 sc=np.minimum(1,29*sosfilt(butter(1,10,fs=S,output='sos'),abs(m.voice)).astype('f'))
 mask=sc>.55
 total+=mask.sum()
 p=np.array([np.sum((x[mask]*(1-d*sc[mask,None]))**2,dtype=float)/x.shape[1] for x,d in [(m.voice[:,None],0),(m.beds,.553),(m.foley,.4)]])
 power+=p
 assert np.isfinite(p).all()
 del m,x
power[0]*=min(1,.89/peak)**2
print('active',10*np.log10(power/total),peak,hits)
assert hits==len(list(a.spots()))==257
assert len(list(a.holds()))==9
assert len(list(a.notes()))==117
assert not any(a.at("c06_n1")<=t<a.at("c07_n12") for t,*_ in a.notes())
PY
```

## Adaptation of SOUND_PLAN

Piano and music box only. Heartbeats replace the monitor alarm, mechanical clicks replace device pings, and bowl contacts replace soup movement. No pours, beeps, choir, strings or sourced music. Crowd bed RMS is about .0011 before trim and ducking. Parrot, snore and group yawn are Foley approximations from chirp, sweep and layered intake. Surf is continuous instead of seven isolated laps. The plan's incidental gestures are condensed. Omar's VO stays clean without filtering or echo.

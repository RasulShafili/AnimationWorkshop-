# Lunchchef sound

Run `longform25/pipeline/fk longform25/lunchchef audio` after the shot registry covers the full timeline and the lead has room for the full stereo mix. The helper verified the timeline in windows up to 24 seconds. The scoped build was blocked, so rebuild before using the WAV. For a short window check from the workspace root use

```bash
ulimit -v 1500000
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/lunchchef"); import audio_cfg as a; m=audio.Mix(16); a.design(m,1123); print(m.cues)'
```

The filmkit write hook adds everything once before normal voice ducking and mastering. Stock notes arrays stay empty. Edit the first tune in film.toml to change every occurrence. Use the existing real out/global.json and its word triples. In audio_cfg.py, at() selects the first matching word. CONTACTS rows use action numbers from shots_c*.py and offsets in local seconds or percentages of shot duration. spots() adds shutter, word and stair events. design(m, offset) renders into an empty Mix starting at that absolute second. Cue log times are global, including when reviewing a window.

## Friendship

D4 A4 F♯4 E4 | B4 A4 C♯4 E4 D4. Long third syllable, a pause after the fourth, then the answer drops below home before resolving. Filmkit harmonic synthesis supplies a soft struck piano tone. Sustained partials and seven slightly detuned voices stand in for humming.

- c02_n3 “hummed” at 72.97, low solo. c02_n4 “humming” at 76.47, group in the upper octave. The last solo D meets the first group D.
- c03_n5 and c04_n6 play the phrase at the label maker and the wedding news.
- c05_b2 minus 4.65 beats at .75 s per beat. Four notes only. The E dies at Ben's entrance.
- c06 through c08 have no music. c09_n2's funny music is implied visually. c09_n5 “say” gets just the opening D. c10 stays bare.
- c11_n4 plays all nine notes. c12_n6 “laugh” gets four, c12_n9 “bench” answers with five slightly right of centre. Leave the confession and Omar's speech clear. The final five seconds are score-free.

## Holds

All added sound fades out over .17 s before each start and back in over .17 s after each end. VO stays intact. These are the five silent spans on the sound-design buses, in seconds.

| Start | End | Current interval |
|---|---|---|
| c05_b2 final word end | c05_n3 + .60 | 391.13–393.89 |
| c07_n10 start | c07_o1 start, including all c07_n11 | 636.59–647.46 |
| c10_b2 start | c10_n11 start | 979.90–985.87 |
| c11_n1 start | c11_n1 “spoon” | 995.22–1001.96 |
| c12_n3 start | c12_n5 “rings” | 1124.24–1137.21 |

## Picture pass

- The plucked variations start at c02_n9, c03_n6 and c04_n1. Each rearranges the house theme for 10.56, 11.11 and 12.43 seconds respectively. The first crosses the chapter cut. The warm reprise runs from c13_n6 through c13_n10 (1240.88–1286.67), four statements with thinning bass under the last. The score ends 5.24 seconds before picture end.
- The overlay rolls at chapter starts 2–10 and 13, catches at +.20 and opens by +.40. The night kitchen slats are stationary. The ball leaves the foot at +.42 and breaks each pane at +1.09. The keeper takes the rebound at +.20. The four door catches use normalized travel. Steam follows the taste clock at 1.52 seconds plus the actor’s start offset.
- The grey weeks have no score. The clock, machine and buckles use dry mechanical recordings. Telephone calls vibrate. The onion strokes use the blade’s sine cycle. The microphone rubs its clip, then squeaks on the word in c10_n10.
- Gus gets one clink after the hold. The stand lifts its spoons in one seeded stereo swell. The two staircase shots of Gus share a half tread. Grubb takes eleven steps, Ben nine. Train bed and track contacts recede before the platform hold. A second distant pass follows the call.
- Food and sink work use dry contacts only. Window break uses a fracture with staggered metal fragments. Sleeper breath uses filtered air, the wing flutter is sped up, and the microphone uses a short pitched metal creak. Check these approximations, the hum, the train and the last chord by ear on the built WAV.

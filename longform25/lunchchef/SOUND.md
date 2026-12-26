# Lunchchef sound

Run `longform25/pipeline/fk longform25/lunchchef audio` after the shot registry covers the full timeline and the lead has room for the full stereo mix. The helper test used small windows. For a shot-free check from the workspace root use

```bash
ulimit -v 1500000
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=longform25/pipeline
python3 -B -c 'from filmkit import film,audio; film.load("longform25/lunchchef"); import audio_cfg as a; m=audio.Mix(16); a.design(m,1123); print(m.cues)'
```

The filmkit write hook adds everything once before normal voice ducking and mastering. Stock notes arrays stay empty. Edit the first tune in film.toml to change every occurrence. Use the existing real out/global.json and its word triples. In audio_cfg.py, at() selects the first matching word. Offsets in spots() are seconds. design(m, offset) renders into an empty Mix starting at that absolute second. Cue log times are global, including when reviewing a window.

## Friendship

D4 A4 F♯4 E4 | B4 A4 C♯4 E4 D4. Long third syllable, a pause after the fourth, then the answer drops below home before resolving. Filmkit harmonic synthesis supplies a soft struck piano tone. Sustained partials and seven slightly detuned voices stand in for humming.

- c02_n3 “hummed” at 72.97, low solo. c02_n4 “humming” at 76.47, group in the upper octave. The last solo D meets the first group D.
- c03_n5 and c04_n6 play the phrase at the label maker and the wedding news.
- c05_b2 minus 4.65 beats at .75 s per beat. Four notes only. The E dies at Ben's entrance.
- c06 through c08 have no music. c09_n2's funny music is implied visually. c09_n5 “say” gets just the opening D. c10 stays bare.
- c11_n4 plays all nine notes. c12_n6 “laugh” gets four, c12_n9 “bench” answers with five slightly right of centre. Leave the confession and Omar's speech clear. First and last minutes are score-free.

## Holds

All added sound fades out over .17 s before each start and back in over .17 s after each end. VO stays intact. These are the five silent spans on the sound-design buses, in seconds.

| Start | End | Current interval |
|---|---|---|
| c05_b2 final word end | c05_n3 + .60 | 391.13–393.89 |
| c07_n10 start | c07_o1 start, including all c07_n11 | 636.59–647.46 |
| c10_b2 start | c10_n11 start | 979.90–985.87 |
| c11_n1 start | c11_n1 “spoon” | 995.22–1001.96 |
| c12_n3 start | c12_n5 “rings” | 1124.24–1137.21 |

## Picture and human listening pass

- Confirm each .4 s hatch transition ends on the new chapter's first line. Rattle and metal catch begin .40 and .19 s before it. Remove any absent transition from spots().
- Match the steam hiss to the chest release. The bite anchors usually allow .4 s. Nine pitches use one recording. No breath for empty soup or cake. Check the high wasp hiss and the low sad one on small speakers.
- Check the four doors and label press/tape against Omar's hand. Spoon uses plate and metal transients. Verify c11_n1's first clink .05 s after “spoon” stays delicate.
- Dex's pocket starts ten cloth and softened mechanical clicks in c11_n3. Check the build into the melody. Calls use a vibration, including c12_n5 at “rings” + .04. Listen for a convincing train in c12_n8 and c13_n6. It combines engine ambience and paired low rattles.
- Listen for synthetic hum quality, melody audibility under narration, crowd intelligibility, distracting loops, first and last minute tone and master pumping in the holds. Adjust FX and ROOM levels before mastering again. No liquid effects, alarms or electronic pips.

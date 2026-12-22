# nlD report: c07 and c08 of longform25/nolook

## Ready
- `shots_c07.py`: 21 lines, 47 shots. `shots_c08.py`: 9 lines, 19 shots. Every storyboard row is a shot.
- Motion QA at stride 1: 0 hits on all 66 shots, all run on the real-voice timeline of 21:49. Waivers with their reasons are in WAIVE at the top of both files.
- 4 frames of every shot looked at beside its line; strips of 7 frames for 11 fast shots of c07 and 5 of c08.
- Dialogue shots (b1 m1 m2 o1 b2 / r1 b1) checked with the real voices of 21:49, and with lines 40 % longer and shorter.
- The cut c06_n10_02 -> c07_n1_01 is clean: the pilot walks in from the right. (nlC had left this one open.)

## How to use
    cd longform25/nolook
    ulimit -v 1500000; PYTHONPATH=../pipeline:. FK_WORKERS=1 python3 -m filmkit . qa --stride 1 --shots c07_n15 c08_r1
    # crowd shots (c07 n4_01 n8 n10_02 n11, c08 n2) take 30 to 95 s each: one or two per call
- Times come from `when(s, "word", fallback)`; no fixed frame numbers. After new voices: qa and look again.
- `research/durable/nlD_tools/`: preview and QA scripts (written for a link folder in /tmp/nld, change the paths) and my sheets.
  sheet_1 to 9 = 4 frames per shot (5 and 6 were drawn before the real voices), strips = neighbouring frames (c07 before the last fixes).

## Choices
- c07_n2: ladder, radio man with Ben's jump, rope insert, so that the picture fits the word.
- c07_m1 is one shot (filmkit keeps a speaker for the whole line). The eye insert is painted in overlay(), the closer camera in move().
- c07_n15 is too short for three shots: the catch opens c07_n16.
- c07_n13_03: Rosie sees Ben on purpose, that is why he drops (flying=False there).
- No nl_*.py was changed.

## For the lead
- film.toml: a longer gap after c07_n9 (silence before the jump) and after c07_n15 (she lets go) would help both moments.
- c07 takes stage_ots, stage_mic and move from the kit's repeat helper, the same as c01_n5. If c01_n5 changes, look at c07_n3 again.

## Not verified
- No sound, no rendered video, no playback at real speed: only stills and strips.
- If nl_fest*.py changes after 21:41, look at the crowd shots again.

## Weak shots, honestly
- c07_n11_01: baby close-up, 2.8 s with only eyes and dummy moving.
- c07_n2_01: only the top of the fire ladder is in the picture.
- c07_b2: the bubble's tail passes close to Ben's raised hand.
- c07_o1: the tail ends at the back of Omar's head, because the umbrella fills his other side (waived).
- c07_n16_02: the pair is hidden behind the tower for about a quarter of a second.
- c07_n6_01: both hands on the microphone are drawn the same, the handover is a swap.
- c08_r1: Rosie's bubble tail passes just above Ben's hair; the pine is only a tip.
- c08_n5_02: the three masked cats have no drawn eyes on their masks; all cats have the same orange fur.
- c08_n2_01: Mister Alder lifts only one arm (the other has the crutch), at the picture's edge.
- c08_n2_03: the crowd flap reads mainly in the front rows; first frame takes 5 to 8 s to draw.

## Missing
- Nothing from the storyboard. No render, audio, assemble, package or commit (as ordered).

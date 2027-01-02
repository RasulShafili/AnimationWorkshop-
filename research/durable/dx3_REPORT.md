# Daisy repair handoff · dx3

Ready for the lead's render. All 100 shots in c03–c05 inspected.
Changes in longform25/daisy/
- shots_c03.py — grouped dialogue, light, three chalk sweeps, staggered pupils, writing 36,
  opening case, desk and bin continuity, evening pot and matching pickup.
- shots_c04.py — seat contact and gaze, earlier hesitant HAND lift, ruler without scarf,
  shoulder pat with rebound, window light and lower bubble tail.
- shots_c05.py — PUSH gate and bar, Crow's gaze to the clock, smaller bend relative to hands,
  Dot's tail, continuous dropped kerb and intact yellow stub.
- dy_things.py — optional ins_pot40(night=True) and ins_bend(compact=True).
  Both default to False. No other film needs changes.
- research/durable/dx3.md tracks every shot and decisions.

Three-line example from the workspace root
```sh
ulimit -v 1500000; export FK_WORKERS=2
python3 longform25/pipeline/dupshots.py longform25/daisy
longform25/pipeline/fk longform25/daisy qa --shots c03 c04 c05 --workers 1 --stride 1 --out /tmp/dx3_recheck
```

Checked
- Ran fk qa in sequential batches with the flags above. 46 + 34 + 20 shots.
  Fixed c03_n3_02 sliding and reach, c03_n8_02 head edge. Reran edits, zero remaining hits.
- Retained c05_n5_02 POP waiver for two deliberate cuts between Crow and the entire class.
  Six-frame strips on both cuts show separate casts. No new waivers.
- dupshots.py gave 374 shots, 0 shown more than once.
- Used single-process draft helpers and six-frame strips. Inspected all 17 fk sheet -n 3 pages
  from fresh quarter-size samples in /tmp/dx3qa_stills/sheets and revisited changed rows.
- Sign reads in the first, middle and last samples of its 4.37-second shot.
  The dawn gap already showed the low chair and knees. Kept the kit's HAND framing.

Limits
- c03_n3_02 shows the ends of three sweeps in match cuts. The cut rhythm needs playback review.
- c04_c2_01 tail meets the lower ear/cheek boundary in the extreme close-up.
- c05_n5_01 leaves Crow behind as the camera follows his gaze. I chose 3:10 for after school.
- c05_n8_01 keeps the seated faces and pencil in close-up. Feet are outside the crop.
- No film render, audio, playback, assembly or package. Final motion and sound sync unverified.

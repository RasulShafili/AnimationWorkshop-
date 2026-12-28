# heB · Secret cures and the price of empty beds
Draft report, render verification pending.
- Authored longform25/healer/shots_c03.py and shots_c04.py. No shared source edits.
- 21 + 23 storyboard actions. Timing from words.json via q.word and Filmkit line cues.
- Work log research/durable/heB.md. No assembly, audio or uploads.
- Usage from the workspace root, each command after the previous finishes
```sh
ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/healer qa --shots c03 c04 --stride 1 --workers 1
longform25/pipeline/fk longform25/healer sheet --shots c03 c04 -n 3
```
- Used sequential Python core.render_frame for three drafts per shot and seven adjacent frames per fast movement.
- Ran fk qa --shots in stride-1 batches, retested corrections at zero hits with documented exceptions.
- c03_11 uses AIR for three linked hops. c04 exempts patients in beds, POV cut to gloves and cart travel metadata. X.push_rolling uses one walk clock.
- Cast warnings c03_n7 and c04_o1 are intentional. The one pack is on the counter or trolley.
- c03_n7 uses a bowl wipe over the lift for “soup” because Filmkit holds each picture for 1.6 s minimum. Omar arrives but does not lift Ben by the hood.
- c03_n10 uses the shared shin insert, a discarded boot and a lace. No boot-removal closeup.
- c03_n12 and c04_n2 use the shared soup cup in place of a silver ladle. The trophy is on the counter when revealed.
- In c03_n13 the nurse and cook play in the aisle. c04_a1 keeps the service badge pinned and lowers the drawing.
- c04_n8 shows the two gloved hands rising in turn. The fingers are already inside. Voss takes down the sign without a pen cap insert.
- c04_n9 uses the calendar as an insert, then the shoes and puppet. Check the final audio timing with the lead.

# heC · Friday night and the queue
Work in progress. See heC.md for the last confirmed batch.
- Authored longform25/healer/shots_c05.py and shots_c06.py. No shared source edits.
- 22 + 29 storyboard actions. Filmkit splits three longer holds into two shots apiece.
- Words come from he_kit.timing and q.word, matched to global.json. No absolute animation frames.
- Run from the workspace root, one command at a time.
```sh
ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/healer qa --shots c05 c06 --stride 1 --workers 1
longform25/pipeline/fk longform25/healer sheet --shots c05 c06 -n 3
```
- Used sequential core.render_frame drafts, fk qa --shots, free -m, fk render --shots ... --workers 1 --no-overview and fk sheet.
- Log and per-action checklist in research/durable/heC.md. Review JPGs in out/sheets and temporary /tmp/heC*.jpg.
- c05 reviewed all rendered shots. Reaction holds use one motion clock through Filmkit splits.
- c05_n2 uses a simplified mirrored phone preview. Show puppets differ between the wide and screen.
- c05_n3 shows Amara hearing the alarm downstairs. The doctor is offscreen.
- c05_n4 glove warning expected as Ben removes the left one. The right glove stays on.
- c05_n5 uses shared TOUCH and BREATH. The mask and pillow change scale on the dialogue cut.
- c05_n8 laptop review uses a stylized replay of other patients. c05_n9 sleeps beside screen, keyboard below crop.
- c06_n2–4 compress queue visits. Ben stands. The paper-cut visitor uses HICCUP dressed in a suit. Parrot woman uses WIFE.
- Ben reaches for the bonnet, not the mirror. The clock stays on a post. Rosie pushes the gate a short distance.
- c06_n6 uses X.catch_head and a palm insert. c06_n7 uses a light cycle, c06_n8 the shared BEDS view.
- Omar slides the stack onto a tray and folds his arms. No pillow adjustment. Old gloves already on Ben when Rosie knits.
- c06_r2 uses core.speaking across two shots without a bubble. Filmkit locks dialogue bubbles to the whole line.
- c06_n10 runners track each bridge half using the set's fall and angle curve.
- No audio, film assembly, packaging or uploads. Lead should verify final mix and adjoining cuts.

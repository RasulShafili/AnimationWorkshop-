# Gull Rock c07 and c08 | grfE
Complete. All 66 shots rendered and reviewed.

Files edited under longform25/gullrock
- shots_c07.py covers cliff concealment, loaf and crumbs, laundry catch, expressions and the overhead sock drawer.
- shots_c08.py covers hands, rail and window contact, crag separation, two beds, the alarm clock, Holt and the childhood memory.
- gr_kit.py adds optional emo to push_wall and brace so the chapter can opt out of the original tear expression. Default unchanged.
- research/durable/grfE.md tracks all 66 shots.

Three-line example from the workspace root
```bash
ulimit -v 1500000; export FK_WORKERS=1
longform25/pipeline/fk longform25/gullrock qa --shots c07 c08 --stride 1 --workers 1
longform25/pipeline/fk longform25/gullrock sheet --shots c07 c08 -n 3
```

Checks
- Single-process temporary Python review scripts used filmkit and three samples per shot beside its line. Stock draft.py starts four workers.
- Reviewed 22 seven-frame strips, then checked the updated sleeve and hand again.
- fk qa --stride 1 --workers 1 passed both chapters. c07 had 3234 samples and c08 had 2529 including adjacent cuts. Rechecked 753 samples across ten shots after detail changes. No new waivers.
- fk render --shots c07 c08 --workers 1 selected 5759 frames.
- Single worker finished 5759/5759 in 1019 seconds despite wrapper exit 143. Reviewed 11 fk sheets and three rendered motion sheets.
- On resume, checked every registered frame for a readable 1920×1080 JPEG header and end marker. All passed. Neither chapter appears in qa_pending.txt.

Limits and handoff
- Check c07_n3 at phone size. The tiny bread pieces are deliberately subtle. In c08_w2 the eye shine starts on “Then” and is brief.
- Review sampled frames and motion strips. No continuous playback or audio sync review. JPEG checks did not decode every pixel.
- No chapter work outstanding. Full-film QA, audio and assembly remain with the lead.

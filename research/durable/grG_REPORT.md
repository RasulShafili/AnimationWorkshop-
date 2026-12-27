# grG • Gull Rock count and homecoming
Written in longform25/gullrock/shots_c12.py and shots_c13.py. No changes to shared code.
Filmkit imports both automatically. From the workspace root, for example
    ulimit -v 1500000
    export FK_WORKERS=1
    longform25/pipeline/fk longform25/gullrock sheet --shots c12 c13 -n 3

62 + 32 storyboard actions. Filmkit automatically divides c12_n19 into two shots.
Both use the same continuous push. Count changes come from gr_kit.CLICK and recorded words.
Progress, decisions and checks in research/durable/grG.md.
Drafted and inspected every action at three points, plus seven consecutive frames for selected movement.
Ran python3 /tmp/grG.py, /tmp/grGstrip.py and fk qa --shots in groups --stride 1 --workers 1.
Documented exceptions in the chapters include moving decks, ensemble edges, the prone trip,
the shared DOOR short step, sash projection and the passing boat behind the judge.
Stride-one QA passed all 95 timeline shots in 16 groups. Reran the three revised landing shots, zero hits.
Used exact IDs because the shared pending queue included other builders. No c12 or c13 IDs left pending.
Ran free -m before fk render --shots c12 and c13 separately --workers 1, then fk sheet -n 3.
Inspected 11 + 6 rendered sheets, plus the corrected landing and ffmpeg strips of the fall.
Verified 5971 + 2932 JPEGs in out/frames via filmkit frame_ok, none missing or invalid.
Use the new sheets beginning at c12_n1_01 and c13_n1_01. Older sheet files remain on disk.

Limitations for lead review
- c12_n3–5 cuts from shore to the swan, Arthur waves from the dock and Holt walks on the landing.
  No continuous boarding, uphill glimpse of Elsie, spiral staircase or raw palm detail.
- c12_n10 uses fog to reveal the group. Kevin appears with Tina in close views only.
- c12_n12 uses open sea for the memory. c12_n14 is a front view with Holt looking left.
- c12_n16 shows the tuba and owner together without the cap snag. c12_n18 simplifies the handoff.
- c13_n1–a1 uses a small boat group with supplies. They lean toward each other without embracing.
  Landing bubbles point to hair and hat above the speakers instead of crossing the listener’s eyes.
- c13_n4 shows the witness in the tram and his reenactment outside, includes blue sleeves but omits the bench.
- c13_n7 uses the standard light platform and rowing boats. c13_n8–10 cuts from the window to breakfast.
  No continuous descent to the chair, coffee refill or reverse angle from the road.
- No movie playback, audio, assembly, packaging, upload or checks of other builders' chapters.

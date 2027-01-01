# sx6 · scared c08
Ready for lead review. Changed longform25/scared/shots_c08.py only in the film.
Progress and report in research/durable/sx6.md and sx6_REPORT.md.

- n1 has two carts, children, chair carriers and two full-foot stamps.
- n3/d1 and n4 move from mock anger to a small smile, then laughter.
- n5 has a carried chair, two pupils leaning together to make room, two seat pats and eight hands overhead.
- n6 matches the c03 spacing on the new street with neighbors waving in lit windows.
- n8/i1 and n9 show both parents, the baby, Ivy jumping and the dog leaning in.
- Mother steps outside across the cut. Both parents hold the blanket. Milo leads on the right throughout the return and knot insert.
- n10 has three door, dust and key reactions on the audio_cfg words knocked, door and three. The push continues across the cut.

Three-line example from workspace root
```sh
ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1 FK_WORKERS=1
longform25/pipeline/fk longform25/scared frames --to /tmp/sx6check 26475 27278 27540 27693
longform25/pipeline/fk longform25/scared qa --shots c08_n5 c08_n9_04 --workers 1 --stride 1 --out /tmp/sx6check/qa
```

Checked all 22 reviewed shots in stride-1 batches with zero remaining hits. Pending list empty.
New documented exceptions cover the cut to mother outside and neighbors clipped inside scrolling windows.
Inspected large fk frames, short adjacent strips and fresh filmkit.sheet.main JPGs with dialogue in /tmp/sx6s.
Use c08_n5_01.jpg for the latest seating and knot frames, superseding those rows on the earlier sheets.
Used serial previews instead of draft.py which starts four workers.
The pupils lean on their fixed seats. The mother crosses to the other side off camera.
No full render, audio playback, final assembly or actual YouTube overlay test. Untouched shots outside the batches were not recertified.

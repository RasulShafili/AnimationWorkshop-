Lunchchef c03 and c06 | lcfxB | ready for lead review
Edited longform25/lunchchef/{lc_kit,lc_things,shots_c03,shots_c06}.py and research/durable/lcfxB{,_REPORT}.md.
Example from the workspace root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    longform25/pipeline/fk longform25/lunchchef sheet --shots c03 c06 -n 3
Shared world() grey skin → warm hue saturation floor of .75 before tint. Reviewed c07_r1 and o1.
lc_things.taste optional over=None → f.taste(...,over=C.football(1)) matches field uniform.
c03_n3_01/03 dot → striped scowling wasp with moving wings, orbiting Omar on fridge.
c03_n6_02 summer park → bare riverbank, yellow leaves, occupied slatted bench.
c03_n6_03 flat watch bar → tapered wrist, ribbed cuff, hand and moving watch.
c03_n6_06 plain walk → raised chins and relaxed eyes under flashing FIRE lamp.
c03_n7_01–03 mixed outfits → orange numbered shirts and shorts, #1 still in kit at lunch.
c03_n7_04–05 misses → ball to face, three compressed frames, rebound, proud keeper with red ring and gloves.
c06_n8_03 shock → numb before and after the spoon.
c06_n9_01 summer window → snowy skyline and falling flakes behind hospital staff.
Other changes
c03_n1_03 Ben alone → Omar turns his gaze up to Ben in a two-shot.
c03_n2_03 repeated two-shot → closer on Ben yawning and tipping his head.
c03_n2_05 same bite framing → tighter sleeping reaction.
c03_n4_02 repeated two-shot → isolate Ben's angry glance.
c03_n9_01 bare table → pasta in front of seated Nia.
c03_n9_03 Ben's detached utensil → Nia’s mustard sleeve and grip, pasta on spoon.
c03_n9_04 standing bite → seated second helping, then cut to the chair confrontation.
c03_n10_03 static Dex → gestures toward empty chair.
c03_n10_04 pie slides by itself → Dex present and reaching as it slides.
c03_n11_05 empty wide → closer dusk phone conversation with mouth motion.
c06_b1/n2/n3/n4/n5/n7 generic downward glance → shared C.floor_look. Feet-only cut replaced by face.
Verification
leadsheet.py lunchchef OUT c03 or c06 -n 3 -c 6 -w 260 -p 1 plus focused drafts.
fk qa --shots c03 / c06 --stride 2 --workers 1, zero unresolved hits after corrections.
c03_n1_03 shares the existing distant diner LOOKALIKE waiver. Omar has glasses and a larger build.
Initial cafeteria cache read failure cleared on rerun. Nia moved to the opposite seat to clear CUT_GONE.
fk stale --shots c03 c06 --workers 1 found 32 + 19 stale. Shared skin, hand and shirt fixes logged first.
fk render --shots <ids in lcfxB.md> --workers 1, 3,898 unique frames across those 51 shots.
One shell exited 143 while its render continued. Seven shots overlapped with a retry. Both runs finished.
fk stale --shots c03 c06 --workers 1 --all then found 0 stale and 0 missing across 78 shots at 4 samples each.
fk sheet as above. I reviewed all 13 pages, plus ffmpeg samples including 6148–6159, squash on 6150–6152.
fk qa --shots <our pending ids> --stride 1 --workers 1. Scoped by id because --pending included other helpers’ chapters.
Sparse boundary hits at 6762 cleared in the full four-shot n10 run. 0 unresolved, no c03/c06 entries in qa_pending.txt.
Limitations
Skin is keyed by colour. Similar warm props can hold more colour too. The wasp grazes the left frame edge.
The save compresses the keeper including his body. Nia stands between cuts. Dex gestures instead of pulling the chair.
The c06 tray stays in the pupil’s hands. The c06_n7 sheet shows an extra “Thank” in the transcript, audio unchecked.
No continuous playback, audio work, assembly or upload. No changes to other film folders.

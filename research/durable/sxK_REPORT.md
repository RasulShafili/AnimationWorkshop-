# sxK shared repairs for scared
Ready marker written after 1–4. All nine areas addressed.
Edited longform25/scared/sc_kit.py, sc_placesA.py, sc_placesB.py, sc_placesC.py and sc_people.py.
Created research/.scK_ready, research/durable/sxK.md and this report. sc_things.py needed no change.
No film render, chapter edits, audio or new waivers.

## Usage
    line(globals(),'c03_n12',KNOCK(12,still=True,transition='out'))
    f.on('JUNO',(1550,1095),night=True,d=-1)
    f.on('MILO',(920,1095),coat=False,torch=False)

Knock uses the three word onsets, 15 cm recoil, wood contact, moving plate and fine double dust ring.
In the pause after the third knock the arm lowers. All 12 contacts inspected in 1:1 crops.
Speech starts at 64 px, wraps up to three lines, scales down in tight spaces and checks registered and directly drawn heads.
Tail length capped at 1.2 head radii. Crowded frames with no safe slot can omit the bubble.
Night wash reduced, lamp/window pools and rim on principal f.on actors. Compared IFNation 0rHYKfTOsbQ at 2 s.
Hill has 304 houses plus street lights and a moving collapse edge. Ordinary tower has no lantern strings.
c07 now uses a bench, so the original single fountain stays. Optional fountain=False in live motion square.
Posters use rocket, fish, planet and football motifs. Mom has a rear bun. Nightwear overrides old explicit outfit colours.
c03_n11 adds two vacant plot widths between 12 and 8 when the chapter asks for holes [8,9].
It relies on the chapter sign at 2470 minus scroll. Numbered order and colours stay fixed, spacing varies for this walk.
Door 7 retains the scripted red to yellow change in the new town.

## Verification
Ran ulimit -v 1500000, OPENBLAS_NUM_THREADS=1, FK_WORKERS=2, serial filmkit.core.render_frame and PIL JPG sheets.
Ran longform25/pipeline/fk longform25/scared frames, sheet --out /tmp/sxKreview -n 3 and qa --shots ... --workers 1 --stride 1.
Used serial stills because draft.py forks four workers. Inspected full-scale strike crops /tmp/sxKfinal.jpg and action strips.
Checked kitchen, washing line, bedrooms, costumes, doors, school, bakery, square, hill, salt transition and dialogue samples.
Zero hits at stride 1 for all four knocks (402 frames), c03_n11 (396), c02_n7_05 n8_01 n9_01 m1_01 and c05_n1_01 (459).
Zero hits for c07_n9_01 n12_01 n13_01 (327), c01_i1 c04_j1 c06_b2 c08_i1 c03_j2 c05_m1 c07_y2 (794).
Pending split into 5 shots then fk qa --pending --workers 1 --stride 1 on remaining 6. Both passed.
Scanned 37 dialogue shots at coarse strides. Rechecked flagged shots at stride 1 including c05_o1 (211 frames clean).
Did not inspect every frame or every downstream use of shared art. Other helpers are editing chapters concurrently.
No final video, sound sync, or full-film stride 1 claim. Recheck after final chapter integration.

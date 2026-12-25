# Owner 2026-12-25: "strong mom has many errors, check it". Lead's own check, 3 big frames per shot.
SHARED (kit/cast)
- S1 Mom front/turned, arms up: hair only a cap, sides gone -> looks like a man. Needs shoulder hair in every view.
- S2 Mom's raised arms cross her cheeks/eyes -> draw arms behind the head / elbows wider.
- S3 her blink = half-closed lids, annoyed look -> full quick blink.
- S4 ball hands in close-ups -> real hands.
- S5 crack = thick polyline over people's legs; hole = flat polygon in front of the tower.
- S6 stones in front of the cafe door = neat brick wall -> rubble heap; floating door handle.
- S7 ticket cut off when half out of the pocket (174 176 177 180).
SHOTS
1-5 day, kitchen 2 s later sunset -> street in evening light | 5 car stays in the air after she checks it | 6 error window covers Ben's face | 10 face larger, real hand | 12 car magnet sits on Mom's head
24 newspaper transparent, nobody holds it, sunglasses under the eyes | 27 blank white board hides Ben | 28 chalk under the bubble | 30 medal without hand, jar cut
31-37 ten-year-old Mom = adult copy in the SAME house -> child look, other house | 32 dog through legs | 33-36 queue looks away from the door | 37 van: floating busts, no driver
38 finger to lips: arm broken | 141 fine | 142 ticket gone, crack over legs | 143 hole covers base | 144 crowd calm while the tower falls
147 Mom stands still, "runs the other way" | 148 runs over the hole | 151 | 152 firefighters cover Ben | 153 170 people in the hole half size | 158 167 bubble tail | 170 186 people walk through the firefighter | 188-190 his hands never open her fingers
C03: S8 beach crowd = stacked wall of heads standing in the sea (57 58 59 66 67 68 69) -> loose groups on the sand, by depth | 42 43 Ben's arm on the hip broken | 45 46 leaves = green discs like sunglasses | 50 driver faces us but the windscreen and road are BEHIND him -> bus interior to the rear | 54 arm over the cheek (S2) | 60 whale breath not visible, blowhole a black dot | 64 65 shoes stand upright like soles | 66 water patch blob | 68 splash crown in front of the whale
C04: S9 tickets stand upright / hang over the table edge (82-86 93 94 96 97 98) -> lie flat in perspective | 70 door brown, house door is teal | 72 73 stick with a wheel = unclear; ticket 1 before the machine exists | 82-86 number 31 sits outside the dark display | 82-86 man in yellow shirt a giant next to the queue | 85 bus seen from BEHIND slides sideways through the queue -> remove | 75 77 hand points instead of holding
C05: 99 badge "for my slow brother" floats in the air | 100 102 106 camera floats, no strap/hand | 102 white dash | 103 bubble tail 200 px long to a tiny Mom -> closer | 104 bubble covers her face | 107 peg arm + blue giant hand -> replace the shot | 109 110 Mom walks past the tower instead of hugging it | 112-114 water shoots through solid sand, oval void | 115 116 ice on her elbows, hands not visible, Rosie's arms stiff | 117 120 Rosie's sleeve red, hoodie is pink | 118 elbow flips up
C06: 122 125 blue box with upright tickets hangs next to the bed | 127 box unclear | 133 134 thumb = bare oval on the ticket (S4), S9 tickets upright
C06/C08: 135 pen through a bare oval | 137 138 door mat looks like sunglasses on a board, cuts the table; note stands upright | S10 free arm of every sitter bent behind the hip (134 135 192 193 195 201 202 203 209 212) -> hand on the table | 202 giant clock behind the chair | 205 brown slab = door (house door is teal); soup people do not smile | 208 209 ticket says "1, a piano" -> new ticket | 210 cupboard floats in front of the chairs and the window | 195 201 210 212 213 thumb = oval (S4)

## HANDOFF 2026-12-25 (before /clear): STATE = list done, NO film code changed yet, no job running
Order: shared S1-S10 first, then chapter by chapter; draft sheet after each; then one render.
Where things are:
- S1 hair: `lib_anime/la_cast.py` ~l.749 kind 'mom' (side locks `_hg(s*82..)`, `_hg(s*106..)`). Do NOT edit the lib (all finished films share it): override in strongmom `cast.py`/`sm_kit.py`.
- S2 arms: `hold()` in sm_kit.py (`arms_front=True`, `reach`); elbows can be set with `p['elbows'][side]`; hand targets from `P.palms()` (dx .207) and `P.edge()` in sm_places.py. S3 blink: `_mom_face`/`acting` in sm_kit.py, plus blink values in shots_c07 `shelter()`: half values give half lids, snap to 0/1.
- S4 hands: `point/palm/grip/fingers/ten/one_finger` in sm_kit.py; ticket thumb = the `q.oval(c,-24,-51,67,108..)` in shots_c07 `beside().gesture` (this clip rect is also S7).
- S5 crack/hole: shots_c07 `runner().split`, `collapse().cave`; sm_places `clocktower()` first lines. S6 rubble: clocktower 'open' brick rows at x 1410, door at 1490.
- S8 beach: sm_places `beach_crowd()` l.598, `citizen()` i 80-279. S9 flat tickets: c04 `kitchen().work`, `office().stamp`; c06. S10: `Frame.seat` in sm_kit.py.
- Shot actions: reveal_1-17 c01, clue_18-41 c02, friday_42-69 c03, service_70-98 c04, sc_99-139 c05/c06, sat_140-190 c07, sc_191-215 c08.
Tools: `python3 longform25/pipeline/draft.py longform25/strongmom OUT.jpg sat_140-150`; `python3 longform25/pipeline/gm.py strongmom OUTPREFIX [action prefixes]` = 3 rendered frames per shot, large (check paths inside).
After the fix: `fk finish --full-qa` in a systemd job, look at every changed shot LARGE against its line, copy the mp4 over the OLD FAULTY one in YouTube_uzun_videolar/strongmom, NOTES, memory, skill lesson, GitHub sync. Do not upload before the owner has watched it.
Then check giants, midnight, heavier for the same classes (ball hands, sitters' free arm, tickets, crowd walls).

Lunchchef c01 and c02 | lcfxA
Changed shots_c01.py and shots_c02.py only in film source. No shared edits.
How to check from the workspace root (one command at a time)
ulimit -v 1500000; export FK_WORKERS=2
longform25/pipeline/fk longform25/lunchchef qa --shots c01 c02 --stride 2 --workers 1
longform25/pipeline/fk longform25/lunchchef sheet --shots c01 c02 -n 3

Lead fixes
c01 n1_01 | legs and floor → four laughing dancers on flanking tables and a frontal worm.
c01 n1_03 | small smiles → open mouths, raised arms, staggered sways and one jumper.
c01 n4_01 | open aisle → twelve more pupils dancing in a winding line.
c01 n5_03/05 | glow over hand → removed second dish plume, C's grip and collar steam behind hand.
c01 n7_02 | dark banks → lit spectator rows, tear streaks and the soup pot.
c01 n7_04 | empty pitch → small rear-view Ben beside pot, lights spread across stands.
c01 n2_01 | pasted sign → chalkboard with wooden frame and chalk on side wall.
c02 n1_02–04 | snow and winter coat → autumn schoolyard, plain hoodie before first snow.
c02 n4_02 | distant static diners → six-view seated foreground, smiling eyes shut, heads sway together.

Additional review
c01 n1_02 | floor-heavy wide → tighter table banks and counter.
c01 n3_02 | hair clipped on laugh → more headroom on radiator grip.
c01 n4_04 | repeated wide sink → closer view of mop hand.
c01 n5_02 | mop lost amid furniture → framing shifted toward Ben.
c01 n5_04 | repeated medium → tighter cooking smile.
c02 n2_02 | dash in duty notice → slash between months.
c02 n3_03 | ordinary steam → dark smoke from scorched end of pot.
c02 n3_04 | flakes over utensils → snowy window with trees, fall clipped to panes.
c02 n4_01 | clock obscured sign → time advances over existing wall clock.
c02 n5_02 | clutter below hatch → tighter view through to dancing room.
c02 n5_03 | duplicate pot angle → closer look at beans after smoke clears.
c02 n5_04 | spoon cut off near pan → wider framing on scoop and mouth.
c02 n6_01–03 | similar angles → hatch contrast, Ben reaction, closer carton.
c02 n8_02 | fixed loaf → bread browns to match checked colour sample.
Existing visual jokes retained, including 2 + 2 = 5 and Ben on every lunch duty.

Ready for lead review
Ran leadsheet.py -n 3 -c 6 -w 260 -p 1 on both chapters, then targeted previews.
Verified B skin and C grip/shirts logs before rendering. No shared code changed here.
fk qa --shots in batches, stride 2, workers 1, all 64 shots clean after retests.
New FEET_OFF_FLOOR exceptions for c01_1/3 cover raised tabletops and jump.
Kept original chapter waivers. No whole-film pending or stride-1 pass in this assignment.
fk stale and render --shots --workers 1 --no-overview in batches. 13 c01 and 21 c02 shots redrawn.
Inspected fk sheet -n 3 from disk, all 11 pages plus one follow-up page.
Combined stale verification exited 143. Separate --all --shots c01 and c02 checks passed, four frames per shot, zero stale.
Verified JPEG headers for out/frames/00000.jpg through 04063.jpg, 1920x1080, largest 562999 bytes.
Weak points
The line dances in place. Distant stadium tears are tiny, so Dex carries the crying beat.
The sink hides the mop strings. Grubb's memory repeats a lemon angle. The handshake is stylised.
No continuous playback, audio, assembly or publishing. No other film touched.

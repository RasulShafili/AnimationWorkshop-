# lpB
- [x] Read kit, story, audit, pipeline and reports
- [x] c03 stills, renders, motion QA and four-frame review
- [x] c04 same checks
- [x] Report
Kit report absent at start. Using KIT and live sources. Word cues from out/words.json.
- [x] c03_n1_01  Sports day, bunting, ten kids in sacks; go 
- [x] c03_n1_02  Omar, pale, lifts a banana 
- [x] c03_n1_03  Three robbers in paper bags with badly cut eye holes, clerk's hands up 
- [x] c03_n2_01  The blue line crosses the city in hops: dot, dot, dot 
- [x] c03_n2_02  Ben hops past a frozen dog and a frozen juggler, still in the sack 
- [x] c03_n3_01  Six laces, three neat bows; Ben hops on the spot while tying 
- [x] c03_n3_02  Snap: the robbers run and fall like dominoes 
- [x] c03_n3_03  Ben hops over the line last, sack smoking 
- [x] c03_o1_01  Omar has run out of ideas 
- [x] c03_n4_01  Swimmers dive; Ben's first steps on the pool edge freeze everyone over the water 
- [x] c03_n4_02  Window cleaner hangs from floor nine by one finger, bucket water in the air; Ben drags a mattress under him, jogging 
- [x] c03_n4_04  Seven wet boys at the wall; Ben walks up, dry, hair neat 
- [x] c03_n5_01  Wall of forty-one ribbons: LAST 
- [x] c03_n5_02  Board: IF BEN LOSES 41 RACES... Class turns to Ben, he hides in his hood 
- [x] c03_n6_01  Fountain drops like glass beads, a frozen violinist; Ben jogs alone, very small 
- [x] c03_n6_02 Violin close
- [x] c03_n7_01  He jogs round the fountain biting a sandwich 
- [x] c03_n7_02  A pigeon mid-step; Ben talks to it, passing by three times 
- [x] c03_n7_03 Listener insert
- [x] c03_n8_01  Night stairs: Rosie in pyjamas, mouth wide in a yawn; Ben jogs on the step below 
- [x] c03_n8_02  Ben talks with his hands, jogging; the lamp light stands still on both 
- [x] c03_b1_01  Ben, almost whispering 
- [x] c03_n9_01  THE CLUE: Ben looks away; Rosie's eyes are a little wet, and in colour 
- [x] c03_n9_02  Snap: she ends the yawn, looks at him a little too long, goes up 
- [x] c03_n10_01  Melted sole drips; two clean shoes wait by the fountain, laces loose 
- [x] c03_n10_02  Ben laps the fountain, hops out of the old pair and into the new one without stopping 
- [x] c03_n10_03  He drops out of the frame; face on the pavement, legs still pedalling so the world stays stopped 
- [x] c03_n11_01  Two laces, one neat bow; the drops above still hang 
- [x] c03_n11_02 One lap ago
- [x] c04_n1_02  Ben runs backwards down the street, checking every face 
- [x] c04_n1_03  He waves a hand before a policeman, a mime, the pigeon. Nothing 
- [x] c04_n2_01  Sandwich on the fountain edge; a small round bite is missing 
- [x] c04_n2_02  Ben jogs and stares at the pigeon. The pigeon, one foot in the air, has not moved for a week 
- [x] c04_n3_01  A pram on two wheels halfway down the hill, mother reaching 
- [x] c04_n3_02  Ben, looking over his shoulder, pulls a yellow sign from its stand 
- [x] c04_n3_03  Sign wedged under the wheel; pram stops; baby laughs 
- [x] c04_n4_02  Ben last again, on his back, thumb up to Omar 
- [x] c04_n4_03  Pan from the pram's sign to the empty stand further up the street 
- [x] c04_n5_01  The sign, turned to us: CAREFUL! BIG HOLE 
- [x] c04_n6_01  Dot, 60, on a yellow post bike, whistling, waves to a cat 
- [x] c04_n6_02  From the hole: her front wheel comes closer 
- [x] c04_n7_01  Seen from behind a fence: the bike bell flies up, letters burst into the air like birds 
- [x] c04_n7_02  Dot sits on the kerb with her leg in a splint; Ben collects letters on his knees 
- [x] c04_p1_01  Dot, puzzled, not angry, pats his hand 
- [x] c04_n7b_01  Ben looks at the letters, not at her 
- [x] c04_n8_01  A muddy letter in his hand; the yellow sign reflects in a puddle 
- [x] c04_n9_01  He carries the sign back up the hill on his shoulder, alone 
n1 f3671 lane off track and similar to Omar. Shifted lanes and changed jersey. n3 f4176 Ben obscured Omar, shifted jump start.
Walk mask exceptions for lane 1 on the painted track and tram driver. c01 fixed by its author, normal fk resumed.
n3 f4005 corrected Ben elbow lean. n4 split cleaner and mattress to show both at readable size. n7 cut to bird for punchline.
n4 f4421 ground cut now uses run travel. n10 f5979 staggered landing behind pigeon. Added extra inserts n4, n6, n7, n11.
Parallel c02 added a lunch helper. Changed action to c03_lunch to avoid first-match registry collision.
n3 f4073 reframed clerk out of lace insert. n7 uses run foot trajectory under eating arms. n11 zoom raised to include knot.
Probe on 18 running poses found a shorter reach that fixes the mattress elbow. n5 frames 4558–4764 checked.
Matrix test and full QA passed mattress reach, fountain and pigeon. Shot n7 has one running pass then jog and reaction.
c03_b1 f5426 tail mirrored to speaking cheek. Previewed changed footwear and knot framing.
f5905 Ben behind basin in flight. Sorted by takeoff floor. f5939–5977 horizontal elbow exception.
Resume: 30 c03 shots on disk. Full c03 refresh started (/tmp/B3log), 2 workers.
c04_n1/n2 blocking drafted. All chapter actions use p4_ prefix.
All c04 rows drafted. Added c04_n1_03 test, c04_n4_03 pan, c04_n8_02 reaction and c04_n9_02 walk close-up. Preview needed.
- [x] c03_n4_03 mattress insert
- [x] c04_n1_01 search reaction
- [x] c04_n4_01 baby smile
- [x] c04_n8_02 shame
- [x] c04_n9_02 uphill close
c03 2501 frames refreshed. Five fk sheets reviewed (4 per shot). QA running. c04 first stills inspected for every shot.
c03 done. fk . qa --shots c03 --stride 1 --workers 1: 30 shots, 2503 including cut neighbours, 0 hits. c04 board back + turn, adjusted camera and lowered pat, reflection behind knees.
c04 eye pass on revisions done. Fixed depth of Dot brace, cheek side, bicycle wave, sign elbow and scan framing. Tram driver exception as c03. Widened Dot and letter. fk render c04 started /tmp/B4log. Sample QA retry exited 143, do full pass after render.
c04 all 1553 frames rendered (239s). Four-frame sheets and full stride 1 QA started.
All 22 c04 shots inspected in four-frame sheets. 6969 leaf covers CAREFUL, 7310 tail at cap and hand behind letter. Corrected depth, grip and pinned the speaker left in the chapter. Rerender n3_01 n3_02 n3_03 n4_01 n4_03 n5_01 n7_02 p1 n7b n8 after QA and proof.
First c04 full pass 22 shots, 1555 incl boundaries, 0 hits, 193s. Refinements above still need final pass.
11 revised shots rendered (761 frames), new sheets checked with four frames/shot. fk qa --shots from c04 pending IDs, stride 1, 767 with boundaries, zero hits. Checked all 4054 frame files nonempty.

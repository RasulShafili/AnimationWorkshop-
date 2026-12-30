# REVIEW giants, 0-150 s (package mp4 = out/recut/final.mp4, 9:10.6). Times = seconds in that file.
Verdict: strong first 35 s, then a slow family tour (36-72 s). Four cuts and six shots fix most of it. Nothing needs a new voice.

## Block by block (what is new / would I leave?)
| s | new in picture and story | leave? |
|---|---|---|
| 0-10 | shelf, watch as wall clock, curtain, butter, meatball: a new joke every 1.6-2.9 s | no. First frame crops the watch strap and matchbox, so Ben looks normal size for 2 s |
| 10-20 | huge Rosie, then Rosie beside a church | no |
| 20-30 | Mom + Dad, magnifying glass, forecast | no; the best gag in the opening |
| 30-35 | foot over the town, arrow in the foot | no; clear promise |
| 36-50 | birthday, then the door: 11 s (37.8-48.7) of brown board, Ben standing still | **YES, first exit.** Voice says "climb", he already stands there. "One thick line" and "one finger taller" tell the same fact twice |
| 50-62 | Dad sweats; lunch: 5 s of Ben beside sandwiches | maybe. "Mom gives you" and there is no Mom |
| 63-80 | splinter job, trick, "You said three!" | **maybe.** Idea good, picture wrong: splinter sticks in the SLEEVE; "only you can do" is said twice |
| 80-101 | pocket, tiny town, "because they're far away" | no; a joke the viewer understands and Ben does not |
| 101-118 | grass, town, Omar | small. "So you start walking. You walk for two hours" doubles; at 114-118 four seconds of Ben WITHOUT A HEAD |
| 118-131 | "small giant too!", the door flies off | no; best laugh |
| 131-139 | back in the giant kitchen to explain the strength | **maybe.** Only jump back in the opening, 7 s |
| 139-150 | piano, chair, feet on the floor | no; first real feeling |
Silence: only the planned one at 150-151. No restart, no "x days earlier".

## A. CUTS (parts of lines, best first; total -13.7 s, film 9:10.6 -> 8:56.8)
1. **c02_n1, last two sentences** "Rosie's marks go up like a ladder. Yours look like one thick line." -4.9 s
   Joint: "You climb onto the little step in front of it. | One finger taller than last year!"
   Later need: step (c08_n3) and measuring stay. Marks (c03_n7 "has pencil marks too", c08_n7 "one last line") stay visible for 1 s and behind Dad. "Ladder" in c03_n2 is a separate joke.
2. **c03_n4, "At home, you're the weakest one by far. Here,"** -4.1 s
   Joint: "...you get a bit strong. | Omar's mom asks you to move a chair."
   Later need: none; "weakest" is never said again, c07_n5 needs only "strongest in this town". The kitchen flashback shrinks from 5 to 3.5 s.
3. **c02_n4, last sentence** "Nobody else in the valley has hands this small." -3.1 s
   Joint: "When somebody has a splinter, they call you. | Rosie hates it."
   Later need: c07_n7 "your small hands" is carried by "one job that only you can do" + c01_n5. Also removes a faulty shot (c02_n4_02, splinter in Dad's sleeve).
4. **c02_n7, last sentence** "So you start walking." -1.7 s
   Joint: "...you want to see them big. | You walk for two hours." Later need: none.
recut.json (dry run: no cut inside a word; use it as it is, one frame later cuts "Rosie" and "You"):
`{"blocks": [[27,1342],[1488,2080],[2174,3015],[3066,4085],[4206,-1]], "picture": [[2062,2063,k] for k = 2063..2079, [2175,2176,2174], [3067,3068,3066]]}`
Write the 17 k-entries out: they hold the rope picture .57 s instead of flashing Dad's thumb; the other two avoid a one-frame flash.
Sound: three joints lie in quiet gaps. Cut 1 cuts the c02_n1 tune short and drops one chalk sound; cut 4 lands on the first note of the c03_n1 tune. Listen to these two.

## B. PICTURES (6 shots; scratch frames in giants_mock.jpg, code in giants_mock.py; film files untouched)
1. **c02_n5_02** (73.4): splinter tip is in Rosie's yellow cuff, Ben's foot hangs beside the thumb. Ben on the TABLE left of the hand, tip in the skin, blunt end in his hands: finger x 1130; splinter (1200,1032) angle -3.13; Ben (745,1235). Move the red patch to the tip (NOT in the mock).
2. **c02_n5_03** (76.9): same fault, Ben stands in the air. finger x 1000, Ben (700-60y,1240). This is the plant for the climax, so it must be clean.
3. **c03_n2_03** (114.1): headless Ben for 4.1 s. Draw the joke instead: Ben on top of a ladder, eye to eye with Rosie's giant face (stage gi_table:day+empty, cam 1190,640,1.05).
4. **c02_n3_01** (55.1): add Mom's big happy face behind the lunchbox, looking down at Ben (face 480,440,r300; Ben x 900; cam 1180,740,.86). Hold the camera: the drift pushes her out at the left. No scissors yet (c06_n3 reveals them).
5. **c02_n1_02** (37.8): Ben stands on the floor beside the planks and jumps up on "climb" (t 3.7-4.2 s); cam 1180,900,1.2. The mock only stands and jumps; give him a real step in.
6. **c01_n1_01** (0.0): cam (1400,820,1.75) -> (1180,745,1.15). Matchbox bed, whole watch at five o'clock and Ben are all in frame 0; he is still about 2/3 of the height.
After B: draft + motion QA for these six, drop the FEET_OFF_FLOOR waivers of c02_n5_02/03, THEN recut (it reads out/frames).

## C. DO NOT TOUCH
- 2-36 s as spoken: bedroom at five, meatball, church, magnifying glass, and the forecast with foot and arrow.
- "One finger taller" + "Dad's a terrible actor" (opens the plank question), "embarrassing" (c06_n5 needs it), "You said three! / I always say three" (climax).
- "Because they're far away" -> grass -> "people don't get any bigger"; "You're a small giant too!"; door and hen; piano; silence after "your feet touch the floor".
- Considered and left: doctor lines (4.3 s, but the best picture), Dad's round thumb at 51-53 s (odd for 2 s, and round hands are the owner's rule).

SCORE: present opening 7/10; after A + B 8.5/10 (my judgement, not measured).

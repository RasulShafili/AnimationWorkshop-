# Last Place — "What If You Were the Fastest Human but Always Came Last?"
Status 2026-12-22 12:55: owner APPROVED the story. Voices done (vo16). Build by helpers: research/durable/job_{lastsets,lpplaces,lpkit,lpA-lpD}.txt.
Lane: underestimated hero. 1,399 words, about 9:35. Both gates 0 FAIL. My favourite of the four.

## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| Who moves in the stopped world? | `c01_n6` | `c07_r1` | 75 |
| Who tied his shoelaces? | `c03_n11` | `c07_r2` | 78 |
| What happens when his legs give up? | `c01_n4` | `c07_n6` | 74 |
| How does he lose his best friend? | `c04_n9` | `c05_o1` | 53 |

## How it differs from Hidden Strength
Hidden: Ben PRETENDS to be weak, is hunted, a villain wants him. Here he never pretends: he really is last, because he was busy.
No villain, no hunt, no reward money. The engine is a mystery (someone else moves) and loneliness, not hiding.
It is also cheap to draw: about a third of the shots are a frozen plate with one or two moving people.

## Rules (keep them strict, viewers will test them)
1. Ben runs → the world stands. He rests → it goes on. Tired = it flickers.
2. Fast, not strong: one person at a time, or a trolley.
3. Only Ben can STOP the world. Once it is stopped, one runner (Ben or Rosie) is enough to hold it. Ben's own legs were the only ones on
   the Tuesday of c06: Rosie was asleep, so it started again (c07_r3).
4. People who are carried feel a hiccup and sit somewhere else.

## Critique as a bored 14-year-old → what was rewritten
- "If he can stop time, he can just rest and win" → the rule says resting starts the world (c01_n3), and he has 98 m to go after 18 km.
- "Another secret superhero" → the reason is a joke AND a logic puzzle, told by replaying the first race (0:57).
- "Why does he hide it?" → Mom at the window, one line, no dead parents.
- "The middle: rescue, rescue, rescue" → from 3:20 it is a mystery: bow, bite. Nobody is rescued for fun after c04.
- "Sister twist is obvious" → maybe, but her REASON is not ("I was waiting for you to tell me when I could answer").
- "Omar only appears for jokes" → he gets the only first place of his life, loses it, and saves people while frozen.
- Risk that stays: `:stop` scenes can look like a slideshow. Rules: camera always moves in parallax, hanging dust, Ben always in motion.

## Critic pass v3 (another writer) → what changed
- Hole: he says he still has 98 m to run, but running stops the world, so he could always win. → He WALKS them (70 s). "Running would be cheating" (c08).
- Hole: Rosie stood by for six hours and came only at the end. → She has been carrying people all the time; 50 of the 130 are hers. Planted in c01_n4.
- The climax now turns on the rule: his legs give up, he waits for the noise, and nothing falls (c07_n5–n6). Mirror of the warehouse.
- Hole: how do you tie the laces of somebody who is running? → spare shoes by the fountain, "one lap ago, they were fine".
- Ben now lies to Dot ("You say you don't know") and has to tell her in c08. Before, he paid nothing for it.
- Omar takes his trolley back on Saturday, so it is no surprise that he has it in the arena.
- He still comes last at the end. Winning with a superpower would break the title and the sympathy.
- Readers: kid would leave at the four introductions in c02 (shortened); parent at "Busy." (keeps, it is the best scene); rival creator
  would say "Flash clone" until the first bow at 3:15; editor: the sister is guessable from c03_n9, her work on the grass is not.

## Care
Dot and Dad: no blood, seen from behind a fence / as dust. Fire shown from outside. The robbers are clowns.

## Comments
Dilemma (pinned): "A stranger has four seconds. Your best friend is winning for the first time in his life. Do you go?"
Second: "At which second did you know it was Rosie?" Comment moment: `c02_r1` at about 1:41; the dilemma itself at 4:47.

## Package
Titles: 1) What If You Were the Fastest Human but Always Came Last? (55) 2) What If You Stopped Time Every Time You Ran? 3) What If the Slowest Kid Was Secretly the Fastest?
Description:
> A glass roof is falling on two hundred people. For them, it's been less than one second. You've been running around under it for six
> hours. You're the fastest human alive, and you have never won a race.
>
> A stranger has four seconds. Your best friend is winning for the first time in his life. Do you go? Tell us in the comments.
>
> Is any of this real? Cameras that take ten thousand pictures a second are real. The rest is made up. Please don't race in a sack across a city.
>
> #WhatIfVille #WhatIf #SuperSpeed #SecretPower #Animation
Tags: what if, fastest human, super speed, always last, time stops, secret power, underestimated hero, frozen time, hidden power, relay race,
brother and sister, animated story, WhatIfVille

## Voices (ElevenLabs characters, not generated)
N 6,306 · ROSIE 344 · OMAR 229 · BEN 176 · DAD 122 · COACH 119 · DOT 29 → cast 1,019, all 7,325. New: DAD, calm warm man 45; COACH: three lines now, his own voice
(dry, loud, 50). DOT: one line, woman 60. In `:stop` all voices are dry and close (no room), music drops out: silence is the sound of this film.

## Sets

The 188 storyboard rows use 16 places. Import `lp_sets` once to register the film sets, including `lp_places`. Use storyboard names with `lp_world`. For the underlying library key and freeze flag use `LP.resolve(key)`.

| Storyboard | Shots | Source |
|---|---:|---|
| track | 51 | new lp_track |
| arena | 30 | new lp_arena |
| arena_stand | 23 | new lp_stand |
| square | 17 | new lp_square |
| hill | 15 | new lp_hill |
| hall | 14 | new lp_hall |
| street | 11 | new lp_street |
| sickroom | 10 | library hospital_room:night or hospital_room:day |
| aerial | 3 | new lp_aerial |
| warehouse | 3 | new lp_warehouse |
| bank | 3 | new lp_bank |
| pool | 2 | new lp_pool |
| balcony | 2 | new lp_balcony |
| cafeteria | 2 | library cafeteria:day |
| classroom | 1 | library classroom:day+board |
| tower | 1 | new lp_tower |

Example inside a painter with Cairo context c in plate pixels and shot seconds t. Keep the scene and crowd across frames.

```python
import lp_sets, lp_world as LP, lp_crowd as CR, lp_sets_arena as bowl
import la_moves as M
key = "arena_stand:stop+withhole"
scene = LP.Scene(key)
crowd = CR.Seated(key, bowl.near_spots(), "gasp", seed=8)
q = LP.at(key, "center")
scene.draw(c, t, still=crowd.items(0), movers=[(q["floor"], lambda g: M.draw(g, "jog", "BEN", t=t, d=1, **q))])
```

- Use `LP.Clock([(1,3)])` to stop at 1 s and resume at 3 s. Pass it to `scene.draw(c,t,clock,...)`. For walking extras use `CR.Crowd(key, CR.rows(key,(4.2,6.2),-4,4), w0=1)` and `still=crowd.items(clock.wt(t),clock.stopped(t))`. Keep Ben between rows at z 5.7. Pass `CR.carry` as a mover. Only runners keep colour.
- `LP.framings(key)` gives crop boxes. Use `LP.at` for stand marks and `LP.high` for raised seats or steps (drop the seat field for standing). `LP.bake(key)` returns a static 2400×1350 plate. Use Scene for animation. Apply shot camera drift separately.
- Track variants are `track:day+start`, `+down`, `+bench`. Lane 8 is nearest in side views. For spectators use `lp_sets_track.stand_spots()`. Tape endpoints are in the props marks.
- Arena views are `arena:night`, `arena:stop+high+withhole`, `arena:night+roof`, `arena_stand:night` and optional exterior `arena_gate:night` (lp_gate). Whole roof by default. Add `+withcrack` or `+withhole`. The interior hole alone is open in colour and shows hanging glass at .55 in stop. Drive `extra=dict(glass=u)` from world time, 0 at roof to 1 landed, across the snap. Override board, clock and metres in extra for race continuity.
- For individual rescues hide the baked block with `hide=("block",)` and use `CR.Seated(key,bowl.block_spots("high"),"gasp",fill=1)` for all 200 in the high view (omit "high" in the side view). Pass removed indices as gone to items. For the standing ovation hide block, crowd_a and crowd_b and turn on up_a and up_b. For rescued rows use CR.Grass(key) with automatic camera depths (16 side, 70 high by default).
- Run `python3 lp_sets_test.py` from this folder. Review examples in `assets/sheet_*.jpg` and `lp_sheets.py`. Regenerate one with `python3 lp_sheets.py arena_stand`. Use `arena_stand:0` for a single cell in /tmp/lps.

## LEAD checks (13:15) — chapter builders read this
- Looked at arena, square and cast sheets: approved. Scoreboard: BEN must read **2 m**, not 0 m (c07_o1: "You've still got ninety-eight metres to go"). lpA/lpD: fix it where the board is drawn.
- Real timing is final: 580.27 s; c01 1-41, c02 41-122, c03 122-206, c04 206-257, c05 257-329, c06 329-397, c07 397-526, c08 526-580 s.

## RESUME (lead, 2026-12-22 13:35) — if the machine restarts
1. Not finished = no flag research/.done_du_<lpA|lpB|lpC|lpD|review|proof> (thumbnails: .done_lpT). Delete stale research/.cxbusy_* and start the job again: `tools/relay.sh research/durable/job_<n>.txt du_<n> <account>` or `tools/cxrelay.sh <same job> du_<n>` in a systemd scope (they read their progress file).
2. After the 4 chapters: independent visual QA per chapter (findings file), fix round, audio_cfg via pipeline/sound_index.py, `fk finish`, look at the changed shots, package + thumbnails to ~/Desktop/YouTube_uzun_videolar/lastplace, show the owner. No publishing.

## Kit changes by lpA (2026-12-22, additive)
- `lp_kit.Frame.__exit__`: when the outer filmkit queue is empty, `Scene.flush` is skipped (it loaded all layers a second time: about 300 MB and seconds per shot).
- `lp_sets_arena.lane_board`: BEN reads **2 m** by default (was 0 m).

- lpC added trolley state="single" to lp_kit.prop for the one banana in c05/c06. Default cargo unchanged.
- kit: `actor` hides the medal in back view (wear=dict(view="back")).
3. QA + fix chain (lqA..lqD, job files in research/durable) starts by itself after each chapter pair: after.sh / after_cx.sh. Flags .done_du_lq*.

## c07, c08 (lpD, 2026-12-22)
- New shared helper `lp_duo.py` (as `D`): `act`, `go` (feet travel with the ground), `duo` (la_acting pairs in film clothes), `stand`/`rows`/`block` (seats empty with the counter), `back`, `bubble`, `popcorn`.
- Additive edits in shared files: `lp_crowd.seen()` = people outside the picture are not drawn (0 px difference, stand frames 4.6 s → 0.8 s); `lp_sets_arena` scoreboard BEN default "2 m"; `lp_world.Scene.one`: `hide=` works for `front_*` layers too, and `extra=dict(flags=…)` may override (hill mail flags).
- Differences from the storyboard: c07_n10 Rosie brakes and jogs on the spot (she does not sit down); Omar stands at the foot of the stairs; "one hat left" is on a seat in n14; n1 has a roof shot; n5 has 4 beats; n9_02 plays on the grass; c08_n2 the calendar hangs in the hall and Dad brings a chair (as in the line; no tea); c08_n5 the swap happens in front of the fountain.
- Someone inside a picture (photo, scoreboard) is drawn with `motionqa._rec = None`, otherwise QA counts him twice.
- LEAD (14:10, c05-c06 overview): stands on the track must have spectators in every race shot; no close-up on bare red ground; night streets need light and lit windows; a person lying in bed keeps full torso length. All chapters check this.
- Thumbnails final: out/thumbs/1.png, 2b.png, 3.png (copied to the package folder with title, description, tags).
4. Sound: job lpS writes audio_cfg.py (flag .done_du_lpS). Then lead: `fk finish`.
- The automatic push-in goes to the speaker: in c07_r2_01, r3, n7_01, n11_01 it left the shoes / Ben outside, so these have a held camera (`_held` in shots_c07.py). Look at the LAST frame of a shot, not only the first.
- The medal must be asked for in pairs (`D.duo(..., medal=True)`) and stays on in `cower` (`lp_duo.DANGLE`).

- LEAD to lqD (14:46): second batch of MUST findings L6-L11 is in research/durable/lqD.md and at the end of research/durable/job_lqD.txt.

L12 (added 15:20) Pigeon eye covers the whole head: use eye=True on lp_kit.pigeon and extra=dict(eye=True) on the square stage in c08. Hill in c08_n3: extra=dict(flags_behind=True), else mailbox flags are painted over people. Look at c08_n3, n5, r1, n6, n7 after it.

## FINISHED v1 (2026-12-22 15:56) — package ~/Desktop/YouTube_uzun_videolar/lastplace, awaiting owner review, NOT posted
- 9:40, 17408 frames; `fk master` all PASS (-14.1 LUFS, no freeze/black/silence). Lead fixes at the end: c05 pigeon eye, c06_n3_02 (Ben sits, breathes), c03_n4_02 (camera drift, had been a frozen hold).
- Independent QA + fix per chapter pair: research/durable/lqA..lqD_REPORT.md. Kneel fixed in 7 shots (16:1x) with the new la_moves.kneel. Not done: nobody watched it as playing video with sound.
- Lesson: in a stopped world a wide shot without a mover is a frozen video: always drift the camera. Close-ups on bare red track and empty stands were the most common error of the first pass.

- 2026-12-22 17:40 v1b: mood names that do not exist (worried, tired, surprised, relief) had drawn NEUTRAL faces in ~28 shots; mapped to sad/scared/surprise/smile. 49 shots redrawn with the reviewed library (hug, kneel, chairs). Old film: out/lead/final_v1.mp4. New films: keep [render] strict = true.

- 2026-12-22 FINAL thumbnails: package thumbnail_1.png (main) + thumbnail_2.png (A/B test), simple style. The owner left the choice to Claude. Older ones: research/thumbs_dec22/first_* .
- 2026-12-22 21:00: owner uploaded it themselves; SCHEDULED on YouTube for 2026-12-24 22:00 Baku: youtu.be/7eQARRD7XS8, thumbnails you-came-last / infinite-speed A/B, end screen last 6 s.
- 2026-12-23: V4 thumbnail approved by the owner, set in Studio, old A/B test removed (research/thumbs_v4/lastplace.png).
- 2026-12-23 23:05: thumbnail in Studio changed to "1ST 22 MPH / 8TH ∞ MPH" with a deadpan Ben (research/thumbs_v4/lastplace_c.png), owner approved. First test of the gap + deadpan rule; compare the CTR with loser 4.5 % and copypower 6.7 %.

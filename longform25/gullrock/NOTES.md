# gullrock — "What If You Escaped Prison Every Night but Always Came Back?"
Status 2026-12-27: story v4 APPROVED by the owner ("hə, hekayə yaxşıdır, səsləri hazırla"). 188/188 voices made and checked with Whisper; voices APPROVED by the owner ("sesler yaxsidir"). Pictures started 2026-12-27 21:00. Package folder will be YouTube_uzun_videolar/gullrock.
Why this topic: prison is the best theme in our rival base (40 % hits against 22 %), and hidden strength is our own most-watched film. Title: 0 near-same titles on 2026-12-27.
Nearest rival: DOOMPERK "What If You Had Infinite IQ in PRISON?" (2.29 M). Read from its public description only: genius, wrongly convicted, wins in court. It also has a moment where the gate is open and the hero walks back to the count line. Ours: strength, night errands, 212 people come back.
## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| Will the others run when they know? | `c03_n9` | `c12_n10` | 88 |
| Will Arthur get home? | `c02_n10` | `c13_e1` | 93 |
| What does Rosie think of him? | `c03_n3` | `c06_r4` | 42 |
## Logic
- Mon 9 days, Tue 8, Wed 7, Thu 6 (Elsie), Fri 5 (search), Sat 4 (doors), Sun 3 (late), Mon 2, Tue 1 (night: warden), Wed 0 (storm), Thu 7:00 last count.
- The reset happens only if somebody is missing AT seven. Nobody ran for almost a year, so Arthur's one year is nearly over.
- Ben can't go through the wall on Sunday because 211 people stand behind it. In c10 everybody stands in the yard on the other side, and it falls OUT into the sea.
- The warden knew from the first weeks (wet shoes). On Sunday she counted a second time, slowly, to give him time. Said only in c12_n14.
- She sees them leave and turns the old lighthouse by hand. Planted c10_n11, paid c12_n5.
- Arthur and Elsie see each other in the storm but do not meet until c13. He is on the sea side, the boats leave.
- Return: ferry + doors bring 211 minus Finch; Finch rows back alone in Elsie's rowing boat.
- Tram passengers were under the seats and ran out; only a little boy saw Ben (c13_n4).
- Why Elsie waits on Wednesday: Arthur's letter was never carried, because nobody uses Ben's post after Sunday.
- The first count ends before seven; the clock strikes during her slow second count.
- Critics (3 Codex seats, 2026-12-27): logic, length, language. Kept against their advice: doors as boats (cartoon joke, tied behind the ferry), the last question to the viewer.
- Scarf: about 11,300 days x 5 mm = about 57 m.
## Build log
- 2026-12-27 voices: N Eric, BEN/OMAR/ROSIE house copies, ARTHUR Bill, WARDEN Alice, TINA Matilda (x0.92), FINCH Callum, ELSIE Nana Margaret. 0.40 credits per character; account 2 has 3,078 left until 2027-01-22 (small retakes only).
- c01_n1 without a tag (the "amused" take was 239 Hz, the narrator is about 160). c12_n4 is spoken "It would take". Older takes in vo/takes. Whisper writes "fairy" for "ferry": the picture must show the boat at c10_n8.
- Voices alone for listening: out/gullrock_sesler.mp3 (22:00). Timing: unit gull_tl, log timeline.log.
- NEXT after the owner's OK: BIBLE.md, storyboard, places/people/kit jobs for the Codex seats (as in lunchchef NOTES).
- Voices APPROVED by the owner 2026-12-27 evening ("sesler yaxsidir"): do not re-record without a reason. Timeline real 1,370.2 s = 22:50.
- BIBLE.md (binding) and research/durable/gr_LEAD.md written by the lead. Round 1 started 21:00: grplA prison, grplB town, grplC sea + storm, grcast people + things, grbdA/B storyboard, grS sound. NEXT: lead looks at every sheet, fix round + kit (grkit), then six chapter builders.

## Build log 2026-12-27, evening
- Round 1 done (places A/B/C, cast, sound, storyboard A+B = 484 shots), round 2 done (gr_kit + fixes grfixP, grfixA).
- Round 3 started 21:31: builders grA c01-02, grB c03+c06, grC c04-05, grD c07-08, grE c09-10, grF c11, grG c12-13; grfixB = water of the falling wall, clocks, moon, wall push, swan race.
- Next: lead looks at every shot (pipeline/leadsheet.py), fix round, mouthcheck, render (22 GB disk free!), full QA, audio, master, package.
- 22:36: all 13 chapters built and rendered once (41,106 frames, 11 GB). Lead looked at all 484 shots; fix round 22:43: grfC c01-03, grfD c04-06, grfE c07-08, grfF c11, grfG c09-10, grfH c12, grfI c13 (lists in research/durable/job_grf*.txt).
- After the fixes: look again (scratch script = pipeline/framesheet.py), mouthcheck, fk finish --full-qa, sound sync, master, package, 2 thumbnails.
- Frames of lastplace, nolook, sayno deleted 2026-12-27 with the owner's OK (mp4s stay; look samples in lastplace/assets/look_samples).
- 2026-12-28 09:49: the PC had been off since about 23:30; grfG/H/I/C/D restarted (relay now tells a job to continue from its progress file). Lead re-checked c07, c08, c11: OK; c11_n1_04 fixed (Tina had no beam in her hands). Thumbnails done: thumbnail.png = LET ME IN, thumbnail_2.png = I'M BACK.
- 2026-12-28 11:15: all fixes in; lead looked at every shot of c01-c13 again. Small lead fixes: c01 rear head, banana boat, c04/c05 faces, dragon drawing, last smile. gull_audio + gull_finish (finish --full-qa) running, logs out/audio.log, out/finish.log.
- 2026-12-28 ~11:55: full QA stride 1: 41,106 frames, only 2 false hits (waived). Sync check of 32 sound moments (scratch sync.py: frames at -0.2/0/+0.2/+0.6 s around each cue): c07_n10_01 redone (Ben runs in through the door), c08_n6_01 bends during the squeak, crash/splash/fall/clock/door sounds moved. fk stale misses very small face changes: render --shots after a face fix.
- 2026-12-28 12:00: BUILT, 22:50, -14.1 LUFS, 41,106 frames, package complete (mp4 + 2 thumbnails). `master` stops only on the 8 planned silences. NOT done: nobody has listened to/watched it in real time; owner has not watched it. After the upload: delete out/frames (11 GB) with the owner's OK.

- 2026-12-28 21:10: OMAR + ROUND HANDS (owner): new Omar from la_cast.py (plain ears, flat-top cut, squarer jaw), every drawn finger replaced by lib_anime/la_hands.py, whole film rendered again (`render --force`, log omar_render.log). gr_things._round draws one ball per old finger group.
- 2026-12-29 00:03: masculine Omar + round hands rendered (486 shots, 5 one-frame elbow hits), all 13 chapters looked at, nothing to fix, faith check clean; master PASS except the 8 planned silences; package mp4 replaced. Owner has not watched it, no slot (idea 3 Jan 22:00).

- 2026-12-30: opening re-cut and redrawn shots (research/openings/dec30/STATE.md, recut.json); package mp4 = out/recut/final.mp4, 22:39.5; thumbnails redrawn with the film cast and fingers. Motion QA clean or waived with a reason in the chapter files.
- 2027-01-01: work frames deleted to free space (film public); fk render makes them again.

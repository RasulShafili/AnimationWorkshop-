# lunchchef: "What If You Were the World's Best Chef but Worked in the School Cafeteria?"
Status 2026-12-26 15:20: story + voices APPROVED by the owner. 163/163 voices made (account 2, about 7,300 credits, 10,983 left, reset 2027-01-22), Whisper check clean. Timeline real 1,291.9 s = 21:32. v1 (soup, taste lost) = lines_v1_soup.py, DROPPED.
## Why v1 was dropped
IFNation "What If You Could Cook Better Than Any Chef Alive?" (dAjwozSOUTg, 15 Dec, 2.08 M views) already has: mother's burnt dish as the heart, home food nobody wants after his food, school cafeteria, live final, "it's burnt". v1 was written before that film was read and was nearly the same story. Lesson: read the rival's film on the same topic BEFORE writing.
## v2 idea
Whoever eats his food feels what he felt while cooking. He never says what he feels ("Cool."). Known older idea in books and films (food that carries feelings); not on IFNation's list. Lane: secretly the best.
## What we took from IFNation's newest films (technique only)
One rule that is a joke, then the pain, then the ending; day dates every 20-40 s; a counter to one date; small named people with a win, a loss and a repair; the hero gives up the easy way out at the loudest moment.
## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| Will the secret of the cook come out? | `c02_g3` | `c08_g1` | 60 |
| Will Omar get an honest word? | `c06_o1` | `c10_b2` | 80 |
| Why do forty thousand people cry? | `c01_n7` | `c11_n2` | 84 |
## Logic
- Lasts until bedtime. The numb soup gives nothing, so people stay as empty as they want to be.
- Mrs. Grubb cannot taste: lost her smell after a bad cold (happens in real life). She does not get it back.
- Gus keeps the ring 26 days (24 Nov to 20 Dec). Party 11 Dec = 9 days on the clock. Crumb Thu 17 Dec.
- Omar still leaves. No train is stopped, nobody pulls a brake.
## Build log
- BIBLE.md (lead) is binding: looks, days, colours, set keys, steam signature.
- Round 1 (Codex seats 1-6, done 15:10): places A/B/C, people + things, storyboard A (231 shots) + B (240). Lead looked at kitchen, cafeteria, stadium, cast line, faces, taste; NOT yet at placesB, station, train, bus, food sheets.
- Round 2 (started 15:20): lcfixP, lcfixA, lckit, lcS. Then six builders: c01-02, c03, c04-05, c06-08, c09-10, c11-13. Then draft.py, lead looks, fixers, render, QA.
- c10_r1 changed to "Oh, Ben. That isn't joy." (the bare "Ben." was heard as "Then"). Other takes in vo/takes.
- Timeline again: tools/whisper-venv/bin/python longform25/pipeline/timeline_par.py longform25/lunchchef 3 (7 min while six helpers were running).
- Voices alone for listening: out/lunchchef_sesler.mp3.
- 15:33 round 2 done: steam soft, faces strong, hatch shows the hall, kit (KIT.md, 12 examples), sound (audio_cfg.py, SOUND.md, 5 planned silences). Lead fixed GOODBYE (no dashes) and the bare arms in SWIM.
- 15:34 round 3 started: builders lcA (c01-02), lcB (c03, c06), lcC (c04-05), lcD (c07-08), lcE (c09-10), lcF (c11-12), lcG (c13, waits for a free seat). Lead's notes: research/durable/lc_LEAD.md. NEXT: lead looks at every shot, list of errors, fixers, render, `fk finish --full-qa`.
- Voices approved by the owner (listened, "səslər hamısı yaxşıdır, davam et"): do not re-record without a reason.
- 15:50 lead looked at the draft of c01: list in research/durable/lc_LEAD2.md (goes into the fix round). New tool pipeline/leadsheet.py.
- 16:50 round 3 done: all 13 chapters drawn and rendered once (38,757 frames, about 460 shots). Lead looked at one picture of every shot: list for all chapters in research/durable/lc_LEAD2.md.
- filmkit: new film.toml option [render] bubble_size (default 40 = old films unchanged, checked on strongmom); lunchchef uses 54.
- 16:50 round 4 started: fixers lcfxA (c01-02), lcfxB (c03, c06 + skin colour in the drain), lcfxC (c04-05 + hand in taste(), football shirts), lcfxD (c07-08), lcfxE (c09-10), lcfxF (c11-13, waits for a seat). NEXT: lead looks again, then `fk finish --full-qa`, audio, assemble, master, package, show the owner.

## Round 4 and first full build (2026-12-26 evening)
- Six fixers (lcfxA–F) worked through research/durable/lc_LEAD2.md. After that the lead looked at one picture of all 463 shots.
- Lead's own fixes: stadium clock 19:40 from c10_n5 on, 19:45 and normal soup colour in the c01_n7 preview.
- `fk finish`: 38,757 frames, 21:32, -14.1 LUFS, true peak -0.7, QA of the changed shots 0 hits. `master` stops on purpose-made things only:
  five planned silences (391.6, 640.9, 984.9, 998.4, 1125.7 s) and the ring held still for 3.00 s twice (c05_n10_03, c11_n6_03).
- First sound mix was too thin (foley -59.8 dB, about 90 spot sounds; approved films -45 to -50) → job lcS2.
- Thumbnails: research/thumbs_v4/lunchchef_a.png (ONE BITE, first), lunchchef_b.png (I COOKED, second).
- Second mix (lcS2, 18:10): voice/bed/foley -22.7 / -48.2 / -48.3 dB, 457 foley events, shutters only at c02–10 and c13. Final -14.2 LUFS, -0.7 dBTP.
- Package: ~/Desktop/YouTube_uzun_videolar/lunchchef (mp4, 2 thumbnails, texts). Nobody has LISTENED to effects + music yet. Owner has not watched it. Nothing uploaded.
- Full motion QA 18:22: 463 shots, 38,757 frames, stride 1, 0 hits (with the written waivers in motionqa_cfg.py).
- 2026-12-26 20:35: RE-CUT opening (rule v4): recut.json + pipeline/recut.py -> out/recut/final.mp4 = package mp4. 21:21, c01_n3 (teacher at the radiator), 'You think that's strange.' and 'Most of what you call taste is really smell.' removed, voice at 0.1 s. No new voices. Same planned silences/holds as before, no new fault. Older cut = out/final.mp4, do not copy it over the package. Owner has not watched it.

- 2026-12-28 21:10: OMAR + ROUND HANDS (owner): new Omar from la_cast.py (plain ears, flat-top cut, squarer jaw), every drawn finger replaced by lib_anime/la_hands.py, whole film rendered again (`render --force`, log omar_render.log). Good file = out/recut/final.mp4.

- 2026-12-28 23:00: masculine Omar + round hands rendered, motion QA 463 shots 0 hits, all 13 chapters looked at. Fixed: Rosie (sister!) blushed beside Ben under the sign A BIT IN LOVE (c13_n5_04, he is alone now); crosses in the church windows -> plain rosettes (narrator still says "church", c05_n9); ambulance patient's hand had the wrong skin colour (c05_n8_03).
- Faith check: nobody creates or heals; the wonder is that eaters feel what the cook felt. Told the owner.
- 2026-12-28 23:22: package mp4 = out/recut/final.mp4 (21:21), all PASS except planned silences and the two ring holds. Owner has not watched it, no slot (idea 2 Jan 22:00).

- 2026-12-30: headmaster's suit 80513c -> 554240 (it read as bare skin), bow tie -> striped tie, white collar, in all his shots (lc_people.py). Worm = lc_kit.worm_man(), side-on, used by c01_1, c01_2, c01_4 and c09_4. Not rendered yet.

- 2026-12-30: opening re-cut and redrawn shots (research/openings/dec30/STATE.md, recut.json); package mp4 = out/recut/final.mp4, 21:18.2; thumbnails redrawn with the film cast and fingers. Motion QA clean or waived with a reason in the chapter files.

- 2027-01-01 13:05: CHURCH REMOVED (owner's faith): lc_town.church() now draws a wedding hall (flower arch, cake table, curtains, string lights; key lc_church kept so the shots fit). c05_n9 says "standing in the hall": the word is the narrator's own "hall" from c09_n9, spliced into vo/ and vo16/ (same line length, no credits used); lines.py, global.json, words.json changed too. 7 shots rendered, motion QA 0 hits, sound differs only at 455 s. recut.py run again -> out/recut/final.mp4 = package mp4.
- 2027-01-01 13:20: owner asked for thumbnails like the earlier TOI type (heavier/sister): new lunchchef_t3 (#1 CHEF) = thumbnail_1, lunchchef_t4 ($2) = thumbnail_2; old ones kept as kohne_thumbnail_*.png.

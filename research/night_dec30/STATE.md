# Night build 30 Dec 2026 (owner: as many checked films as possible until morning; nothing on YouTube tonight)
Films: 1 tensec (super strength 10 s a day), 2 wrongkid (little sister got the power), 3 weakest (everyone thinks you are the strongest). Scripts v2 after a critic, voices ElevenLabs acc 3 made for all three.
Jobs: research/durable/job_*.txt, bodies in research/night_dec30/*.body. t* = tensec, w* = wrongkid, k* = weakest.
Builders t: tA c01+c02 (hesab4), tB c03+c04, tC c05+c06+c08, tD c07, tS sound. Same letters for w (jobs written, not started) and k (setup jobs kbd kcast kkit kplA kplB written, not started).
Order: setup jobs -> timeline (tl_rest.log does wrongkid, then weakest) -> builders -> lead looks at all shots -> fk render (whole film, once) -> qa -> audio, assemble -> package + 2 thumbnails.
- 00:22 owner went to sleep: 'you will not ask me anything'. Decide alone, log here. Nothing on YouTube.
- 00:25 owner: after a film is ready it sometimes PLAYS by itself on the PC and is heard. Must not happen: nobody plays audio or video on the speakers, no player windows.
- 00:50 owner (awake for a moment): helpers are chosen by difficulty + 5 h and weekly limit (tools/pick_agent.py, LEVEL line in every job). kA-kD, kS written and queued. 5-hour windows of all seats end 04:48-05:01; seat6 has no credits. If all seats are empty before that, the queue waits by itself.
- Rule files corrected after the prompt audit (CLAUDE.md, story-longform, cartoon-longform, thumbnail-style, publish, topic-research, memory). Fingers: never, balls only. Two V4 thumbnails per film.
- owner went to bed again: 'I am asleep now, you go on'. No questions.
- 01:12 tensec: c01-c04 fixed (tfix1) and rendering (nr_ts1), c05/c06/c08 fixed by Claude, QA 0 hits, render waits in nr_ts2 (r2.sh). c07: tfix2 works on it (hesab4); after my look: `touch research/night_dec30/c07.ok` starts its render. Then: fk finish --full-qa, synccheck, camera meter, package (texts are in the package folder), thumbs tensec_a + _b.
- All Codex 5-hour windows are used up until 04:48 / 05:01; only hesab4 has a little. Until then: Claude's own work + rendering.
- 01:35 Claude took over wA/wB/wC of wrongkid (c01-c06, c08; only checks were left), jobs stopped.
- 01:30 wrongkid c01-c06, c08: looked at every shot, fixed, QA 0 open hits (waivers with reasons in the chapter files); render waits in nr_wk5 (r5.sh) for r4.done. c07 = wD on seat3, still working. Texts for tensec, wrongkid, weakest are in the package folders.
- tensec: nr_ts2 (c07) -> nr_ts4 (finish --full-qa, r4.log).
- 01:35 Claude builds weakest c01+c02 himself (kA stopped)
- 01:35 weakest: I wrote c01 + c02 (QA hits fixed or waived with reason). c03 + c04 (job kB) next by me, because all helper quota is closed until 04:48.
- 01:37 kB stopped (it was only waiting for quota, no work done): c03 + c04 are mine.
- 01:50 wrongkid c07 reviewed (Omar size far away, Cheese bubble fixed), nr_wk6 = finish + full QA after r5.
- 01:57 weakest c03 + c04 done by me (looked at, QA 0 open hits). kC + kD stopped (only waiting for quota): c05-c08 are mine too. kS (sound) still waits.
- 02:05 tensec PACKAGED (thumbnail_2 waits for quota). fk package OVERWRITES description/tags with drafts: copy research/night_dec30/texts/FILM back after every package.
- 02:14 weakest: all 8 chapters drawn + QA clean; render nr_we1 (w1.log/w1.done). kS stopped: sound is mine.
- 02:35 film 4 = lend ('Lend Your Strength to Anyone'): script v1 in longform25/lend/lines.py, mine; forgot stays parked. wrongkid full QA done: 3 small hits looked at + waived, nr_wk8 = finish (r8.log).
- 02:45 wrongkid opening: camera drives added (was 3 % strong), nr_wk9 = finish again (r9.log); then sheet, camera meter, synccheck, package. lend: ld_people/kit/places/things written, timeline = nr_ld1 (t4.log).
- 02:52 lend: c01-c06 drawn and looked at in drafts; timeline nr_ld2 (t4.log); c07, c08, sound next. wrongkid nr_wk10 = finish after the camera fix.
- 03:10 lend: all 8 chapters drawn, QA fixed, nr_le1 = finish + full QA (l1.log). weakest nr_we3 (look-alike crowd recoloured). wrongkid nr_wk11. lend thumbnails cx_lnthA/B wait for quota. Film 5 decided: 'super strong, but only when nobody believes in you' (1 near-same title), folder longform25/believe, desert town Red Marble.
- 03:14 wrongkid PACKAGED (camera strong 47 %, QA clean, loudness -14.1); thumbnail_2 still missing (cx_wnthB).
- 03:31 believe (film 5): script 81 lines, voices (free balance), real timeline 565 s, all 8 chapters drawn and looked at, sound file written; motion QA running, thumbnails cx_bethA/B wait for quota.
- 03:47 found by accident: the engine splits a shot longer than ~5.5 s in two with the SAME action, so the picture starts again. New tool pipeline/dupshots.py; believe (3) + lend (1) fixed, other films clean. weakest: bubble jumped sides in c07_b1, fixed. nr_f1 = finish weakest (w4), then lend (l2). nr_be1 = believe render + full QA (b1.log).
- 04:05 sound sync: strips showed impacts .3-1.6 s before the picture (door, van, bolt, snowball, roof piece). CONTACTS now accept word:sound@seconds. Fixed in all five films; weakest = nr_f2 (w5.log), tensec + wrongkid sound again = nr_f3 (s3.log), then package again (pack.sh).
- 04:20 word-against-picture check of every shot in all five films (scratch tool, now pipeline/wordsheet.py): one real error (lend c07_n5 shoes on dry sand), fixed. weakest, lend, tensec, wrongkid PACKAGED with the corrected sound. Missing: thumbnail_2 of tensec + wrongkid, both of lend, both of believe (quota opens 04:48-05:01).
- 04:15 disk had 0.6 GB left. sister is PUBLIC since 29 Dec 22:00: its out/frames + out/segments deleted (owner's rule of 29 Dec; package mp4 = final.mp4 checked first). 5.1 GB free. NO film 6 tonight: no room for its frames, frames of unpublished films are kept.
- believe: impact sounds moved in audio_cfg (after b1: audio, assemble, master again).
- 04:24 believe PACKAGED. All five films done; only the thumbnails (6) wait for quota.
- 05:08 thumbnails of the night all drawn; lend_b (elephant) and tensec_b (school bus) show things that are not in the films -> redrawn as _b2. Independent review of all five films by helpers: rev_FILM.md.
- 05:30 reviews read, every finding looked at large, the real ones fixed: wrongkid 7, believe 14, lend 7, weakest 4, tensec 2. nfix1 = wrongkid + believe finish, nfix2 = lend, weakest, tensec finish; then pack.sh for all five.
  Accepted: big gold numbers in the picture (style of the films), bubbles touching hair, lake glitter edge (tensec c08_n3), bakery whole again on the rain day (believe c08_n2), Rosie/Pip a little small through the cabin glass (weakest c07_n1), Omar's crew not in the microphone shot (weakest c07_n11).
- 05:41 all five rebuilt, motion QA 0 open, packages replaced. Next: owner watches; nothing on YouTube.

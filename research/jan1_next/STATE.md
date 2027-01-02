# HANDOFF 1 Jan 2027 ~21:50 (owner runs /clear) - read this first

## A. DONE 23:05 (posted, pinned, A/B running). Comment under the new film, tonight after 23:00 (owner said "qoy" to this at ~21:31, exact words below)
Film "scared": https://youtu.be/_p5T_yXgDfA, WhatIfVille, scheduled PUBLIC 1 Jan 23:00 Baku, playlist "What If School and Family Got Weird?", 2 thumbnails in an A/B test, end screen saved.
1. When public: watch page in Claude in Chrome (mute + pause at once by JS), post as WhatIfVille and pin exactly: `Three knocks at 3:07 in the morning. Do you hide, or do you open? 🚪`, check "Pinned by".
2. Studio: A/B thumbnail test must be running ("Ineligible" before 23:00 only because the film was not public).
3. Then update scared-project.md, pinned-comments.md, longform25/scared/NOTES.md, tell the owner.
A one-shot timer (CronCreate 545e474e, 23:04) was set in the old session; after /clear it may be gone. First look if the comment is already there, never post twice.
Chrome: unit chrome_uni, Profile 3, WhatIfVille deviceId 6a24126d-8b40-4dae-bc08-bf6922de3c58; connects only after a normal page is open.

## B0. STATUS 1 Jan 22:25: teacher film is being BUILT (owner said "ela basla"). Read longform25/daisy/NOTES.md, line Status.

## B. NEW FILM: topic search (owner, 1 Jan ~21:40: "yeni filim ucun movzu axtar, trend movzu axtar ve kaliteli hazirla")
**TOPIC CHOSEN by the owner (1 Jan, "tamam ikinini edek"): "What If the Scariest Man in the City Pretended to Be Your Teacher?"** No chess (the owner asked if it is a sin, scholars differ, so we left it).
Start now: SCRIPT. First idea told to the owner: one morning the man the whole city fears walks into your class as the teacher, only you know who he is; why your class? mystery, funny scenes, warm ending. Own story, NOT the What If Hours film (Mafia Boss Pretending to Be a Teacher at a Bully School, 1.9M); different from our bodyguard and mafia_baby. New folder longform25/<name>, 12-15 min, goal public about 3-4 Jan. Show the owner the story in short Azerbaijani, voices only after their OK. Two thumbnails like scared_t2/t3 (research/thumbs_v4).
Research below is finished. Radar: radar_21h45.txt. Title ideas: titles.txt. Hot in the last 4 days (views, times the channel's own median):
- Born as a Pawn 6.9M, 18.6x (2.7 d) + Born as a Rook 1.1M, 3.0x (0.6 d): chess wave, Hypo Room
- Stopped Saving a World That Hated You 3.2M, 16.6x: already used by us (scared)
- Mafia boss pretending to be a teacher at a bully school 1.9M, 11.3x; secretly a mafia boss and your son got bullied 1.2M, 7.1x; Teacher of the World's Worst Prisoners 347K, 2.1x in 0.7 d (What If Hours)
- It rained money every time someone lied to you 1.0M, 5.8x (DuDast)
- Everyone betrayed you except your worst enemy 314K, 1.6x (Kokishin)
YouTube search, this week's uploads (1 Jan 21:45): chess is the widest wave, several channels at once: Born as a Pawn 6.96M, Grandpa Secretly Trained You in Chess 3.68M, Born as a Rook and GothamChess 1.20M (Hypo Room); Born as a Rook 1.86M, Chess Genius Pretending to Be a Beginner 1.52M (Suddenly You); Born as a King 257K (Stupid Dupid), King in Chess 181K (Nelo). Betrayal: Everyone Turned Their Back on You, Except the Mafia Boss 643K (Daxter).
title_score / near-same titles on YouTube:
- 96 What If Your Dad Was Secretly a Mafia Boss and You Got Bullied at School? (clones not checked; we already have mafia_baby)
- 94 What If the Scariest Man in the City Pretended to Be Your Teacher? (0 clones)
- 91 What If You Became the Teacher of the World's Worst Class? (2 clones: 343,666 and 25 views)
- 88 What If You Were Born as a Pawn in a Family of Kings? (0 clones)
- 87 What If You Were a Pawn Raised by the Enemy King? (0) | 87 What If Everyone Lied to You Except Your Worst Enemy? (0)
Older leaning, now decided (see above): 1) pawn in a family of kings: biggest wave, new look, clear goal (reach the last row). ASK the owner first if chess is fine for them religiously, some scholars disapprove of it; no real player (GothamChess) in it. 2) scariest man in the city as your teacher: feeling + school, 0 clones, close to bodyguard.
Rules: own story, 12-15 min, one place / one person / one problem in the first 30 s, hero only "you", new friend, faith rules, public within about 3 days of the hit. Next steps: owner picks topic -> script -> check_script + critic -> owner's OK -> voices (ElevenLabs account 3: 12,845 characters used on scared, look at the rest) -> same way as longform25/scared/NOTES.md.

## C. Other open points
- 2 Jan 12:00: judge Bodyguard (pyaWaMw_H_k). 3 Jan 23:00: judge scared (48 h).
- believe on IFJitsu ended its 48 h test under 100 views: my recommendation = no more single films there; owner has not answered.
- 3-hour film comment ("Which story was the last one you remember? 😴") asked twice, no answer: do not ask again.
- Frames of scared may be deleted only after it is public and the package is checked (disk 17 GB free).

## B. daisy, 23:13 (1 Jan)
- Builders done: c01 c03 c05 c06 c07a/b. Still running: dy2 (c02, hesab4), dy4 (c04), dy8 (c08). dx6 (repair c06+c07a) started.
- Unit `daisy_chain` (log research/jan1_daisy/chain.log): dy8→dvC→dx7, dy2→dvA→dx1, dy4→dvB→dx3, all by itself; quotas return 00:51 and ~03:06.
- Unit `daisy_r1`: first render of c01 c03 c05 c06 c07_n1*, log longform25/daisy/render.log (4 workers).
- NEXT: look at the sheets of the rendered chapters, motion QA, then after CHAIN DONE: `fk longform25/daisy finish --full-qa`, synccheck, package, own texts back from research/jan1_daisy/texts, show the owner. Upload only after the owner's yes.

## OWNER ASLEEP since 23:45 (1 Jan): "hecne sorucma", decide alone; also make ONE MORE film; "sahmat olmasin" (no chess). No upload of daisy or enemyking before the owner's yes.
## B2. daisy, 23:45
- Motion QA 0 hits: c01 c03 c05 c06 c07_n1*. Unit `daisy_r2` renders c02 c04 c07 c08 (render2.log), then QA into research/jan1_daisy/qa/.
- Helpers out of quota: .codex back 00:51, hesab4 02:50, seats 03:06; cx_* units wait by themselves.
## D. NEW FILM longform25/enemyking: "What If the Enemy King Was Your Dad and You Had No Idea?" (title score 98, 0 clones)
- Script v2 (126 lines, 16:31 est., 0 FAIL), voices 126/126 done on ElevenLabs account 4 (ELEVENLABS_API_KEY_4 in .env, about 34,700 left), BIBLE.md, storyboard.md, film.toml done. Unit `ek_time` = real timeline.
- Jobs in research/jan2_enemyking/*.body; critic ekcr queued; unit `ek_chain` (chain.log): 00:53 ekkt+ekct, 03:09 ekpa ekth ekpb, then builders ek1 ek2 ek3 ek4(c04+c05) ek6 ek7(c07a) ek8(c07b) ek9(c08), ekS sound.
- NEXT: read ekcr_REPORT, remake only changed voice lines (then timeline again BEFORE builders start), two thumbnails, lead notes ek_LEAD.md, reviews, render, package.

## 2 Jan 03:20
- daisy: reviewers dvA, dvC done, dvB running; repairs dx6 done, dx1 + dx7 running, dx3 after dvB (unit daisy_chain). Next: render changed shots, motion QA, synccheck, finish, package. Sound already mixed (remix if timing changes).
- enemyking: critic worked in, 8 lines re-voiced, timeline remade, texts + thumbnails ready; builders run by ek_chain, reviewers/repairs by ek_chain2. Next: render (5 GB), QA, package.
- Nothing is uploaded without the owner's yes.

## 2 Jan 04:35 daisy READY
- `~/Desktop/YouTube_uzun_videolar/daisy` complete (16:26, mp4, texts, 2 thumbnails). Motion QA 0 hits, sync sheet of 189 sounds looked at, -14.1 LUFS. master says FAIL for 8 silences and 18 still pictures: planned (Crow's stillness, SOUND.md).
- Not uploaded: waits for the owner's yes. Playlist + pinned comment (texts/pinned_comment.txt) after it is public.
- enemyking: c01 looked at (strong); builders/reviewers run (ek_chain, ek_chain2). Next: render, QA, package.

## 2 Jan 05:00 enemyking
- All chapters built (c08 rough, ek9 finishes it). Lead changed bubbles, garland, low cameras in c03/c04/c05 (see ek_LEAD.md). First full render running: unit ek_r1, longform25/enemyking/render1.log (28,370 frames).
- Codex seats empty until 08:06 (.codex 05:53, hesab4 08:00); ek2, ek3, ek9, evB wait by themselves, then evA/evC and exA/exB/exC (ek_chain2).
- Then: render changed shots, QA, sync sheet (same way as daisy: scratch cs.py idea, 189 contacts), finish, package, texts from research/jan2_enemyking/texts, thumbnails ek_t1/ek_t2.

## 2 Jan 12:35
- PC was off 04:50-11:29, everything had stopped. Restarted: ek2, ek3, ek9, evB, ek_chain2 (reviews + repairs), ek_r1 (render goes on).
- Owner asked when to publish daisy; I proposed tonight 2 Jan 22:00 (Baku), waiting for the yes. enemyking after it, 3 Jan at the earliest.

## 2 Jan 15:06
- Owner said YES in chat: daisy public on WhatIfVille TODAY 2 Jan 22:00 (upload, A/B thumbnails, pinned comment after it is public, playlist "What If School and Family Got Weird?"). PC restarted 14:58, first upload did not happen; upload window open again in Chrome "Uni" (Profile 3, channel UC_xu2znsq6bMu4XTtijAuuw), owner must pick the mp4. NOT the other browser: that one is IFJitsu.
- enemyking: all builders, reviews and repairs done (CHAIN2 DONE 13:34). Render of changed shots: unit ek_r2, render2.log. Then lead look, film-wide QA, dupshots, sync sheet, finish, package. Lead point from exA: a kit function draws in camera coordinates, see exA_REPORT.md "For the lead".
- Disk 6 GB free: bodyguard (public) frames + segments = 5.5 GB, ask the owner before deleting.

## 2 Jan 15:30 daisy SCHEDULED
- youtu.be/NU503taEj2c on WhatIfVille, public 2 Jan 2027 22:00 Baku; A/B thumbnails 1+2, playlist School and Family, end screen last ~5.5 s, checks clean. After 22:00: post + pin texts from package pinned_comment.txt (owner's yes given); a session cron at 22:04 does it only if Claude Code is still open, otherwise do it by hand. Judge 4 Jan 22:00.
- bodyguard frames + segments deleted with the owner's yes: 12 GB free.

## 2 Jan: OWNER CHANGED THE PLAN
- daisy goes public NOW (not 22:00), enemyking goes public TODAY 22:00 on WhatIfVille (owner's yes in chat; owner must pick the mp4). Finish enemyking first.
- 15:22 daisy PUBLIC, A/B running, comment posted + pinned. Judge 4 Jan 15:20.
- 15:40 enemyking: whole film looked at (good), render2 done, render3 (chapter transitions) + film-wide motion QA (research/jan2_enemyking/qa_c0?_.txt) running, 8 sound times moved onto the picture, unit ek_fin = finish afterwards (longform25/enemyking/finish.log). Then look at master, package to ~/Desktop/YouTube_uzun_videolar/enemyking, owner picks mp4, schedule 22:00 on WhatIfVille, pin the comment afterwards.

## 2 Jan 16:05 enemyking READY
- Package ~/Desktop/YouTube_uzun_videolar/enemyking complete (15:46, mp4 466 MB, texts, 2 thumbnails png + jpg). Motion QA 0 open hits, -14.1 LUFS, 8 planned silences + 11 planned still pictures. Not listened to by ear.
- NEXT: owner picks the mp4 in the open Studio upload window (Profile 3, WhatIfVille) -> fill in, A/B, playlist "What If School and Family Got Weird?", end screen from latest video, schedule 2 Jan 22:00 (owner's yes given), pin the comment after 22:00.

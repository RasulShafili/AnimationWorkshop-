# nevermiss — What If You Never Missed?
2026-12-15: topic picked by owner (option 1 of outlier scan). Script v1 lines.py written + crush line strengthened on owner request (thumbnail uses Maya blushing). Awaiting owner OK on script.
- 2026-12-15 eve: owner picked Brian narrator, script frozen. voices_eleven.py adults DONE (72 lines: N=Brian, DAD=Chris, MOM=Sarah,
  CRANE=Callum, ANNOUNCER=Charlie; eleven_v4 + TAGS dict; vo/eleven/*.mp3 → vo/*.wav + vo16/*.wav). Whisper QA clean (only digit formatting).
  Adult VO 7:53. ~7,830/10,000 free credits used. KIDS (BEN, OMAR, ROSIE, MAYA, TOMMY; 606 chars) wait for owner's $1 Starter →
  Voice Design (API design is paid-only: 403 feature_not_available) → set VID + `python3 voices_eleven.py kids`.
  Preview for owner: eleven_samples/PREVIEW_brian_c01_c02_c08.mp3. Next phase after kids: storyboard.
- 2026-12-15 eve: owner picked Brian narrator, script frozen. voices_eleven.py adults DONE (72 lines: N=Brian, DAD=Chris, MOM=Sarah,
  CRANE=Callum, ANNOUNCER=Charlie; eleven_v4 + TAGS dict; vo/eleven/*.mp3 → vo/*.wav + vo16/*.wav). Whisper QA clean (only digit formatting).
  Adult VO 7:53. ~7,830/10,000 free credits used. KIDS (BEN, OMAR, ROSIE, MAYA, TOMMY; 606 chars) wait for owner's $1 Starter →
  Voice Design (API design is paid-only: 403 feature_not_available) → set VID + `python3 voices_eleven.py kids`.
  Preview for owner: eleven_samples/PREVIEW_brian_c01_c02_c08.mp3. Next phase after kids: storyboard.
- 2026-12-15 later: owner: cast need not be kids → teens 17 (Rosie 14), State Championship, 20,000 people; 9 lines re-recorded. Child voice design is blocked by ElevenLabs safety; young-adult designs work. 15 previews in eleven_samples/SEC_SESLER (ids design_ids.json) awaiting owner pick.
- Ben=WIV Ben 7KFuQ6QildjS2Dsxi5Fz (BEN_2), Maya=WIV Maya dvnSEVCQ6vDz61zZEfSd (MAYA_1) saved to account; their 7 lines recorded. Omar/Rosie/Tommy picks pending.
- 2026-12-15 night: ALL VO DONE (85 lines, 8:24 voice). House voices in account: WIV Ben 7KFuQ6QildjS2Dsxi5Fz, WIV Maya dvnSEVCQ6vDz61zZEfSd,
  WIV Omar DcrNEA3xSROuf66LiMhp, WIV Rosie LiBiN3P3jwZbBz8WCrA5, WIV Tommy eLBeGGwPEgvI0vLVC1v3 (+ Brian/Chris/Sarah/Callum/Charlie premade).
  Full listen file: eleven_samples/FULL_VO.wav (pw-play). NEXT PHASE (new session): timeline.py real → storyboard (story-longform §5b engine,
  cast are 17-year-olds now: use adult-ish body height for teens, Rosie 14 a bit shorter).

## 2026-12-15 late — PHASE storyboard v1 (Claude-built)
- timeline.py real DONE (whisper venv: `../../tools/whisper-venv/bin/python timeline.py real`) → 8:41 (521 s), out/global|words|env.json.
- nm_cast.py (teens: BEN 443 px=1.76 m, ROSIE 398, OMAR 451 sweatband + brown head, MAYA 418 long hair + teal scrunchie,
  TOMMY orange buzz cut, MOM mauve (NOT teal, Maya owns teal), DAD luck, CRANE white suit + gold shoes, COACH cap+whistle,
  ORTIZ, TMOM, SCOUT, TEACHER, KID); draw(..., jersey="23").
- nm_sets.py: arena / arena_semi (tiers of 20k, VIP glass box, ad boards, court, hoop at 2230 facing -1), stands, vip, gym,
  driveway (day/dusk/night; hoop DRIVE_HOOP_X), locker (+locker_bench), hallway, hotel (night city), parking + reused kitchen,
  bedroom(_night), classroom, soccer, studio. Props: basketball, sock_ball, paper_plane, scoreboard, spider_cam, tiers.
- storyboard.py → out/storyboard.jpg (22 panels, 0 autoqa), big panels out/sb/.
- Known weak spots for the build: c08a crowd behind Rosie/Maya too big (scale rows down), Maya recoil arms odd; driveway night lit
  window box sits over the hoop backboard (move to the 2120 window); parking lamp posts cover the CITY ARENA sign; c02b Ortiz small.
- LOGIC QUESTION for owner: semifinal (c05, now a GROUP GAME) is vs Tommy's Owls (112–6) but the final (c08) is ALSO vs the Owls — a team that lost the
  semifinal can't play the final. Proposal: re-record c05_n1 as "On day fifteen, it's a group game. Live on TV." (Owls still qualify).
- NEXT: owner OK on storyboard (+ logic fix) → build shots (language shots_l/lcore_l pattern) → render → audio → assemble → Short.
- 2026-12-15: owner OK storyboard. c05_n1 re-recorded: "it's a group game" (old mp3 kept as c05_n1_semifinal_old.mp3); arena_semi ad boards say GROUP GAME. Timeline re-run.
- Timeline re-run 8:41 (521 s). Whisper adds a fake trailing 'you' to c05_n1 words (audio is clean) — ignore/strip in build. NEXT SESSION: build shots (copy language lcore_l/shots_l pattern, nm_cast/nm_sets/storyboard helpers) → sheets → render.

## 2026-12-15 night — BUILD v1 (Claude-built; Codex weekly limit 95 %, resets 2026-12-19)
- nmcore.py (copy of language lcore_l), shots_nm.py (160 shots, one painter per stage), render_nm.py, naudio_nm.py, assemble_nm.py.
- nm_sets: + roof, kitchen_night; driveway sky to 990 (black strip fix), night lit window moved off the backboard.
- Sheets all 9 chapters reviewed + fixed once: jumbotron now carries the score (final); spider-cam rests at (1750,330);
  driveway shooters face the hoop (+1, x≈1000); bed sitters use IT.lie_in_bed(sitting=True) (front seated read as standing);
  contracts lie flat / below faces; Omar on Tommy's shoulders = seated_pose; Maya shy hands at chest (ELBOW).
- Accepted autoqa: HANDS_LOW on walk cycles (Crane/Omar/Maya), HEAD_CUT/SUBJECT_LOST on inserts (shoes, contract, rim).
- SFX: sfx_library/nevermiss (new Freesound CC0 bounce/swish/arenacheer/crowdgasp/engine + links to luck/language; buzzer synthetic).
  Music-box phrases only c02_n4–n5, c03_n4b–n4c, c07, c08_n12–n13.
- out/final.mp4 = 8:41 v1. NEXT: full-size QA first 60 s + realism list (detail-and-realism), owner review, Short (Except Ben),
  thumbnail prompts (neon night, Maya blush), package.

## 2026-12-15 late night — QA v1 → v2 + Short + package
- Subagent full-size QA of 0–60 s (+ coarse whole film). Fixed in v2: shooter grip narrow + held_ball sits IN the hands (was floating
  1 ball above spread hands — HIGH in the hook close-up); ben_eyes/freeze breathe (knee dip); CAMHOME (1660,300) away from rim,
  cables thinner 9aa3b3/2px; Rosie holds her sign (was floating); trophy ghost "dust" box removed + wider plaque; paper ball falls
  to the floor after hitting Mom; driveway c02_n2 Ben shoots AT the hoop, ball clangs off backboard into Ortiz's window;
  hotel contract lies flat on the quilt; scholarship paper gets fingers. v1 backup: shots_nm_v1.py, nm_sets_v1.py, out/final_v1.mp4, out/frames_v1/.
- NOT fixed (left for owner review): kitchen-intro pacing 0:27–0:60 (slow two-shots), scoreboard clock frozen at 0:03 (narrative freeze),
  Ben half-cut at left edge during Rosie's line (0:52–0:60), Omar on Tommy's shoulders reads stacked (7:12), popcorn label behind head (5:00).
- Short: short/lines.py (Except Ben, Brian VO, s2_c1 reuses c05_c1), short_nm.py → out/SHORT - Except Ben (Never Missed).mp4 45.6 s -14.3 LUFS.
- Package texts in ~/Desktop/YouTube_uzun_videolar/nevermiss (title, description w/ facts, tags, short_text, gemini_thumb_prompt A/B/C).
- 2026-12-15 night v3: owner review fixes (hoop faces -1 = pole on garage side, door x=190 off the window, limo s1.0 behind walkers,
  Mom behind table (table redrawn after sitter), Ben inside bus pane BUSWIN, soccer extras off the goal + purple not pink).
- v4: subagent full-film QA fixes: teen_crowd (no kids' heights, no puff buns), Omar sits on CHAIR asset (side view), 6:00 lawn box removed,
  Show-off note lies on Maya's desk, insert without fake hands, locker door hinged at left bank (650–740), Owls card in Tommy's hand,
  GO OWLS card from fan's hands, real wallet, postcard stamp off the text, Rosie kneel hands apart (no low hands), shoulder ride
  (Omar clipped above Tommy's shoulders + shins), studio Ben x=470 + popcorn panel covers the old luck meter. Backups shots_nm_v1/v2.py.

# grandma — "What If Your Grandma Woke Up 12 Years Old?" (IFNation house format, ifnlib)
Started 2026-12-08. Owner decisions: topic Grandma Woke Up 12, hero hoodie BLUE (fixed for all films), length 12–14 min.
Owner: only ~14% weekly limit left → keep phases tiny, no subagents without asking.
Script v2 APPROVED (owner: "uzat və başla"): 104 lines, 2,097 words ≈ 12.9 min; turn 41%, low point 68%, climax 77%, decisive line 83%.
Done 2026-12-08: VOICES map in lines.py, refs copied to vo/refs, `newfilm.sh strength grandma` (old rlib engine files copied — drawing must switch to ../ifn/ifnlib.py),
`voices.py grandma all` started in background (log vo/queue.log, vo/run.log).
NEXT SESSION: check vo/check.txt → timeline.py → build ifnlib sets (kitchen w/ door frame marks, homeroom, cafeteria, lawn w/ news vans, Pell apartment, stadium night + giant clock) → shots → QA → render → audio → package.
Old plan line: copy pipeline from ../strength (newfilm.sh) with ifnlib drawing → voices in background → sets → shots.

## Build phase 1 (2026-12-08, same session) — owner: "davam başla"
- NEW lean engine for the IFNation look: `gcore.py` (rlib sets baked bright + ifnlib chars, auto blink / mouth from env /
  bubbles with word reveal / chair under every sitter / walk cycle via pose "walk", grades day/night/warm/sad/stage, no captions)
  + `gprops.py` (desk, cake, photo 1964, doorframe marks, scarf, bunny, tv+lower_third, van, sign, candle_box, shoebox,
  vending, clock_big, easel, note_paper, needles, phone+views, crowd, custom `stadium` set, white_d/stadium_x sets).
- Shots: gsh_a (c01–c03, 59), gsh_b (c04–c06, 50), gsh_c (c07–c10, 85) = 194 shots, one-line X(...) each, on the FAKE timeline.
  Commands: `python3 gcore.py list | sheet A B out.jpg | render` (SP=6 workers → out/frames).
- Own QA on 3 sheets done (sa2/sb1/sc1): fixed arm sign (la up = NEGATIVE, ra up = POSITIVE), chairs, close-up framing, night grade, Pell beanie over eyes.
- Voices: 16/104 at the end of the session (~1 min/line). Do NOT `tail vo/batch.log` (huge progress bars) — use `ls vo/*.wav | wc -l`.
NEXT: voices done → vo/check.txt → `python3 timeline.py` (real) → re-check anchors (`gcore.py list`) → sheet QA (subagent, ask owner first)
→ `gcore.py render` → audio: strength/audio.py cues are film-specific — write a small new cue list (bed music + SFX: cake/candles, bus, crowd, phone ding,
shimmer on the transformation, clock tick at the stadium) → assemble (strength/assemble.py reads out/frames + audio) → package + thumbnail prompt.

## Session 2 (2026-12-09) — state before /clear
- Voices: all 104 done. c09_host1 text changed to "Ladies and gentlemen! Give it up for Granny Twelve!" (old take garbled); host1 + crowd1
  replaced with vo/alt/*_s31.wav, `voices.py . post` re-run → vo16 = 104. (c10_n4 flagged only for "doorframe" spelling — fine.)
  faster-whisper `transcribe(path)` fails (av metadata_errors) → load audio with ffmpeg to float32 and pass the array.
  NEVER `pkill -f "voices.py grandma"` inside a command line — it kills its own shell.
- `python3 timeline.py` (REAL) was started (whisper align, a few minutes). Check: `tail -2` of its output / `head -c 300 out/global.json`,
  total should be ~13 min. If it did not finish, run it again.
- NEW `gaudio.py` written for this film (beds from gcore shot sets, SFX cued by script words, plucked score per chapter mood,
  silence before the wish, warm theme after). Not run yet — may need anchor fixes (word not found → edit that cue).
NEXT (after /clear): 1) confirm timeline done 2) `python3 gcore.py list` + check shot lengths (awk: gaps <1.2 s or >9 s)
3) one sheet over changed/long shots 4) `SP=6 nohup python3 gcore.py render &` (frames → out/frames, use systemd-inhibit)
5) `python3 gaudio.py` 6) `python3 assemble.py draft` → look → `assemble.py final` 7) package to ~/Desktop/YouTube_uzun_videolar/grandma
(title_and_description.txt with fact sources: mosquito ringtone ~17 kHz, Apollo 11 ~600M viewers, Jeanne Calment 122, kids grow ~5–6 cm/yr) + Gemini thumbnail prompt.
- Real timeline DONE: TOTAL 692.4 s = 11.5 min (voices faster than planned). 26 shots shorter than 1.2 s on the real timing
  (two anchors too close): c01_n1_She's c01_briggs1_0 c02_n2_0 c02_ruby1_0 c02_n5_Mom c03_n3_0 c03_brick1_0 c03_n7_Brick c03_n9_0 c03_n12_0
  kai_films news_math c04_n5_0 c04_leo1_0 c04_n7_0 tv_pell_full c06_n1_0 c06_n3_They c07_n4c_It's c07_n5_0 c07_n6_And c07_n8_Kai c07_n8_Mom
  c08_n2b_0 c09_n3_0 c09_n8_0 → fix FIRST (move the next shot's anchor word later / add off= / merge), or add timeline EXTRA pauses
  (timeline.py EXTRA = {line_id: s}) — also lengthens the film toward 12 min. Shell locale prints decimals with commas.

## Session 3 (2026-12-09)
- gcore.fix_short(): after load, every shot ≥1.2 s (borrow from previous shot, else push next) → 194 shots, min 1.2, none >9 s.
- Render started: `SP=8 systemd-inhibit python3 gcore.py render` → out/frames (20,772 frames, ~500/min; log out/render.log). Resumable.
- gaudio.py ran OK (fixed c04_n1 "It" → n=2, crowd() guard) → out/audio.wav, −14.4 LUFS, 692.4 s.
- package.py rewritten for grandma (chapters, description with facts, tags), gemini_thumb_prompt.txt written (3 variants, A recommended).
NEXT: frames done → `python3 assemble.py draft` → contact sheet QA → `assemble.py final` → `python3 package.py`.
- DONE 2026-12-09: render → draft sheet QA (fixed c09_n4 Pell: head cut + cake over face → reframed, new gprops.candle1 in hand)
  → final.mp4 (11:32, 1080p, −14.4 LUFS) → package in ~/Desktop/YouTube_uzun_videolar/grandma. Nothing posted. Awaiting owner review.

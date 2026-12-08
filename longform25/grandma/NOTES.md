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

# asleep — "What If Everyone Fell Asleep Except You?"
Started 2026-12-07. Owner picked idea #1 (of 4; "hear thoughts" was already made). Outliers: "Only Person Left on Earth" 207k (6.8x).
Script v2 in lines.py (v1 kept as lines_v1.py; owner: make it more interesting → Dad on Flight 714, Crane heist + orange earplugs, lion payoff, twist). AWAITING APPROVAL.
Timeline inside the story: 7:02 PM hum → ~8:10 news map (fuel 2 h) → ~8:30 Nora (61%) → ~9:10 tower, headphones die → 9:14 alarm alert.
Next phase (after approval, new session): `pipeline/newfilm.sh timecoin asleep` (keeps lines.py) → voices.py asleep all (background)
→ timeline.py fake → sets (Leo's house kitchen/stairs/room, suburban street, highway, ice cream shop, toy store, stadium + big screen,
news studio + world map, bus station, bridge/fire truck/roofs, train roof over river, zoo street + ice cream truck, tower exterior,
control room, world montage of waking, news morning) → shots → QA → render → audio → package.
Thumbnail idea: Leo awake in headphones in a sea of sleeping people, battery 1% on the headphones.

## Build phase (2026-12-07, session 1) — owner said "ok başla"
- Script v2 APPROVED. Timing fix after approval (fuel/clock logic): c02_n1, c05_n2, c05_n3 (video call, sound off — Leo must never hear the hum), c07_n4, c09_n2 (guards SEE — they wear earplugs), c10_n3, c12_n1 text changed →
  **their voices were queued with the OLD text → after the queue ends delete vo/ + vo16/ wavs of these 5 and regenerate.**
  Story clock: 7:02 hum · ~8:05 news (fuel 1h45) · ~8:35 Nora (61%, fuel 1h15) · ~9:10 tower (fuel 40 min) · 9:14 alert · +30 min landing.
- Engine: `newfilm.sh timecoin asleep`; kitbase.py + qsets.py kept (seeiq); kit.py REWRITTEN for asleep; asets.py = new night sets.
  core.F sets RING[0] = 0 (no timecoin wrist rings). test_cast.py = quick cast sheet.
- Shots (on the FAKE timeline): sh_a c01–c03 (42), sh_b c04–c06 (37), sh_c c07–c09 (49), sh_d c10–c12 (37) = 165 shots.
  One self-QA pass per file on 400-px mini sheets (scratchpad mini.py over out/qa/fNNN_85.jpg), ~30 fixes: chef face in cake, cockpit framing,
  plane_seat, Ivy face in potatoes (geo()), truck SECURE text mirror, earplug on the ear side (not the cheek), ice-cream-truck window clips,
  giraffe head at the bus-stop leaves, hilltop set (hill_night had rain), Crane desk under his head, car_night framing, laptop below faces.
- audio.py cues REWRITTEN for asleep (humd drone = the hum, snore, growl, sneeze, plane_d, beeps, scoop; KIND for asets; MOOD map c01–c12).
- Known leftovers for the real-timeline QA: Leo lying (c09_n7/e01/e10) draws hand-made headphones — check placement; d06 hearing-aid insert crude;
  d24 chase order; stadium crowd shots sparse; check every typed bubble doesn't cover a face; check LONG/STATIC flags after real timing.
Next phase (new session): wait for voices (`vo/queue.log`, ~5 min/line) → delete + regenerate the 7 changed lines (c02_n1 c05_n2 c05_n3 c07_n4
c09_n2 c10_n3 c12_n1) → `python3 timeline.py` (real) → `python3 ../pipeline/qa.py asleep` full QA in subagents (strict 640 px) → fixes →
`python3 audio.py` → `python3 show.py render` → assemble.py → package.py (title/description/chapters, srt, Gemini thumb prompt).

## Session 2 (2026-12-07 16:15)
- Voices 24/68 at 16:15 (~1.5 min/line). Background `vo/chain.sh`: waits for voices.py (pid 6243) → deletes the 7 changed lines
  (vo, vo16, check.json) → `voices.py asleep all` again → writes CHAIN_DONE in vo/queue.log. ETA ≈ 17:35.
- After CHAIN_DONE: read vo/check.txt → `python3 timeline.py` → QA → audio → render → package (see above).
- 18:23 voices all 68 ok; real timeline 9:15 (555.1 s); audio.py done → out/audio.wav. QA round 1 → FIXLIST.md (~60 items).
- ~18:50 four fix subagents, one per sh_a/b/c/d (no shared-lib edits). Then: re-QA changed shots → render (`python3 show.py render force`)
  → assemble.py final → package.py → copy to ~/Desktop/YouTube_uzun_videolar/asleep. OWNER ASKED: shut the PC down when everything is finished.
- ~18:55 round-1 + round-2 fixes done (167 shots; sh_a/b/c/d edited, kit.headphones side cup → grey). Final render chain `out/finish.sh`
  (render force → audio → assemble final → package → ~/Desktop/YouTube_uzun_videolar/asleep). Then spot-check final.mp4, run tools/sync_github.sh, shut down (owner asked).
- 19:10 DONE: final.mp4 9:15 1080p -14.3 LUFS, package in ~/Desktop/YouTube_uzun_videolar/asleep, GitHub synced, PC shut down (owner asked).

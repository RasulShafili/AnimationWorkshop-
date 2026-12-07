# strength — "What If Your Strength Doubled Every Day?"
Started 2026-12-07. Topic from the long-form outlier scan (Muscles Double Every Day 1.34M/6 d, 8k subs). Owner picked option 1 and said "başla".
Script v1 in lines.py (63 lines, ~1,710 words ≈ 9 min). AWAITING APPROVAL.
Ladder: wish → day1 jar/arm wrestle → d2-4 toothpaste/door handle/bed → d5 dodgeball through the gym wall → d7 car off Dante (viral)
→ d10 cost (pen explodes, steel spoon, can't hug Mia) → d13 General Hale → d16 cargo ship in canal → d18 sneeze blows out the street
→ d20 desert bunker, Hale wants a weapon, Owen refuses → d25 earthquake, dam cracks, the jump → holds the dam 40 min, Dante carries Mia
→ d30 alone on a mountain → d31 reset, first hug → Mia's wish, lid in the wall, "Day one" (part 2: doubles every hour).
Voices: N narrator, OWEN max, TESS zia, MIA lily+kid, MOM mom, DAD doctor, DANTE brock, HALE = copy ../mafia/vo/refs/hale.wav.
Next phase (after approval, new session): `pipeline/newfilm.sh asleep strength` (keeps lines.py) → copy refs → voices.py strength all (background)
→ timeline.py fake → sets (house kitchen/bedroom, gym, parking lot, news, canal + cargo ship, street, desert bunker, dam + canyon + valley town, mountain top)
→ shots → QA → render → audio → package. Engine needs: day counter stamp "DAY n · xN", cargo ship, dam + crack + water jets (water25/flood helpers).

## Build phase (2026-12-07/08) — owner said "ok başla"
- Script v1 APPROVED. Engine: `newfilm.sh asleep strength`; kitbase.py + qsets.py + asets.py copied from asleep; skit.py = this film's cast/props
  (OWEN, TESS, MIA, MOM, DAD (hard hat, dam only), DAD_HOME, DANTE, HALE, SOLDIER, COACH, REPORTER, AGENT, SAILOR; day_hud/day_flip counter,
  jar, cake13, bunny, notebook, steel_spoon, pen burst, paper_contract, handprint, wall_hole, shock_ring, army_truck, news_van, cargo_ship,
  crack, rock_slab, bed_frame, blown_window, shards, views_counter, toothpaste, car_door_handle). gsets.py = new sets (dam_face, dam_side,
  canal, base_ext, parking, peak_night, valley_hill, sky_jump, town_dawn).
- `from skit import *` does NOT export _names: import _clock/_window from sets in each sh file.
- Shots: sh_a c01–c03 (29), sh_b c04–c06 (36), sh_c c07–c09 (32), sh_d c10–c12 (46) = 143 shots on the FAKE timeline.
- QA: own pass on sh_a; one subagent over overview pages for sh_b/c/d (3 reports, ~50 fixes applied), round 2 running.
- Anchor gotcha: `@S(line, word)` takes the FIRST occurrence — fixed "and"/"The"/"A"/"lift"/"Every."/"Day" n= on several shots.
- audio.py cues REWRITTEN for strength (water, boom, rotor, flipday + reused atoms); validated on the fake timeline.
- Voices: `voices.py strength all` running in the background (slow: ~5–6 min/line while QA renders run).
Next: voices done → read vo/check.txt → `python3 timeline.py` (real) → full QA (subagent) → fixes → audio.py → `show.py render force`
→ assemble.py final → package.py → copy to ~/Desktop/YouTube_uzun_videolar/strength + Gemini thumb prompt.
- 2026-12-08 ~00:30: QA round 2 fixes applied (car on palms, egg in palms, skid, Mia on shoulders, night tint on base_ext, sofa → standing, etc.).
  Voices 28/63. `out/after_voices.sh` (background) waits for voices.py, then runs timeline.py (real) → qa.py (all) → overview pages
  out/ov/real_N.jpg → audio.py, and writes AFTER_VOICES_DONE in vo/queue.log.
  NEXT SESSION: check vo/check.txt (bad takes) → QA subagent over out/ov/real_*.jpg (real timing: caption vs picture, LONG/STATIC in out/qa/report.txt)
  → fixes → `python3 show.py render force` → assemble.py → package.py → ~/Desktop/YouTube_uzun_videolar/strength.
- 2026-12-08 QA phase: voices 63/63 ok (vo/check.txt clean), real timeline 8:58 (538 s, 143 shots), audio.wav written,
  overview pages out/ov/real_0..17.jpg. Real-timeline QA subagent launched → fix list next, then render force → assemble → package.
- QA round 1 (real timeline) → out/FIXLIST.md (53 items). Cast fixed by me: rlib.py got hair "braids"/"buzz", extras "officer" (peaked cap),
  "mous", "medals", thicker glasses; skit.py: TESS braids, DANTE 430 px charcoal buzz, HALE tan officer uniform, AGENT navy suit (backup rlib.py.bak_qa3).
  4 fix subagents running (one per sh_a..d, shared libs forbidden). Next: fresh QA over changed shots → render force → assemble → package.
- QA round 2 sent to the 4 fixers (8 items + k10_family). Owner: too many tokens → after this: one small sheet check by me, then render force → assemble → package. No more QA rounds.
- Round 2 fixes done + my sheet out/r3.jpg OK. out/finish.sh = audio → render force → assemble final → package (running).
- 2026-12-08 FINISHED: final.mp4 8:58 1080p (mean -17.7 dB), package → ~/Desktop/YouTube_uzun_videolar/strength (mp4, srt, title/desc/tags, Gemini thumb prompt A/B/C). Nothing posted.
  GOTCHA: package.py was still the asleep copy → overwrote the asleep package (restored by re-running asleep/package.py). After newfilm.sh ALWAYS edit package.py OUT/TITLE/filename first.

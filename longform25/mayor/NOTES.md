# mayor — "What If You Were Elected Mayor at 12?" (IFNation house format)
Started 2026-12-10. Owner chose the topic + length 10–12 min. Script in `lines.py` (106 lines, 2,023 words ≈ 12.4 min,
dialogue 6.7 %). Hero OWEN in the BLUE hoodie. Cast, places, facts and world rules in the `lines.py` docstring.
Beats: gets bigger 23 %, turn 36 %, wave 1 (Kai) 40 %, wave 2 (family) 50 %, low point 62 %, climax 69 %, decisive line ~80 %.
Reserved colours: BLUE Owen, ORANGE Kai, PINK Rosie, RED Mom, GREEN Dad; extras neutral greys/browns.

## NEXT
Owner approves the script → `pipeline/newfilm.sh invisible mayor` → copy gcore/gprops/gaudio + vo/refs from invisible →
`voices.py mayor all` in the background → Codex sets (isets-style: gym, City Hall office, house kitchen, school cafeteria,
bus stop rain, talk-show studio, river park day + night storm with levee/slide/stage/countdown) → shots → QA → render → audio → package.
Follow story-longform SKILL §11 (Codex workflow) and the invisible NOTES.

## Session 1 (2026-12-10)
- Owner APPROVED the script ("başla"). newfilm.sh invisible mayor run; gcore/gprops/gaudio copied (gaudio cues + package.py
  still contain invisible text → rewrite later). vo/refs copied. `voices.py mayor all` running (log vo/run.log).
- Old sets kept as isets_invisible_ref.py. Codex job "sets" running (prompt codex_sets_prompt.txt → report_sets.txt, sheet out/sets1.jpg).
- OWNER 2026-12-10: glasses + dog tail were wrong in invisible. In the cast job Codex must render a glasses test sheet (Dad, Doris: front, turned L/R, close-up, wide) before any shots; no dog in this film (pigeon/birds only as tiny props).
- Codex sets job DONE (13 sets + crown, out/sets1.jpg checked by me). Fix round 1 (codex_sets_fix1.txt: crowd scale, slide top
  attached to roof, studio host desk + audience, storm river high + sandbag-line variant, Kai dark-brown ball head) was STARTED and
  STOPPED at the owner's request on the night of 2026-12-10 → re-run tomorrow with codex_sets_fix1.txt (fresh `codex exec`, or
  `resume --last`); isets.py may be half-edited — render/check the sheet first. Voices: 106 vo/*.wav + 106 vo16 files exist, but
  voices.py was stopped before it finished (Whisper check / re-takes?) → re-run `python3 pipeline/voices.py mayor all` and check what it does.
NEXT after sets: Codex cast job (glasses test sheet first, see owner rule above) → shots c01–c03.

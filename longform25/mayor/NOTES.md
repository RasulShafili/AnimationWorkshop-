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

## Session 2 (2026-12-10 morning)
- Re-started Codex fix round 1 (resume session 01a25cf0…, prompt codex_sets_fix1b.txt → codex_sets_fix1b.log, tail in report_sets_fix1.txt).
- Re-started `voices.py mayor all` → vo/run2.log.
- Sets fix round 1 DONE (out/sets1.jpg checked by me: all 5 fixes OK). Codex cast job started (codex_cast_prompt.txt → codex_cast.log / report_cast.txt):
  storm sandbag/crowd touch-up, cast, glasses test sheet out/glasses_test.jpg, msh_a.py c01–c03 + sheets. Voices: 11 lines still in re-takes (vo/run2.log).
- Cast job DONE: msh_a.py = 92 shots c01–c03 (fake timeline), sheets out/c0{1,2,3}_final.jpg; glasses_test.jpg checked by me = OK.
  Voices finished: 8 lines still flagged bad (c01_grim1 c03_owen2 c05_n2 c06_n4 c07_n1 c07_n3 c08_owen6 c10_rosie1) → pick from vo/alt.
  QA of c01–c03 sheets running in a subagent.
- QA c01–c03: ~25 fixes → Codex job codex_shots_fix1.txt (log codex_shots_fix1.log, sheets out/c0X_fix1.jpg).
- c01–c03 fix1 re-QA: all fixed except slide route + polish → codex_shots2.txt (those fixes + msh_b.py c04–c06), done-flag out/.shots2_done.
- 12:20 QA round 3 (c03 fix2 + c04–c06) → codex_shots3.txt (fixes + msh_c.py c07–c08), done-flag out/.shots3_done.
- 2026-12-10 ~12:30 OWNER: Claude weekly budget at 5 % → Codex finishes the film alone. chain_finish.sh waits for the round-3 job, then runs
  codex_finish.txt (c09–c10, self-QA all chapters, voice picks, real timeline, render, audio, package; no posting) → codex_finish.log, flag out/.finish_done.
  Next Claude session: only final QA of the finished video (contact sheet via subagent) before the owner posts.
- Claude wrote the package texts in ~/Desktop/YouTube_uzun_videolar/mayor/ (title.txt, description.txt, tags.txt, thumbnail_prompt.txt).
  Codex: KEEP them, only add the chapter timestamps into description.txt and put the video next to them.
- NOTE: Codex's sandbox can only write inside longform25/mayor (+/tmp), so it may fail to write ~/Desktop/YouTube_uzun_videolar/mayor.
  If so, copy the final mp4 there by hand (cp) and paste the chapters into description.txt.

## Final job — Codex
- Added c09–c10 to msh_c.py. Real timeline 655.79 seconds (10:55.79), 106 voice lines, 2,023 aligned words. Shot count 257, by chapter 17 / 42 / 33 / 12 / 26 / 20 / 28 / 53 / 18 / 8.
- Visual review used the previous sheets, a new full-film provisional pass, multiple real-timing samples within each shot, and targeted rechecks. The 1600-pixel chapter sheets are out/c01_final.jpg through out/c10_final.jpg. The zoom pages with 640×360 panels are in out/qa_final/.
- c01: Reframed nachos, handshake, key and post-election shots to reduce accidental character and scoreboard crops.
- c02: Added posts behind the playground notice. Reframed the signing as an insert, put the grip over the pen, and moved Owen out of the cafeteria bench geometry and away from the pizza in the wide.
- c03: Added desk support for the Stubbs photo. Cleared the fountain footprint in the crowd and checked the slide route and studio sofa continuity. Checked neutral diners and the attached dog tail.
- c04: Reframed and rescaled the route-seven bus so the transit label and vehicle size read. Checked the wrist grip in the fall and the sling on the news.
- c05: Added a brim and badge to Reed's cap and kept the head color consistent. Checked the seated studio shots. Grounded the cereal box and bowl on the same counter.
- c06: Removed election-heading remnants from the play board, widened the labelled first-row chair compositions, and checked the chair count, Dad's held hard hat and office/window slide continuity.
- c07: Kept the voicemail insert on the City Hall desk and holder. Checked Doris's cup and glasses, the pigeon, phone exchange, cake fork and office chair.
- c08: Removed foreground heads from timer inserts, shortened high crowd rows where they crossed the slide, supported the live board on the ground, stopped double movement on Owen's stage descent, lowered the pizza poster to show its holder's face, and matched Reed's cap. Checked high brown water, the wall crack and leak, roof-to-bank route, sandbag stack, handoffs and detached tube. Bubbles now start with the first visible word on the correct dialogue cut, eliminating the empty bubble during Owen's breath.
- c09: Removed the extra chair behind Grimsby, cleared Dad from the replacement levee sign, put Owen on one front-row seat and separated him from Rosie in the staging. Animated the clapping hands. Removed the second dining set behind the crown workbench and lowered the workbench so Rosie remains visible and can reach the crown. Checked tape, glitter and OWEN lettering.
- c10: Mirrored the gym and nachos opening, showed the 9,000 / 1 write-in result, the shrug, taped crown and Rosie's dialogue. Adjusted framing to clear cropped scoreboard text from her coverage.
- Whisper small.en and base.en compared existing c05_n2/c06_n4 and both alternates. Kept the original c05_n2 because the alternates were as ambiguous or less consistent. Replaced c06_n4 with trimmed r1 because base.en recognized the full phrase more reliably. Both alternates still transcribed “asked” on small.en. The backup and transcripts are under out/.
- Python timeline.py produced the real word timeline. Short adjacent inserts borrowed up to 0.25 seconds from the same narration line. systemd-inhibit --what=sleep:idle failed with a system-scope D-Bus permission error, so the gcore render proceeded without an inhibitor.
- Files updated in this job include msh_a.py, msh_b.py, msh_c.py, gcore.py, gprops.py, isets.py, gaudio.py, package.py, qc.py, gemini_thumb_prompt.txt, vo16/c06_n4.wav and NOTES.md. Audio uses original synthesis and narration. The Desktop package directory is read-only from this workspace, verified with package.py. Staged the package in out/mayor/. No thumbnail rendered, no publication or upload.
- 2026-12-10 13:40 Codex hit its OpenAI limit after render+audio; Claude ran assemble.py final (10:56, 249 MB, -17.5 dB mean) and copied it + chapters into the package. Final QA still to do.
- Owner: ugly music at start+end → removed crowd beds + score in c01 and c10 (gaudio_v1.py = old), re-muxed final.mp4 (video copied).
- Short built (short.py → out/short_mayor.mp4, 47.6 s: c08_dad4 cold open + c01), copied to package with short_text.txt.

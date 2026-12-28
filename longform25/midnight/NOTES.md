# Midnight: "What If You Had Infinite IQ but Forgot Everything at Midnight?"
Status 2026-12-24 03:00: IN PRODUCTION (owner: "sesleri yazdir ve davam et").

## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| What did he write on his hand? | `c06_n8` | `c07_n11` | 80 |
| Will he forget Omar in front of eighty people? | `c01_n5` | `c07_n9` | 80 |
| Why midnight, of all times? | `c03_n9` | `c08_n2` | 90 |

## Logic
- At 00:00 everything since 1 December goes. What he learns at 00:01 lasts until the next midnight: so a call at 00:01 means he knows Omar at breakfast. Nobody saw it, because at that time everybody was asleep.
- Lists for 21 days (10 to 30 December): he adds one every evening, the Ben of the next morning finds it.
- After 31 December the reset point stays 1 December: he loses January too ("since the first of December").
- Critic (Codex) report: research/durable/mncrit_REPORT.md. Taken: the joke in two halves, the phone swiped too far, microphone off, clearer lies. Not taken: cutting the thirty-one mornings.
- Thumbnails drawn: research/thumbs_v4/midnight_a.png (11:59 / 12:00, the lead's choice) and midnight_b.png.
- 2026-12-24 02:45: free preparation running on Codex: mnplaces (mn_places*.py, PLACES.md) and mnboard (storyboard.md, library_map.md); flags research/.done_mnplaces, .done_mnboard. Voices need about 7,150 ElevenLabs characters (about 21,000 left on account 2): only after the owner's OK.
- 2026-12-24 02:57: voices made with the owner's OK (94 lines, 7,562 characters, account 2), whisper check: no differing line. Timeline real 548.55 s = 9:09. Storyboard 219 shots, 0 FAIL. Places looked at by the lead: good.
- COUNTDOWN: the voices need 14.5 s from "Ten" to zero; panel and watch follow the spoken numbers (see research/durable/mn_LEAD.md c07).
- 2026-12-24 03:15: STOPPED (03:17) at the owner's word ("heleki dayan, sabah davam edersen"). Kit finished (mnkit). The four builders mnA (c01 c02), mnB (c03 c04), mnC (c05 c06 c08), mnD (c07) and mnfix1 (palm = left hand, bigger laughs, UNPAIR, stranger's face) were stopped in the middle: first versions of c01, c03, c05, c07 exist (shots_c0N.py, no final render, not reviewed); c02, c04, c06, c08 are missing; mnfix1 is nearly done (its work copy _mnfix1.py is not moved into place completely). TO CONTINUE when the owner says so: `research/durable/cxjobs.sh mnA mnB mnC mnD mnfix1` (they go on from research/durable/<name>.md), then `fk longform25/midnight sheet --mid`, lead looks at all 219 shots, adds MUST points to research/durable/mn_LEAD.md, then mnqA-D + mnS (job files are ready), then `fk longform25/midnight finish --full-qa`. Package texts and thumbnails are in YouTube_uzun_videolar/midnight.
- 2026-12-24 16:15: owner said go on; all 8 chapters built (216 shots, motion QA clean per chapter), lead looked at all of them (points in research/durable/mn_LEAD.md). Running: mnfix2 + reviewers mnqA-D. Next: mnS (sound, job file ready), look again at the changed shots, `fk longform25/midnight finish --full-qa`, mp4 into YouTube_uzun_videolar/midnight.
- 2026-12-24 16:52: FINISHED, 9:09, 216 shots, package YouTube_uzun_videolar/midnight. Full motion QA 16,456 frames 0 hits; -14.0 LUFS, -1.0 dBTP; whisper 1,359/1,404 words. Master FAIL lines (5 silences, 2 freezes) looked at: intended. Music written by the lead ("tune" in film.toml: 60 64 67 69 = "Hi, I am Omar"; breaks off in c06_n6 and c08_n7). Owner has not watched it.
- 2026-12-25 14:10: CLEAN-UP after the Codex QA + lead's large look: about 28 errors fixed (hands hold things with grasp(), pointing finger = index_up(), photo arm, toast, ear, handshake), 61 shots rendered again; motion QA 0 hits; master FAIL lines = the same 5 planned silences and 2 planned holds. mp4 in the package REPLACED. Owner has not watched it.

## Stage clock fix (2026-12-26 01:51)
The hall clock shows seconds but stood still from c07_n1 to c07_n5. `mn_kit.clock()` now runs it: 11:57:00 up from c07_n1, 11:58:00 up from c07_n4, jump to 11:59:46 on "jumps" (c07_n5), 11:59:50 at "Ten". 19 shots re-rendered, motion QA 0 hits, master: only the known silences and freezes. Package mp4 replaced; old one in research/durable/midnight_v1_backup.
- 2026-12-26 20:35: RE-CUT opening (rule v4): recut.json + pipeline/recut.py -> out/recut/final.mp4 = package mp4. 9:08, only the empty first .9 s removed (c02_n3 kept: it explains the endless brain). No new voices. Same planned silences/holds as before, no new fault. Older cut = out/final.mp4, do not copy it over the package. Owner has not watched it.

- 2026-12-28 21:10: OMAR + ROUND HANDS (owner): new Omar from la_cast.py (plain ears, flat-top cut, squarer jaw), every drawn finger replaced by lib_anime/la_hands.py, whole film rendered again (`render --force`, log omar_render.log). Coin behind the ear only in c02_n6 and c07_n6; phone tiles (assets/kit_days.jpg, kit_photos.jpg) redrawn, Ben's loop hair in them removed. Motion QA 1 false hit (text on the round palm). Good file = out/recut/final.mp4.
- 2026-12-28 21:45: SCHEDULED 2026-12-30 22:00, youtu.be/0frIUBD-yeE, A/B test midnight_c (first) + midnight_d.

# Giants: "What If You Were Raised by Giants and Thought You Were One?"
Status 2026-12-24 night: SCRIPT v1 only. No voices, no build. The owner approves story and voices first. Slot idea: 2026-12-31 22:00.

## Why this topic
- Family "raised by / grew up" = 37 % hits in our rival base (193 titles). "Raised by Giants?" 509,362 views (What1fy, 8.7x its median).
- Our exact title: 0 near-same titles (yt-dlp search 2026-12-24). The plain "Raised by Giants?" has 13, so never use the short title.
- Healer (script v3 ready) was put behind this one: its title finds only worship videos on YouTube, no demand to see.
- Opening follows the rival study: the odd world works in a funny scene at 0:00, no disaster and rewind.

## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| What does Dad hide at the door? | `c02_n2` | `c08_n3` | 88 |
| How does being small save a town? | `c01_n5` | `c07_n11` | 83 |

(Why Ben never grows is no mystery: the viewer sees it from second one, only Ben does not. He learns it in `c03_o2`, 30 %.)

## Plants and payoffs
step at the door c02_n1 -> planks c08_n3 | cut sandwich c02_n3 -> c06, c08_n4 | say three, pull on two c02 -> c07, c08_r1 |
"because they're far away" c02_d2 -> c03_n1 | thunder c04_n8 -> Rosie calling c07_r1 | bins c04_n6 -> socks c08_n5 | "thing" c05_o1 -> c06_n6.

## Production thoughts
- Scale 20:1. Never one wide with both at full height for a line of dialogue: Ben stands on the table, a shoulder, a hand, a window sill.
- Same rigs: MOM, ROSIE as LROSIE (6), OMAR, BEN exist. New: DAD (big, moustache, checked shirt). Voices: DAD is new; Rosie needs a younger read.
- Sets: giant kitchen (table level, floor level, door), giant bedroom shelf, hill, town street + river + church, Omar's kitchen, giant street edge at dusk.
- Thumbnail idea: a huge kind Mom face looks down at tiny Ben at his own little table next to a meatball bigger than him; words "SMALL GIANT?".
- 2026-12-24 night: script v2, storyboard.md draft written by the lead. Next: owner OK for story + voices (about 7,400 characters (N 6,435); DAD voice = Chris iP95p4xoKVk53GoZ742B, used before).
- 2026-12-24 night: owner approved the voices; 87/87 made (8,055 characters), checked with Whisper. Rosie pitched 1.03. gi_places.py: table, kitchen, door, shelf, hill drawn.
- 2026-12-24 23:35: all 174 shots drafted (shots_c01..c08.py, gi_places.py, gi_kit.py, cast.py) and looked at on draft sheets; audio_cfg.py (231 cues, 18 music phrases, 5 silences) mixes at the same level as strongmom. `python3 draft.py OUT.jpg c03_40-45` draws 3 frames per shot without touching keys. First full render = unit gir1, log research/gir1.log, then motion QA in research/giqa.log.
  Next: fix QA hits, look at every shot larger, easter eggs (book titles on the shelf, jam jar in gi_home), `fk finish --full-qa`, whisper check, package (texts are in YouTube_uzun_videolar/giants, thumbnail waits: Codex has no credits, prompt in thumbnail_prompt.txt).
- 2026-12-24 23:58: whole film rendered once, motion QA 124 hits -> 3 (the rest fixed or waived with a reason at the end of each shots_c0N.py). Fixed after looking: four arms on the bed (64), runners leaving too early (14, 122, 126), hands at Rosie's mouth (115), two churches (117), shoes under pyjamas (120), dark hill (113, 114), lid (101), splinter through the face (31).
  Easter eggs: books SAY NO 638x + FLY (DON'T LOOK) (gi_shelf), jam jar (gi_kitchen), medal LAST (Omar's wall), pigeon on the lamp post (gi_town only: other town variants have no lamp there). Final run = unit gir3, log research/gir3.log.
- 2026-12-25 00:05: **FINISHED, 9:11** (16,544 frames, 174 shots). Full motion QA 0 hits; master PASS (-14.1 LUFS, -1.4 dBTP); "FAIL silence" = the five planned silences in audio_cfg.holds(); whisper on final.mp4 1,375/1,400 words. mp4 + texts in YouTube_uzun_videolar/giants (byte-identical). OPEN: thumbnail (thumbnail_prompt.txt for Gemini), nobody has listened to the mix, owner has not watched it. Slot idea 2026-12-31 22:00.
- 2026-12-25 14:26: CLEAN-UP after the Codex QA + lead's large look: about 40 fixes, 56 shots rendered again; motion QA 16,544 frames 0 hits; the 5 silences are the planned holds(); sound the same except 342-349 s (dusk hill became a sunrise, its background sound followed). mp4 in the package REPLACED. Thumbnails: research/thumbs_v4/giants_a, giants_b (Codex jobs giThA, giThB). Owner has not watched it.
- 2026-12-25 14:28: thumbnail.png = LITTLE SISTER, thumbnail_2.png = I'M BIG (V4, Codex). Package complete.
- 2026-12-26 20:35: RE-CUT opening (rule v4): recut.json + pipeline/recut.py -> out/recut/final.mp4 = package mp4. 9:11, only the empty first .9 s removed. No new voices. Same planned silences/holds as before, no new fault. Older cut = out/final.mp4, do not copy it over the package. Owner has not watched it.

- 2026-12-28 21:10: OMAR + ROUND HANDS (owner): new Omar from la_cast.py (plain ears, flat-top cut, squarer jaw), every drawn finger replaced by lib_anime/la_hands.py, whole film rendered again (`render --force`, log omar_render.log). Good file = out/recut/final.mp4.

- 2026-12-30: opening re-cut and redrawn shots (research/openings/dec30/STATE.md, recut.json); package mp4 = out/recut/final.mp4, 8:56.8; thumbnails redrawn with the film cast and fingers. Motion QA clean or waived with a reason in the chapter files.

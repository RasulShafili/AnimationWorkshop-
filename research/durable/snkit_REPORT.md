# snkit REPORT (kit for longform25/sayno)

## Ready
- `cast.py` people, groups, wet clothes, continuity per line (`state`, `clothes`, `smiles`). `sets.py` routes all 38 storyboard keys: **no stand-ins**.
- `sn_kit.py`: TOK (one function), the smile that cannot stop, how it goes out, the fight and the "NO!", own smiles, Frame and shot helpers, page-turn transition, 6 inserts, about 30 props.
- `KIT.md`: ten examples + guide (faces, Frame, cameras, inserts, props, transition, continuity table, checks). Read it first.
- `motionqa_cfg.py`. Sheets: `assets/kit_faces, kit_props, kit_props2, kit_pages, kit_examples .jpg`.

## Use
```
from sn_kit import Frame, cut, frame
def c03_r1_tok(s):
    with Frame(s) as f: f.seat("ROSIE", "end_l", "table", yes="voice", turn=.35)
```
Clothes, wet hair, armbands, water, boxes, crowd and who must smile come from the line id. First picture: `first_cut()` in c01_n1 AND c07_n6 (import `first_picture` too).

## Checked
- All 38 keys bake (picture size, marks, camera). All ten examples render; sheet looked at.
- Motion QA, first 75 frames of each of the ten examples, stride 1: 0 hits (one real hit in c02_n2 found and fixed).
- `yes_state`: 4 wrong test shots warned, 2 right ones stayed silent.
- One frame each looked at: dialogue, pair (handshake, catch), walk, row, rescue, pull, fisher, driver, kevin + band, drifting armband, bin, page line, caught bubble, all inserts.

## Not verified
- No moving video was watched, only stills and motion QA. The new inserts, props and helpers outside the ten examples had NO motion QA: run `fk qa` on the finished chapters.
- Timing against the final voices: yes="voice" and f.said() read words.json, checked on c03_r1 only.
- No sound was made. KIT.md gives the rule for the tok (0.12 s after the yes) in CUES.
- `flutter` was seen as stills, not as a 3 s run. `insert_shake` on the wing slap: one still.

## Missing, for the chapter builders
- Team carries Ben on its shoulders (c03_n5), jacket pulled into the boat + hug in the boat (c07): nearest library pairs are named in library_map.md, not built here.
- Kevin's lead, paper hat for others than Omar, black car (c05_n9), small kitchen TV: not in the kit.
- Three jumps of water in c06_n11 and boxes 4 to 11 in c03_n8: pass water= / boxes= yourself, the state knows only the line.

## Decisions and warnings
- Pizza jacket is RED (job text); the storyboard says mustard. Change one line in cast.py if you disagree.
- Kitchen with 200+ boxes: only the lane x < 1000 is free for people.
- Fishing view is mirrored: Ben left (x=1.05), Omar right. The defaults do it.
- Insert cameras are in the KIT.md table; insert_tug needs (1200, 810, 1.15), tighter cuts the hands.
- `shots.py`, `shots_c01.py` are still the skeleton of newfilm.sh; nothing outside my files was edited, nothing committed.

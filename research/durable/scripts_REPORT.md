# Report — helper "scripts" (2026-12-22)

## Ready
| film folder | title | words | est. length | shots | characters cast / with narrator |
|---|---|---|---|---|---|
| `longform25/lastplace` | What If You Were the Fastest Human but Always Came Last? | 1,399 | 9:32 | 176 | 740 / 7,343 |
| `longform25/nolook` | What If You Could Fly, but Only When Nobody Was Watching? | 1,393 | 9:28 | 164 | 654 / 7,172 |
| `longform25/drawn` | What If Everything You Drew Came to Life? | 1,400 | 9:38 | 166 | 945 / 7,187 |
| `longform25/healer` | What If You Secretly Healed Everyone You Touched? | 1,400 | 9:33 | 167 | 896 / 7,249 |

The order is my ranking. Each folder has `lines.py`, `storyboard.md` (every line split into shots; sets, props, moves, continuity,
3 thumbnail ideas) and `NOTES.md` (loop table, critique and rewrites, title variants, description, tags, voices).
- `research/backlog/SUMMARY_AZ.md`: the four stories for the owner, in Azerbaijani, with the ranking and two questions.
- `research/backlog/PREMISES_20.md`: 20 premises scored, five developed further.
- `longform25/story/BANK.md` section 4: hooks, reversals, cliffhangers, used and free excuses / kit items, overused patterns.

## How to use
```
python3 longform25/story/check_script.py longform25/lastplace          # story gate
python3 research/backlog/storyboard_check.py longform25/lastplace      # every line has shots, sets are listed, characters per voice
python3 research/backlog/edit_lines.py longform25/lastplace edits.py   # E = {"c01_n2": "new text", "c03_n4": None}
```
After the owner's OK: `pipeline/newfilm.sh <name>` refuses a folder that already exists. Make the skeleton under a temporary name
(e.g. `lastplace_sk`) and copy everything except its `lines.py` and `NOTES.md` into the film folder. Then voices, sets, cast, shots.

## Verified
- Both gates give 0 FAIL on all four films. Remaining WARNs are lists of three used as jokes, and one line with race times.
- No title repeats a film in `YouTube_uzun_videolar`.

## Not verified
- Lengths are estimates (163 words a minute). No voices were made.
- The owner has not read the stories. Nobody but me has criticised them.
- No YouTube search was done for the titles or the 20 premises; the scores are judgement. Run `topic-research` before building.
- The set names in the storyboards are story names. I did not map them to the keys of the new set library, because it was still being built.
- Facts in the descriptions (Osborne's 68 years of hiccups, high-speed cameras, wet clouds, tides) are from memory. Check before publishing.

## Decisions
- Premise #4 (fastest) instead of #5: Hidden Strength's Ben is already unbreakable.
- Healer and Drawn differ from their outlines; the reasons are in each NOTES.md.
- Healer is last in my ranking: its fourth chapter is quiet, and it shares Rosie's childhood scene with Ranked Zero.

## Missing / next
- New hero sets per film: healer riverbank, drawn harbour, lastplace glass arena, nolook festival + tower. These cost most of the build time.
- New moves: jog on the spot while acting (lastplace), hand chain (healer), arm flapping and hand-in-hand flight (nolook), peel-off FX (drawn).
- Cheapest first build: lastplace, because many shots are a frozen plate with one or two moving people.

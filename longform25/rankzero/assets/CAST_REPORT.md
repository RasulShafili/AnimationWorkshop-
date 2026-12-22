# rankzero — cast + acting report (rzK, 2026-12-22)

Files: `rz_cast.py` (people, costumes, capes, goat) · `rz_moves.py` (51 moves, 8 two/three-person actions) ·
`rz_sheets.py`, `rz_sheets_moves.py` (sheets) · `moves_qa/` (motion QA). `assets/moves_extra.png` = falls, kit with ladder, scanner, expressions. Built on `island/is_cast.py` and `is_moves.py`
by import. Nothing in island, loser or ifn was edited.

## API
```python
import rz_cast as K, rz_moves as M
s = K.height("BEN")                                   # metres; M.ppm(scale) = px per metre
r = K.draw(c, "BLAZE", x, floor, pose, t, scale)      # view="back", cape=False, emo=... ; returns the rig
r = M.draw(c, "walk", "OMAR", x, floor, t, d, scale)  # one move + its props; d = 1 right, -1 left
r = M.draw(c, "talk", "ROSIE", x, floor, t, d, scale, face=M.expression("innocent_blush"))
R = M.pair(c, "wrist_catch", x, floor, t, d, scale)   # two/three-person action -> {who: rig}
K.goat(c, x, floor, H, t, d, gait="gallop")           # stand | walk | gallop ; K.goat_travel for its speed
```
- `travel=False` keeps x fixed (the camera moves instead). `props=False` draws no props or seats, for shots where the set
  draws them; the seat height is in `rig["seat"][2]`.
- Pose keys: `_rot _vel _cape glow soot smoke puff red_nose band cast` (explained at the top of `rz_cast.py`).
- Omar's earlobes: `glow` 0..1. The shot decides it: dark within 3 m of Ben.
- Kit size: `M.draw(..., "kit_wear", stage=0|1)`; `kit_pull` and `kit_push` use the wheeled and the fridge-size kit.

## Cast
| who | look |
|---|---|
| BEN, OMAR, ROSIE | island faces and hair; blue hoodie / green hoodie + glasses + glowing earlobes / pink cape |
| LBEN, LROSIE | about 7 and 4; blue star jumper / spotted pyjamas + yellow towel cape |
| BLAZE, DAD | orange spikes, red suit and cape / ginger, moustache, grey suit, "#1" badge, phone |
| JUNE, PIP, GOATG, ICE | curls + strawberry / tiny, blond, red nose / horn headband, bell / white-blue hair |
| VALE, MOM, TEACHER | silver bob, white coat / apron, brown hair / bald, grey side hair, waistcoat, floats |
| TWINA, TWINB | gold "I" / purple "II"; meant to look alike |
| S0–S11 | background students; no blue, so none reads as Ben |

## Moves
walk run idle talk point surprised angry_talk think cruel_regret shame relief wave clap cheer proud toss · sad_sofa table
table_talk · fold_cape carry_capes hold_breath shoebox tiny_cast film_phone stop_filming · measure show_tape kit_wear
kit_pull kit_push pull_cord · scanner scanner_aim fireball fire_loop stare_hands sneeze ice_panic strawberry · run_scared
run_band · hover hover_low hover_teach cruise fly_up dive loop fall_land curl

Expressions (`M.expression`): shame fear cruel regret relief innocent_blush breath proud dazed scream + the is_moves set.

## Two- and three-person actions
| name | key times (s) | notes |
|---|---|---|
| swoop_grab | grab .95 | hands in Ben's armpits; `v0=(3, -20)` for the 20 m rise |
| wrist_catch | grip .70, fall 1.5 | Ben's fingers close on Blaze's wrist; Blaze's other hand stays on his head |
| castle_fall | first impact about .9, at rest 3.6 | pillows dip under each child; pass `props=False` if the set draws the castle |
| finale | power off .75, catch 1.25, set down 2.6–3.1 | she switches off 3 m out |
| little_hug | hug .85, drop 1.45 | she slips through his arms, ends sitting and crying |
| write_sorry | loop | crayon tip stays on the plaster |
| twins_lift | drop 1.0 | the machine lies on its side between them |
| hug | closed at .9 | Ben + Rosie only |

## Motion QA
Every move x every character that uses it x both facings, and all 8 pair actions x both facings:
**484 shots, 13934 frames (every 2nd frame), 0 hits, 0 errors** (`moves_qa/out/ALL.txt`).

Re-run: `moves_qa/run_all.sh 2` (24 parts, one python at a time) or `python3 rzk_qa.py --shots kit_ --stride 1`.
`rzk_qa.py` loads its config by path, because `import motionqa_cfg` picks up island's file.

Waived, with the reason in `moves_qa/motionqa_cfg.py`:
- ARM_DIR on cruise and loop: the trailing arm lies along the flying body.
- LOOKALIKE on little Ben: he is the hero, so he wears the hero's blue.

## Known limits
- QA does not see props, capes or the goat; those were checked by eye on the sheets only.
- `curl`: the knees are drawn behind the suit, so from the front it reads as a crouch more than a tight ball.
- `table_talk` with Omar: his belly keeps the table far away, so his near arm is almost straight.
- `kit_push`/`pull_cord` facing left: the kit is not mirrored (its text must stay readable), so his hands meet the ladder side.
- In `little_hug` and `hug` the partner's far hands are hidden behind the other body.
- Twin II is on the left when `d=-1`.

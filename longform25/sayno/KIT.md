# Say No chapter kit

Ten short tests on real lines. Copy one, change marks and camera. A builder writes only what differs from the story: clothes, wet hair, armbands,
water, boxes, the frame on the wall, the crowd and WHO HAS TO SMILE are filled in from the line id (`cast.state`).

```python
import sn_kit as q
from sn_kit import Frame, cut, frame, seat_frame, wall_frame, first_picture, first_cut
CUTS, AIR, WAIVE, NEW_TIME = [], {"c04_n7_pike"}, {}, set()
AT = {"c03_r1_tok": .62, "c06_n3_home": 1.1, "c07_r2_no": .9, "c07_n12_out": 1.5, "c02_n2_no": 1.5}      # seconds shown on the example sheet

# 1. THE FIRST TOK. yes="voice" puts it on the spoken word; or yes=.5 (seconds in the shot)
def c03_r1_tok(s):
    with Frame(s) as f:
        f.seat("ROSIE", "end_l", "table", yes="voice", turn=.35)
CUTS.append(("c03_r1", [cut("kitchen:night", "c03_r1_tok", seat_frame("kitchen:night", ("ROSIE", "end_l"), size="close"), "close", True)]))

# 2. Many people one after another
def c02_n2_no(s):
    with Frame(s) as f:
        f.row(q.cast.CLASS[1:6], [(1060 + 120 * i, 1010 + 14 * (i % 2)) for i in range(5)], "shake_head", d=-1, delay=.25)
        f.walk("BEN", (700, 1130), (1010, 1130), t0=0.)
CUTS.append(("c02_n2", [cut("corridor:day", "c02_n2_no", (1180, 860, 1.4), "wide")]))

# 3. The order comes: a tok, then the smile stays. Before the tok nobody smiles
def c06_n3_home(s):
    with Frame(s) as f:
        f.on("MOM", at=(560, 1150), yes=.4, turn=.3)            # 200 boxes: only the lane at the left is free
        f.on("ROSIE", at=(800, 1165), d=-1, yes=.6, turn=.3)
CUTS.append(("c06_n3", [cut("kitchen:night", "c06_n3_home", frame("kitchen:night", ("MOM", (560, 1150)), ("ROSIE", (800, 1165))))]))

# 4 + 5. The first picture of the film and its twin: one action, two lines
CUTS.append(("c01_n1", [first_cut()]))
CUTS.append(("c07_n6", [first_cut()]))

# 6. The word. On this line Rosie is the only one who does not smile any more
def c07_r2_no(s):
    with Frame(s, wave=.7) as f:
        f.rosie("shout", no=.25)
CUTS.append(("c07_r2", [cut("harbour:storm+end", "c07_r2_no", "face", "close")]))

# 7. Boat: questions torn off by the wind
def c07_n5_ask(s):
    with Frame(s) as f:
        f.boat("sit", -4.4, over=dict(emo="shout", mouth=.6), depth=13.6, turn=.5)
        f.ask("?", t0=.2, torn=.9)
CUTS.append(("c07_n5", [cut("harbour:storm+boat", "c07_n5_ask", (1230, 690, 1.9))]))

# 8. A page is written, the pen follows the writing
def c02_n4_page(s):
    with Frame(s) as f:
        f.page(q.rows_before(412, 5) + [(412, "Rosie (milk)", "NO")], write=(5, 1, .2, 1.4))
CUTS.append(("c02_n4", [cut("page:day", "c02_n4_page", (1230, 860, 1.05), "close")]))

# 9. Push-up forty thousand
def c04_n7_pike(s):
    with Frame(s) as f:
        f.pushups("mat", "PIKE", tired=.8)
CUTS.append(("c04_n7", [cut("sports_hall:night", "c04_n7_pike", "pike", "wide")]))

# 10. The smiles go out: the painted crowd by cues, the real woman by out=
def c07_n12_out(s):
    with Frame(s, crowd=[(0, "smile_wave"), (.5, "shock")]) as f:
        f.wall("WOMAN", q.WOMAN_X, out=1.0, turn=.2)
CUTS.append(("c07_n12", [cut("harbour:storm+end", "c07_n12_out", wall_frame("harbour:storm+end", ("WOMAN", q.WOMAN_X)))]))
```

(`AT` belongs to the test sheet only; a chapter file does not need it.)

## Faces: keywords of f.on, f.seat, f.walk, f.omar, f.boat, f.rosie, f.wall, f.driver
| keyword | what you see |
|---|---|
| `yes=.5` / `yes="voice"` / `yes=[.4, 1.1]` | TOK: mouth 0, nod .12, eyes look down at the own mouth .30, old face back 1.15 s after it |
| `yes=f.said("yes")` | second at which this word is spoken |
| (nothing), c06_n3 .. c07_r2 | the town's smile, eyes afraid, tears. Never write it yourself. Never on BEN, OMAR, KEVIN |
| `out=1.0` | this smile goes out (c07_n12) |
| `fight=(.3, 2.6)` | Rosie fights for the word (c07_n10); `no=.25` = the word breaks out (c07_r2) |
| `real=.4`, `laugh=True` | an own smile, eyes first, no tok (Mia c05_n1, Bell c04_w1, Omar c07_o4) |
| `turn=.3` | head towards the camera, 0 = front, 1.5 = profile. Close-ups: .2 to .5 |
| `over=dict(emo=, look=, mouth=, blink=)` | anything else, as in the library |

Omar on the pole makes his toks without a smile (automatic). Mrs. Bell in c04_n3 to n5 is tired by herself (rings, flour, lids that sink); asleep = `blink=1.`.
**Sound:** the "tok" belongs 0.12 s after the yes: `CUES["action"] = [("tok ...", (yes + q.TOK["nod"]) / shot_length, .3)]` in audio_cfg.py.

## Frame(s, memory=False, **options)
Options go to the moving set: `water, wave, crowd, helpers` (harbour), `boxes, frame` (kitchen), `rolls, light, blind` (bakery), `people, fire, lost` (town), `lamp_fall`
(studio), `speed` (bus), `score` (field). Lists: HARBOUR.md, PLACES.md, EXTRA.md. `memory=True` = a look back or a daydream: no order, no smile check.

- `f.dialogue(("BEN", at), ("MIA", at))` two people turned to each other, the speaker of the line talks. `f.row(people, marks, move, faces=dict(yes=0.))` toks like rain.
- `f.pair("handshake", ("BEN", "OMAR"), at, start, faces={"OMAR": dict(real=.1)}, over={"BAKER": dict(blink=1.)})`; bakery fall: `f.pair("catch_head", ("BEN", "BAKER"), "hero", -1.2)`.
- `f.pushups("mat", "PIKE", tired=.8)` · `f.kevin("kevin", "look", band=True)` · `f.ask("?", t0=.2, torn=.9)` after the person was drawn; `caught=.7` = both hands close round it (give Ben the move `hold_box` from .7 on, c05_n2) · `f.put(y, fn(c))` anything else, sorted by floor.
- Water: `f.omar("pole" | "stand" | "float")`, `f.boat("sit" | "row" | "reach" | "empty", x)`, `f.rescue(reach=0..1)`, `f.pull()`, `f.rosie("stand" | "book" | "throw" | "shout" | "fight")`, `f.wall(who, x)`.
- Rock by day: `f.fisher("BEN")`, `f.fisher("OMAR")`. The camera looks out to sea: Ben sits left, Omar right, rods point outwards. `act="look"` = turned to the friend.
- Things that float: `f.things.append(q.armband_afloat(s, 1.1, q.HB.ROCK_D - .5))`.

## Cameras
`cut(key, action, view, size, dlg)`: view = a camera name of the set, `(cx, cy, zoom)`, or `frame / seat_frame / wall_frame(key, (who, where), size="close")`.
- Kitchen with 200+ boxes: only the lane x < 1000 is free. The WOMAN always stands at `q.WOMAN_X`, set `harbour:storm+end`; Rosie at 12.35.
- `first_cut()` for c01_n1 AND c07_n6, `grip_cut()` for c01_n1/3 AND c07_n5/3. The chapter file must import `first_picture` / `grip_picture` too. Do not change their camera.

## Inserts (whole picture; the action is just `def c03_r1_tug(s): q.insert_tug(s, "plate")`)
| function | where | camera |
|---|---|---|
| `insert_tug(s, "plate" / "ball" / "book", who)` the hands disagree | c03_r1, c03_n3 | (1200, 810, 1.15) |
| `insert_phone(s, "tv")`, `insert_phone(s, "help", who, shake=0., thumb="wave")` | c05_n9, c06_n7 | (1200, 675, .86) |
| `insert_shake(s, "shake" / "part")` | c03_n7, c05_n7 | (1200, 675, .86) |
| `insert_grip(s, "locked" / "strain" / "open")` | c01, c07 | (1200, 675, .86) |
| `insert_hand(s, "wait" / "grip", wave=.5)` | c07_n14 to n16 | (1200, 675, .86) |
| `f.page(rows, write=, rub=, finger=, mouths=)`, set key `page` | all pages | (1230, 860, 1.05) or (1200, 675, .86) |

Page rows: `(number, "name", answer[, "rosie"])`; answer `""` = the EMPTY field, `None` = no field. `q.rows_before(412, 5)` = five noes above it.

## Props
`after=` functions `(c, r)` on a person: `armbands, whistle, captain_band, sash, fire_helmet, carry_boxes, crisps, rod, kit_bag, hairdryer`. Armbands, whistle and band come by themselves.
At a place `(c, x, y, m)`, `m = s.scale(y) * q.K.PPM`, inside `f.put`: `book, open_book, framed_page, pizza_box, milk, bowl, cake, question_smoke, ball, tin, gold_chain, street_bin(book_at=)`,
`page_line(c, x0, x1, y, m, n, t, blow)`. Library: `OB.hold("wool_glove" | "paper_bag" | "popcorn" | "phone", c, r, m, "r")`. Sheets: `assets/kit_props.jpg, kit_props2.jpg, kit_pages.jpg, kit_faces.jpg`.

## The film's transition: a page turns
```
def overlay(c, shot, u, t, camera):
    q.turns(c, shot, u, out=("c03_n1_school",), into=("c03_n2_pike",), back=())    # out = its end is covered, into = its start
    if shot.action == "c01_noes": q.flutter(c, u)                                   # c01_n6: NO, NO, NO, NO, back to the sun
```
Both halves of a cut must be named (at a chapter change: one in each file). `back=` for jumps back in time. Paper is wavy from c04_n9 on. Not inside a scene, and not at every cut: time jumps only.

## Continuity, as data (`cast.state(line)`)
| ch | Ben | Omar | sea | boxes | book | who smiles |
|---|---|---|---|---|---|---|
| c01 | soaked | soaked, 2 bands, whistle | chest | - | flat | the town |
| c02 | dry | 2 bands + whistle at the harbour | dry | 0 | flat | - |
| c03 | captain's band from n5 | same | dry | 1, 11, 18, 26 | flat | - |
| c04 | captain's band | same | - | 60 | bin at n8, wavy from n9 | - |
| c05 | band, not at the harbour | same | rock edge, shoes at n10 | - | wavy | - |
| c06 | no band | same | belt | 200, 400 | wavy | everybody from n3 |
| c07 | soaked | soaked, ONE band from n6 | chest, chin from n6 | - | wavy | everybody up to r2, then nobody |
| c08 | dry | Sunday jacket in the zoo | dry | 11, later 1 | framed page from n5 | own smiles only |

The state knows a line, not the second inside it: where a picture changes within a line (water jumps in c06_n11, boxes 4 then 11 in c03_n8) pass `water=` / `boxes=` yourself.

## Checks
`python3 sn_kit.py sets [kitchen ..]` · `examples [c03_r1 ..]` · `qa [c03_r1 ..]` · `props` · `more` · `faces`. A few ids per call (about 5 to 11 s each); a run without ids of `qa` takes longer than a minute.
Own shots: `q.yes_state(core.registry().shots[i])` returns the smile errors as a list; Frame also warns (`SmileWarning`) while rendering.

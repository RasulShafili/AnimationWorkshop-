# The harbour (film sayno): one place, six cameras, five lights
Look first: `assets/harbour_sheet.jpg` (every camera x light), `harbour_story.jpg` (the scenes of c01/c07), `harbour_crowd.jpg`,
`harbour_tide.jpg`, `harbour_strip.jpg` (8 neighbouring frames). Everything is drawn live, 0.13-0.25 s per 1920 frame.

## Example (chapter file)
```python
import sn_harbour as HB
CUTS = [("c01_n1", [beat("sn_harbour_rock:storm", "omar", "c01_rock")], [])]          # stage = sn_harbour_<camera>:<light>
def c01_rock(s):                                                                       # Omar in the water, crowd behind him
    HB.play(s, water="chest", wave=.8, things=[HB.omar(s, "pole", blow=True)])
def c07_smiles_go_out(s):                                                              # stage sn_harbour_wall:storm
    HB.play(s, water="chin", crowd=[(0, "smile_wave"), (1.5, "shock"), (3.5, "run_help")], helpers=s.u - 4, things=[HB.rosie(s, "shout")])
def c07_hand(s):                                                                       # stage sn_harbour_boat:storm; his hand comes after 2 s
    HB.play(s, water="chin", things=HB.rescue(s, x=-3.9, d=13.8, reach=lambda t: (t - 2) / .8 if t > 2 else 0))
```
`sets.py` needs: `import sn_harbour as HB` and, in `bake`, `if HB.is_harbour(stage): return HB.bake(stage)`.
Every shot in the harbour calls `HB.play` once, last. `s.on(...)` people queued before it are sorted into the depth, but they get neither water nor
light: use the functions below for Ben, Omar and Rosie. Outside a film: `HB.picture("harbour:storm+rock", t, cam="omar", ...)`.

## Cameras (`sn_harbour_<name>`) and framings (second word of a beat; wide / medium / close exist too)
| name | what | own framings |
|---|---|---|
| wide | wall, town, rock, open water | rock wall full |
| rock | Omar at the pole, crowd small behind him | omar head low crowd |
| boat | rowing boat, rock at the right | boat ben |
| wall | from the rock back: 300 people, Rosie at the right end | rows faces rosie rosie_wide |
| end | Rosie big at the open end of the wall, crowd at the left (book, "Yes!", "No!") | rosie face |
| fishing | on the rock, looking OUT to sea: sun, lighthouse, sails (left and right are swapped against `rock`) | two sun |

Lights: day, dusk, storm (night, rain, moving clouds, spray), sunrise (= calm morning), night (calm, moon).

## Parameters of `HB.play`
| | |
|---|---|
| `water` | 0..1, a name, or fn(t): low / dry 0, shoes .20, knees .35, belt .55, chest .80, chin 1. The camera rises with the tide. Defaults: day 0, dusk .05, storm .80 |
| `wave` | 0..1 or fn(t): .1 calm, .25 dusk, .85 storm. Round Omar the waves are lower on purpose, his mouth stays free |
| `crowd` | smile_wave, smile_still, shock, run_help, none, or cues `[(second, state)]`; each person changes in his own time (shock takes .8 s) |
| `rows_`, `people` | rows shown (6), people (300) |
| `helpers` | seconds since three rescue boats left the wall (negative = not yet) |
| `eye` | camera height in m over the rock top, number or fn(t); default 1.8 to 4.6 plus the tide |
| `lamps`, `rain_`, `wind`, `sails`, `rock_`, `calm` | lamp light 0..1, rain 0..2, cloud speed px/s, sails on/off, rock on/off, places with small waves |
| `movers` | `[(d, fn(c))]` anything else at distance d; put a thing in the water with `HB.wet` and `HB.collar` |

## People and things (each returns a Thing for `things=[...]`; first argument s, so the voice moves the mouth)
- `omar(s, "pole" / "stand" / "float", bands=2|1, blow=False, emo=, over=, reach=0..1)`
- `boat(s, x, d, "row" / "sit" / "reach" / "pull" / "empty", dir=1, hand=)`; x may be fn(t). When he rows he looks away from the bow (dir), as rowers do.
- `rescue(s, x, d, reach=0..1 or fn(t))` = boat + Omar in the water, hands meet; `rescue(s, pole=True)` = Ben pulls at Omar at the pole
- `rosie(s, "book" / "throw" / "shout" / "fight" / "stand")`, `flying_book(None, u)`, `fisher(s, who, x, face, "fish" / "look", bite=)`, `bucket()`, `gulls()`
- For a town person elsewhere (c06): `over=HB.forced, after=lambda c, r: (HB.grin(c, r), HB.tears(c, r))`

## World marks (metres: x along the wall, d from the wall to the sea, h over the rock top)
| | x | d | h |
|---|---|---|---|
| wall top, edge | -34 .. 13.4 | 0 | 2.4 |
| crowd, rows 0..5 (steps of .40) | -15.0 .. 10.9 | -.55, then -1.4 .. -4.8 | 2.4 .. 4.4 |
| Rosie, open end | 12.35 | -.45 | 2.4 |
| rock (2.6 x 1.45 half) | 0 | 12 | 0 |
| red pole, 3.3 m | .42 | 11.95 | 0 .. 3.3 |
| Omar at the pole / standing | .06 / -.45 | 11.98 | 0 |
| fishing crates | 1.05 and -1.05 | 12.1 | seat .30 |
| boat in camera `boat` | -4.4 | 13.6 | on the water |
| lamps | -22, -16, -10, -4, 2, 8, 12.9 | -.12 | lamp 5.6 |

Water level h: low -.55, shoes .08, knees .26, belt .48, chest .71, chin .87. Omar is 1.34 m, his mouth is at about 1.03.
`HB.get(key).frame(t, water, wave).lens.pt(x, h, d)` gives the plate point of any mark (for bubbles and effects).

## Story rules built in
Omar never smiles here. The crowd smiles with open, sad eyes and tears. Default storm crowd = smile_wave: after c07_r2 always pass shock / run_help.
Day, dusk and morning have no crowd unless you ask. Never use `fisher` or `gulls` with storm or night.

## Change something
Files: `sn_harbour_town.py` (light table, cameras, houses), `sn_harbour_sea.py` (waves, wall, rock, spray, rain), `sn_harbour_crowd.py`, `sn_harbour.py`.
Then: `python3 sn_harbour_test.py numbers` (20 s), `sheet`, `tide`, `crowd`, `story`, `strip` (2-15 s each); one scene: `one omar 2.0` -> /tmp/snh_one.jpg.

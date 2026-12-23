# Library map — Nobody Could Say NO
Needed thing → exact live name. Prefixes as in nolook/library_map.md: `M:` M.draw, `A:` A.pair, `fx:` FX, `ob:` OB, `K:` outfit or cast, `set:` sets_lib key, `X:` / `XF:`
direct call. `sn_...` = stages of helper snplaces (import sn_places first, state through sn_places.live(s, ...)). `-` = nothing in the library: kit builder (KIT) or film.
Status written by the check at the end of this file (2026-12-23). "ready" = the name exists; how it looks in the shot is not tested here.

## Sets
| needed | shots | library name | status |
|---|---|---|---|
| harbour, all views | 81 | - (HERO, snharbour: sn_harbour*.py, HARBOUR.md) | in work: snharbour |
| kitchen + stairs, tower, frame | 32 | `set:sn_kitchen` boxes= frame= | ready |
| bakery inside | 11 | `set:sn_bakery` rolls= | ready |
| bakery front | 4 | `set:sn_front` light= blind= | ready |
| studio | 9 | `set:sn_studio` lamp_fall= smiling= | ready |
| town | 17 | `set:sn_town` people= fire= lost= | ready |
| sports_hall | 7 | `set:sn_gym` pushups, chalk and lamp are drawn in the shot | ready |
| chess | 2 | `set:sn_chess` | ready |
| zoo | 3 | `set:sn_zoo` | ready |
| fire_engine | 1 | `ob:fire_truck` view=3/4 on `set:city_street:night` nearest, front from snplaces | nearest only |
| corridor | 13 | `set:hallway` | ready |
| class | 3 | `set:classroom` | ready |
| field | 7 | `set:campus_yard` nearest (`set:stadium_ground` is far too big), needs goal + scoreboard | nearest only |
| home_front | 5 | `set:front_yard` and `set:front_yard:night` | ready |
| rosie_room | 5 | `set:kids_room:night` | ready |
| bus inside | 4 | - | MISSING, build |
| cinema | 1 | - | MISSING, build |
| page, the No Book full frame | 10 | - | MISSING, build |

## People
| needed | shots | library name | status |
|---|---|---|---|
| Ben, Omar, Rosie, Mia, Mum | all | `K:BEN` `K:OMAR` `K:ROSIE` `K:MIA` `K:MOM` | ready |
| Mister Pike (moustache) | 7 | `K:COACH` nearest, or K.add from an extra + drawn moustache | nearest only |
| Missus Bell, apron / coat + hat | 12 | `K:GRANNY` nearest, or K.add from X:elder:f | nearest only |
| pizza man, mustard jacket + cap | 6 | - K.add from an extra adult m | MISSING, build |
| TV host, cameraman, harbour master, driver, zookeeper | 12 | - K.add from extras, fixed ids | MISSING, build |
| nurses x11 | 1 | `K:NURSE` + extras with outfit nurse nearest | nearest only |
| woman of c01 with violet scarf | 4 | - K.add, one id for all four | MISSING, build |
| the 300, the 40, the street | ~25 | `X:add_states` nearest, smile_still missing, harbour crowd from snharbour | nearest only |

## Moves
| needed | shots | library name | status |
|---|---|---|---|
| TOK: mouth first, nod, eyes look down | 20 | `M:idle` drawn with `two_faces` below, no library change needed | ready |
| town smile that stays, tears, afraid eyes | ~20 | `M:idle` drawn with `two_faces` below (eyes cry or scared, mouth smile) | ready |
| no: shake the head, one after another | 4 | `M:shake_head` | ready |
| nod x11 | 1 | `M:nod` | ready |
| push-ups | 4 | - | MISSING, build |
| talk, ask | 20 | `M:talk` `M:plead` | ready |
| sit and eat at the table | 9 | `M:table` `M:table_talk` | ready |
| write in the book | 2 | `M:write` | ready |
| read the book | 3 | `M:read` | ready |
| eat a crisp / pizza | 4 | `M:eat` | ready |
| order, point | 4 | `M:point` | ready |
| walk, run | 12 | `M:walk` `M:run` `M:sad_walk` | ready |
| carry boxes | 4 | `M:hold_box` `M:carry` | ready |
| drive | 3 | `M:drive` | ready |
| hold on to the counter, tired | 2 | `M:sway` nearest, both hands on the edge with A.touch | nearest only |
| kneel with a pillow | 1 | `M:kneel` | ready |
| wave (people on the wall) | 6 | `M:wave` | ready |
| shaking on the stairs | 3 | `M:hug_self` nearest, seat = stairs | nearest only |
| hand over the mouth | 1 | `M:hide_breath` (near hand pressed over the mouth; set fx=set() and emo in over=) | ready |
| arms locked round the pole | 14 | `M:hug_self` nearest, needs a pole grip | nearest only |
| try to open the arms, arms open | 3 | - | MISSING, build |
| row | 5 | `M:row` + `ob:rowboat` layer= | ready |
| lean over the side, open hand | 9 | `M:reach_up` nearest, needs reach down from a seat | nearest only |
| swim on the spot, one armband | 6 | `M:swim` nearest, needs upright treading | nearest only |
| throw the book | 1 | `M:throw` | ready |
| shout across the water | 2 | `M:shout` | ready |
| blow a whistle | 2 | `M:shout` nearest, whistle prop missing | nearest only |
| listen into the wind | 1 | `M:listen` | ready |
| crowd runs with ropes, lamps, belts | 2 | `M:run_scared` nearest, held things missing | nearest only |
| dance in the street | 1 | `M:dance` `M:cheer` | ready |

## Two people
| needed | shots | library name | status |
|---|---|---|---|
| handshake, the deal | 2 | `A:handshake` | ready |
| give a box, book, penguin lead | 4 | `A:hand_over` | ready |
| knees let go, she is caught | 2 | `A:catch_head` | ready |
| carried on shoulders | 1 | `A:piggyback` nearest, team around | nearest only |
| pull at the jacket | 1 | `A:tug_of_war` nearest, hand on the jacket with A.touch | nearest only |
| strangers hug, mum squeezes the boy | 2 | `A:hug` | ready |
| two drivers argue | 1 | `A:argue` | ready |
| grip hand in hand, boat to water | 1 | `A:heal_hand` nearest, better an INSERT of two arms | nearest only |
| pulled over the side, arms round him | 1 | `A:help_up` nearest, then `A:hug` in the boat | nearest only |

## Effects
| needed | shots | library name | status |
|---|---|---|---|
| transition: page turns, dry / wavy, forward / back | ~9 | - | MISSING, build |
| rain | 40 | `fx:rain` | ready |
| splash, wave slap | 12 | `fx:splash` `fx:ripples` | ready |
| big wave that takes him | 2 | `fx:wave` nearest, the harbour's own wave is better | nearest only |
| lightning (once, c06_n11 to c07) | 1 | `fx:lightning` | ready |
| small shop fire | 2 | `fx:fire_ground` `fx:smoke_column` | ready |
| wind that tears bubbles off | 2 | `fx:wind` | ready |
| dust of flour | 2 | `fx:dust` | ready |
| candle flame, smoke like a question mark | 2 | `fx:flame` `fx:smoke_puff` nearest | nearest only |
| page flutter, paper | 1 | `fx:paper_burst` | ready |

## Things
| needed | shots | library name | status |
|---|---|---|---|
| No Book closed, flat | 5 | `ob:book` title= | ready |
| No Book wavy, open, live page 413 | 8 | - | MISSING, build |
| pizza box in the hands | 5 | `ob:box` nearest, use the drawing `pizza` of sn_places | nearest only |
| armbands: worn, blown up, floating | ~35 | - KIT first, on Omar in every harbour shot | MISSING, build |
| Kevin the penguin | 14 | - snplaces | MISSING, build |
| whistle on a cord, two rods, lifebelt | 10 | - | MISSING, build |
| rowing boat | 26 | `ob:rowboat` view=side / front | ready |
| red pole with marks | ~20 | `ob:tide_pole` nearest, in the harbour set | nearest only |
| milk bottle, cereal bowl | 6 | `ob:bowl` nearest, milk bottle missing | nearest only |
| crisps bag | 4 | `ob:paper_bag` | ready |
| bag THE USUAL | 2 | `ob:paper_bag` | ready |
| birthday cake 17, cake on the step | 5 | `ob:birthday_cake` | ready |
| popcorn, cinema ticket | 2 | `ob:popcorn` `ob:cinema_ticket` | ready |
| fire helmet | 2 | - | MISSING, build |
| football | 4 | - | MISSING, build |
| chess board | 2 | - | MISSING, build |
| captain's band, sash | 5 | - | MISSING, build |
| hairdryer, pages on a line | 1 | - | MISSING, build |
| street bin | 2 | - | MISSING, build |
| phone: CITY TV / EMERGENCY | 3 | `ob:phone` `ob:call` | ready |
| black car, bus outside, moped | 5 | `ob:car` `ob:bus` `ob:motorbike` | ready |
| scoreboard 0:9 | 1 | `ob:scoreboard` on `ob:board` | ready |
| posters, card, tide sign and table | 6 | `ob:paper` `ob:sign` | ready |
| clock five, clock nine | 2 | `ob:wall_clock` seconds= | ready |
| small TV in the kitchen | 1 | `ob:tv` screen= | ready |
| umbrellas, hand lamps | 6 | `ob:umbrella` `ob:flashlight` | ready |
| rope | 2 | `ob:rope` | ready |
| tin | 1 | - | MISSING, build |
| gold frame with the page | 2 | in `set:sn_kitchen` frame= | ready |

## Missing, for the kit builder, most used first
1. `tok(who, t)`: wrap the recipe below for `s.on` / `s.seat` + the head dip + the one sound. 20 shots.
2. `town_smile`: the same recipe for leads and extras; the painted crowds need it as an own state. Off at once in c07_n12.
3. Armbands on a rig (follow the upper arm, count 2 or 1) + one floating.
4. No Book: `book(state=flat|wavy)` and `page(lines, write=(line, t), wavy)`; the same page is the transition `page_turn(t, back=, wavy=)`.
5. Pole grip: both arms round a vertical pole, body in water; variants strain, tok, let go.
6. Boat acting: lean over the side with an open hand, pull at a jacket, kneel up and hold a page high, two people in the boat.
7. Tread water with one armband, head always out. Grip insert (two forearms).
8. Push-ups (fresh / at the end of his strength), palms on the floor, straight body.
9. `ask(c, x, y, "?" or "!")` small bubble; torn off by wind; caught with two hands.
10. Small props: whistle, rods, lifebelt, milk bottle, football, chess board, captain's band, sash, fire helmet, hairdryer, bin, tin, moustache.
11. Rooms nobody builds yet: bus inside (4 shots), cinema (1), football field with goal (7).

## Recipe: mouth and eyes with different feelings (tested on ROSIE, MOM, OMAR and two extras, `idle`, both facings)
`emo` sets eyes AND mouth. So draw the person twice in the same pose and keep only the mouth of the second one:
```python
def two_faces(c, who, x, floor, t, d, scale, eyes, mouth, move="idle", look=(0, 0), mo=0., turn=1., **kw):
    def one(emo, m):
        return M.draw(c, move, who, x, floor, t, d, scale, over=dict(emo=emo, mouth=m, look=look), **kw)
    r = one(eyes, 0.); hx, hy, hr = r["head"]; mx = hx + hr * .47 * d * turn      # turn 0 = face to the camera
    c.save(); c.set_antialias(cairo.ANTIALIAS_NONE)                                # hard clip edge: no seam on the skin
    c.rectangle(round(mx - hr*.34), round(hy + hr*.31), round(hr*.68), round(hr*.37)); c.clip()
    c.set_antialias(cairo.ANTIALIAS_DEFAULT); one(mouth, mo); c.restore()
    return r
```
- TOK: `0.00` eyes old, mouth "smile", mo .6 → `0.12` tok + head dip → `0.30` look=(.2 * d, 1), mo 0. Extra surprise at the end: eyes "surprise".
- Town: eyes "cry" (with tears) or "scared", mouth "smile". Omar on the pole: eyes "sad", mouth "neutral", mo .4.
- `hug_self` turns the face more to the camera (use turn about .25 and look). `hide_breath` with emo "scared": the open mouth shows above the hand; use "sad".
- A leaning or tilted head needs the same clip moved by hand; full beards hide most of the mouth: no beards in close shots.
- Motion QA may report DOUBLE_DRAW for the second pass: draw it with the QA hooks off, or waive it with this reason.

## Check again
Names were looked up in la_index.json, la_extra_index.json, la_fx_index.json, M.MOVES, K.CAST, SL.NAMES and the `@place` names of sn_places.py.
One name: `M.find("shake")`, `OB.find("book")`, `SL.find("yard")`.

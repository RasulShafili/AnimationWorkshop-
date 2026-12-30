# Little Kettle: index of we_placesA.py
1. `from we_kit import *`; the kit's S calls `we_placesA.live(s, **opts)` once per frame. A plain SL.bake has no door, cabin, balloon or rope.
2. Key = `we_square:<light>+<variant>` or `we_valley:<light>+<variant>`. Light: day, sunrise, dusk, night (no `:gold`, use `day+festival`).
3. Views on both: wide, medium, close, low, high. Square also door, pull, stage, tower, roller, dock. Valley also wheel, cabin, inside, rescue, deck.
4. Moving parts go in `live=dict(...)`, a value or a function of f.
5. Sheets: assets/placesA_square.jpg, placesA_valley.jpg (states), placesA_views.jpg (every view).

```python
S('we_square:night','stage',lambda f:f.on('BEN','stage'),live=dict(shrink=0))
S('we_valley:day+break','wide',lambda f:None,live=dict(drop=lambda f:f.p))
S('we_valley:day+rescue','wide',lambda f:None,live=dict(climb=lambda f:step(f.T)))
```
Plate 2400 x 1350. Normal feet y1095. SL.walk(stage) gives the floor.

## we_square
| chapter | key |
|---|---|
| c01 noon | day |
| c02 pink morning | sunrise |
| c04 festival / Friday | day+festival / dusk |
| c05 night stage | night |
| c06 mist | day+mist |
| c07 rescue, then sun from the first ting | day+rescue, day+sun |
| c08 after rain | day+wet |
| platform with cabin (c07_n16, c08_n1) | day+dock, view wide |

- Marks: center, left, right, door (1262,959), handle, stage, speaker, band (on the stage, y852), lip (2110,981). Seat: chair (346,852).
- Walk: paving x30-2370, y955-1340; stage x128-996, y845-858.
- Depth: plate, live layer (z3), then people by feet y. The cable is BEHIND people; a rope in the hands is T.pull / f.put.
- live: door 0..1, minute (station clock), balloon True/False, shrink 0..1, shadow 0..1, lamps True/False, cable True/False, end (x of the cable's free end), turn (roller, radians).
- The balloon shows by itself at dusk, night, mist, rescue, sun. Before c04_n5 and after c08_n3 pass balloon=False if you use one of these. Festival and day have none: pass balloon=True. Its blue shadow on the stage comes with night.
- Cable shows by itself in rescue and sun. Payout (c07_n2): cable=True, end=lambda f: -20+1900*f.p.
- +dock: five steps, marks step0 (bottom) to step4 (top, y900 = cabin floor). doors 0..1. height=0 is flush; one ting below is height=-A.lift(1,.96). The other views are framed for the station, so use wide or V(...).

## we_valley
- Wide states: wide, travel, mist (wheel whole, cabin rides at the drive line; move it with x=1850..610), break, fog, rescue, sun (wheel split, cabin under the left roller).
- `drop` 0..1 (c07_n1): two floors straight down until .3, the rescue cable catches, swings in under the roller, ends at y1180. Sets x, y, swing. Use +break.
- `climb` = step(f.T), 0..6: y1180 in the fog up to the deck (y361), eased like T.pull and A.lift, one rise for each ting.
- `height` = real scale (A.lift(step,k)): right for close cabins, but only a few px in the wide view. Use climb there.
- Large cabin: bare key (view cabin or medium), +low from below. Views medium, close and cabin are EMPTY with the wide states; use wide, rescue, deck or V(...).
- +inside: marks rosie (954,1135), pip (1426,1135), seats bench and right. Town riders are drawn; you place Rosie and Pip. riders=False clears the town riders.
- Other live: swing (radians), split 0..1, turn, fog (y of the front fog; smaller = higher), doors, k.

## cabin(c, x, y, k, height=0, swing=0, riders=True)
x, y = floor centre. riders: True, False, or dict(rosie={pose}, pip={pose}, crowd=False, doors=0..1, t=time); rosie=False leaves one out.
Rosie and Pip in front, 6 riders behind them, 9 more in the back row when k > .3.

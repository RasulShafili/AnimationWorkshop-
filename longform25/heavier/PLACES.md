# Heavier places

Import `hv_places as P` in the stage loader in every worker before resolving the key. Use Filmkit's normal `SL.bake` and Scene.
Queue `P.live(s, **options)` once before `s.flush()`. All moving options use the shot clock `s.u`. Static plates alone omit these props.
`P.marks(key)['stand']`, `P.marks(key)['seats']`, `P.walk(key)` and `P.camera(key, view)` use library conventions. Coordinates below are 2400 × 1350.
Use `:day`, `:dusk`, `:night` for morning, evening, night. Add the shot's push or drift in camera direction.
Ordinary shots use library `classroom`, `hallway`, `bedroom`, `city_street`, `house_street` or the school bus in `school_front`.
Run `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 hv_places_test.py yard buses` here. Substitute any sheet names without places_.

## hv_yard
Stand Ben at `scale`, Omar at `omar`. Walk from `gate` or use `side` to the right of the post.
`P.live(s, value=700, jump=0, tap=0)` draws the dial, sorted at 1000. No seats.
Use 140, 280, 700, 2800, 7000 or 14000 pounds. Interpolate value over the jump and settle jump from 1 to 0 for overshoot.
Pulse tap 0 → 1 → 0 at glass contact near (1599,508). The actor supplies the hand.
Views `pair` and `dial`. Night adds drifting snow and the lamp.

## hv_buses
Same yard looking into the gap. Walk `gate` to `left` or `right`. Keep `front` for passing the mattress.
`P.live(s)` supplies night snow. The bus noses and gate are behind the actors.
`s.seat("BEN","sofa","mat")` seats him on the roll. Pillow centre is (870,1050).
For sleep use a horizontal rig with head on that pillow, feet to screen right. The set supplies bedding beneath him.
Use `bed` to frame the conversation. Return to day for the rehearsal.

## hv_kitchen
`P.live(s, plates=4)` sets 0–4 clean plates. Use 1 with `note=True` for Saturday, 3 at the end.
Sit with sofa at `table_l` and `table_r`, table at `end_l` and `end_r`. Leave one chair empty for Dad.
The table front sorts ahead of sitters. Plates and note follow at 1218.
Use `center`, `counter`, `sink`, `stove`, `fridge`, `front` or `door`. Cut to hv_hall for post.
Views `table` and `plate`. The calendar is December.

## hv_hall
`P.live(s, post=True)` places the envelope beneath the left mail slot. Remove it on pickup.
Set `state` to `whole`, `broken` for step three, `hole` or `cello`.
Walk `post`, `foot`, `watch`, `rosie` around the stair block. No seats.
`P.step(1)` through `P.step(3)` give sole centres. Keep the approach scale fixed on ascent. Damage sorts at 955.
Views `mail`, `stairs`, `door`. Rosie's door is on the right.

## hv_cellar
`P.live(s, crack=0.5)` exposes half the fracture. Animate 0–1.
Use `below` under the hole, or walk between `left` and `right`. No seats.
Opening centred near (1200,210). Place Rosie's peeking head behind the beam for the reverse.
Beam face spans y389–521. Fracture sorts at 890 ahead of a peeking head.
View `beam` includes the opening and the crack.

## hv_bedroom
`P.live(s, envelope_on=True)` puts Dad's envelope on the desk at `P.desk_xy`.
Use False before the reveal. Paper sorts at 932.
Library bedroom marks include `right`, `center`, `front`, `door`, `window`.
Seats are `bed` and `desk`. The desk chair faces away.
Use view `letter` for the insert.

## hv_field
`P.live(s, sink=0.7, rope=True)` spreads cracks and opens the dirt under `ben` on the school field. Sink range 0–1.
Use `s.on("BEN","pull","ben",d=-1)`. Rope sorts at 1099, between the dirt and hands. Front lip sorts at 1170.
Override `ends=((x1,y1),(x2,y2)), sag=34` to match the shot grips. Use rope=False for a separate contact rig.
`pull` and `hedge` are on the left. `fan` is behind the rail at 851, `rail` in front. Standing spectators.
Views `grass`, `line`. Mild day throughout.

## hv_hill
`P.live(s, alarm=1, shake=1)` flashes the parked cars in succession and rattles window panes.
Use `hv_hill:storm` with `P.live(s)` for flying umbrellas and rain.
Follow `top`, `mid`, `stop`, `cross` downhill. Road starts at `P.slope(x)`. No seats.
The crossing sign sorts at 941. Supply the rolling van in the shot ahead of parked cars.
View `bottom` frames Ben and the crossing.

## hv_pool
`P.live(s, state="full")`, then `state="wave", wave=1`, then `state="empty"` for flooded café.
Raise wave 0–1. Water sorts at 1150 in front of a jumper at `water`.
Use `edge`, `deck`, `exit` for dry ground. The basin polygon is for splash landings only.
`cafe` and seat `stool` are behind glass and floodwater sorted at 785.
View `glass` frames the café.

## hv_zoo
`P.live(s, mode="idle")` puts the elephant behind the level seesaw.
Use `mode="sit"` or `mode="panic"` with `s.seat("BEN","table","low")`.
Board sorts at 1150, high elephant at 1160, Ben at 1200. Cut between level and tipped. Panic shows the swinging feet, raised trunk and fractured ground. Use the wide view to include the low end of the red beam.
Walk on at `approach`. Use `watch` for foreground or `pen` behind the board away from the idle animal.
View `high` favours the elephant.

## hv_scale
Top-down insert. `P.live(s, state="280")` draws the reading at 1030.
Use "0", "280", "Err", "dead" for reset, weight, overload and failure.
Foot pads centre on (887,837) and (1513,837). Add shoes separately if needed.
`off` is the right mat reference. Use only insert props here. No seats.
View `reading` frames the display.

## hv_park
`P.live(s, prints=8)` leaves 0–8 alternating impressions.
Raise the integer count at each foot contact. Treads and cracks sort at 945.
Print i, starting at zero, centres on (309+183i, 965+29i+33(−1)^i).
Use `start`, `end`, `side` in front of parked cars. No seats.
View `prints` shows the asphalt damage.

## hv_ambulance
`P.live(s, opening=1, flash=1)` opens both rear doors and runs alternating lights.
Animate opening 0–1. Leaves sort at 1049. Keep actors clear of their swing.
Walk between `out`, `step`, `side` in front. Use `inside` behind the doors.
Seat `bench` takes sofa pose. Supply Omar and plaster through the chapter rig.
View `rear` holds both open doors.

## hallway+lockers
Use this exact library key. `P.live(s, dent=0)` updates the seasonal poster.
Raise dent from 0 to 1 on impact. Creased metal sorts at 980.
Use `at_lockers_r` for Brock and `door` for Ben. Clear Brock to show the damage.
Use `front` and `board` for the reactions. Preserve library walk zones and seating.
Centre the insert on (1418,783) with width 880.

## Winter views and the pavement
The kitchen and bedroom use bare trees in every light. Use `hv_kitchen:day+withsnow`
or `hv_bedroom:dusk+withsnow` for snow on the hedge and rooftops.
`cut` selects snowy panes for Saturday's outside, clean_plate, read_note and promise.
The c07 memory keeps the earlier dry view. c08 returns to clear winter light.

`hv_hill:day+pavement` faces the houses. Use feet y 1060–1122 with x 300–2100.
Use a point for the feet rather than a road mark. The c02 hill actions select it automatically.
`hv_hill:day+withsnow` keeps the original slope and alarm positions, with roof and car
snow, snowbanks and wheel tracks. The six_* hill actions select it automatically.
For the dry crossing and wind sequence keep the original day and storm keys.

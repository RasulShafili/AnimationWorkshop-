# Town stages
Import gr_town before resolving cameras. Call gr_town.live(s, **options) once per shot, even at rest. Depth is feet y, ascending. Use SL.marks(key), SL.walk(key), SL.camera(key,view). All keys support wide, medium, close and low (detail near the floor). Seats take A.on_seat with sofa, sorted by A.seat_y. Sheets use gr_people rigs as scale references. Use the chapter wardrobe and acting in shots.

## gr_home
- gr_home+door looks in from the back door. +ben and +rosie use side walls with matching ben and rosie cameras. +window looks back over the sink. :day+open is the finale entry.
- Seats ben and rosie behind table at 1160. Put breakfast props at 1161 around (925,953) and (1475,953). Disable via jam=False, toast=None or table=False.
- live(s,lamp=1,sun=p,toast=p) moves light and toast from 0 to 1. Clock follows 300 to 401 minutes. Override minutes=401 for 6:41 or use :day for 6:50.
- Lift fridge by lift pixels from (1916,932), depth 916. Use horse=True for the reveal or draw separately at 915. Marks door, sink, lift, left, right, front. Views table, clock, fridge, window, step.
- +garden has mom seat behind sill 980, step=1 loose. +front has gutter=1 sagging, car=False removes parked car at 1110. Use lamp=0 for dark kitchen.

## gr_tram
- gr_tram starts downhill. live(s,push=p,dust=d) uses 0..1, breach at .39. Nose x=972+980*p before rotation. Actor push pose belongs to shot.
- +hole defaults to impact. Use car=False to inspect damage. +inside shows the cab through the wall, nose x=856+568*p.
- Tram depth 1041, dust 1115, bag 1132. Inside bag=True by default. Disable when held and call moneybag(c,x,y) at its base.
- Marks left, right, center, push, bag. Views nose, hole and judge. +aisle has a witness seat and glass view. +repaired clears the tram.
- +court has judge seat behind the bench at 1100. Use left for Ben and right for a witness.

## gr_night
- +garage uses shutter=0..1 closed to open. +bakery has a bread display. Marks left, center, right across the pavement.
- +tina shows Kevin asleep on a salmon. Use view cat, sleep=False to wake, cat=False for a separate rig.
- +bedroom uses pillow=0..1 and page=True. Bed seat at right, pillow camera at left. Use :day+bedroom with reply=True for morning.
- +piano uses piano pixels of lift, stool seat and keys view. +clock uses minutes since midnight and clock view.
- Piano depth 955, cat, shutter, clock and pillow 1035. Keep foreground passes at 1180 or nearer.

## gr_pier
- gr_pier is dry noon. +rain starts drops, +storm brings overtopping waves. live(s,rain=.12) overrides density, 0 to 1.
- Deck marks end, center, left and right, seat bench. Use end view for Elsie and cast the full character here.
- +cell uses left and right for observers. View dot frames the red coat at (1510,655). Set dot=False when she leaves.
- :storm+cell hides Elsie by default. bars=False removes four bars. Pass t=seconds across cuts to match water.
- Deck 780, breaker 1290, rain 1450. In +cell both weather layers stay behind sill 943.

## gr_station
- Base entry looks through the open jamb. +lost has shelf view. +radio uses mic camera and live(s,signal=1) for the meter.
- Use desk seat for Finch or Boris, behind console depth 1140. Left and right marks are for visitors.
- +light uses lens view and warden mark. turn radians overrides rotation, keyring=False clears the launch key.
- live(s,boats=3,t=seconds) animates the harbor at 801 behind railing 910. :dusk+light uses two boats. Foreground rail 1320.
- +helm has a rotating wheel (wheel radians), Kevin photo and compass at 1200. Place Tina at center.

## Index
Use one variant per key. Each +high is a separate elevated setup with its own walk zones and high camera. Use the normal camera names wide, medium, close and low on every stage. Set t for continuous seconds across cuts. Without an override the layer clock is s.u.

| Key | Extra views | States and variants |
|---|---|---|
| gr_home | table, ben, rosie, fridge, clock, window, step | +door, +ben, +rosie, +window, +open, +front, +garden, +high breakfast with sun. Defaults to night. Use :day in c13. |
| gr_tram | nose, hole, judge, glass in aisle | base slope, +hole, +inside, +court, +aisle, +repaired, +high tracks |
| gr_night | cat, pillow, keys, clock | +garage, +bakery, +tina, +bedroom, :day+bedroom, +piano, +clock, +high pillow |
| gr_pier | end, dot | base noon, +rain, +storm, +cell, :storm+cell, +high dry deck |
| gr_station | entry, shelf, mic, lens | open entry, +lost, +radio, +light, :dusk+light, +helm, +high radio desk |

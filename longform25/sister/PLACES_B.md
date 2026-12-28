# Sister locations B
Import `si_placesB as B` before stage lookup in each worker. This also imports this film's si_town for the shared bay, sky and houses.
Use `B.camera(key, view)` with shot drift. All keys have wide, medium, close and low. Low is a lower crop like group A, with unchanged perspective.
Read `B.marks(key)['stand']`, `B.marks(key)['seats']` and `B.walk(key)['floor']` in 2400 × 1350 pixels. Use Scene.on and Scene.seat.
Queue `B.live(s, **controls)` once per frame. Pass t for continuity or use s.u. Filmkit flushes the queue. Stand-only sets have empty seat maps.
For sheets from sister run `ulimit -v 1500000; FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 si_placesB_test.py garden` substituting any suffix.

## si_garden
Use day or dusk for c02_n7. Match gap to si_tower exactly at 1200,675 width 2400. Use miss for the cushion insert.
Run to hero on the shed. Land to friend to back on the house. Lips x640 and x1680 at y855.
Short is on the right cushion at x1620 y1140. For si_people.lava with miss=True use rise=-285 for the lower landing.
At depth 10 squash=0..1 lowers that surface by 65*squash px. Adjust feet accordingly. Wind moves grass with wind=1.
Walk only on the two ledges and cushion band. No seat or connecting floor.

## si_harbour
Use day for c02_n3–4, dusk for c03_n4, night or red for c07_n9–12. Extra views boats and lift.
Walk left through hero and friend to right on sand y1170. Leave the middle free for si_things.lift_boat.
Jump between deck0, deck1, deck2 at x390,1200,2010 on y894. No walk surface between hulls.
Fleet depth 10 keeps feet planted. Set wave=1 for ripples and foam, glow=0..1 for lava reflection.
No baked seats. Uncle and lifting boat are a separate cast action. Place boarding passengers on deck marks.

## si_home
Use dusk+kitchen for c02_n6. Try table or sink. Stand center or sink, sit table_l/table_r/end_l/end_r. Peas=True by default (keyword peas) at 1300.
Use night+hall for c04_n1 and c04_n8. Walk ben to center to rosie. Use moon to see Gladys. No seat.
Use day+ben for c04_n4 or night+ben. Stand right or window. Seats bed and desk.
Use night+rosie through sunrise+rosie for c06_n7. Stand ben_sit and ben_hug, leave bed_edge empty.
Use room-specific floor and block polygons. Library furniture fronts sort automatically. Lamp glow and dust at 5 respond to lamp=0..1.

## si_museum
Use day for the cool c05_n1–2 memory.
Go from fossil to dates for the wall reveal. The sign reads 1627 1727 1827 1927.
Walk left, hero, friend, right behind the camera-side edge of the aisle at y1170.
The rope and skeleton are baked behind the aisle. No seat.
Set shine=0..1 for moving light on the sign at depth 8.

## si_tunnel
Use day or dusk for c03_n7. Repeat with red+smoke for c07_n7.
Track left through hero and friend to right at y1170. Finish on exit.
Road spans y958–1320. No seats or vehicles.
Set smoke=0..1 and speed=1. Red and +smoke both default to full smoke.
Clouds, sparks and exit glow at 5. Thin foreground haze at 2000.

## si_fair
Use day or dusk for c03_n2. Also night and sunrise. Extra view wheel.
Walk left, hero, friend, right across the confetti strip y1110–1330.
Seat chair at the lemonade stand. Keep the aisle clear for the hug.
Wheel at 12 turns behind actors. Set spin=.19 radians per time unit and bulbs=1.
Booths, signboards, bunting and chair are baked.

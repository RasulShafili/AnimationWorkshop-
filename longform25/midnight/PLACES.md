# Midnight locations

Import `mn_places as P` before resolving any keys in every worker. Bake with SL, draw with Scene.
Queue `P.live(s, **options)` once before flush, including on inserts. Bare plates omit live details.
Use `P.marks(key)['stand']`, `P.marks(key)['seats']`, `P.walk(key)` and `P.camera(key, view)`.
2400 × 1350 coordinates. Add drift or push to the named crop. A +suffix selects artwork, not the camera.
For seats use `s.seat('BEN','sofa','left')`. Use the shot kit for speech, hand contact and acting.

## mn_hall
Use `:dusk`, `:night`, `:day` for evening, midnight, aftermath. Choose +stage, +audience, +face or +poster.
Stage marks ben, omar, mic and wing. Chairs left and right face inward. +face needs the face crop.
`P.live(s,time='23:59:59',mic_on=False,rain=True,ben_crossed=True)` draws behind actors except mic at 1004 and paper at 1500.
Supply the current HH:MM:SS each frame. Poster crop reads the strike. Face softens the clock.
+audience uses front only. Choose reaction='watch', 'clap' or 'gasp' for cached poses at 1125. Morning clears guests.

## mn_stairs:night
Use step and next as seats, Ben on step. The tread is at y 874.
The pair crop holds both sitters in the light.
Use landing for an arrival at right and bottom for the lower tread.
Walk along a tread. Change height with a staged step or cut.
Rail and snowy window are behind cast. No live options.

## mn_kitchen
Use :day for breakfast and :dusk for evening.
Stand ben and omar behind the table or seat them at l and r.
Use mom at left, garden at glass door, front in front of table.
Table repaints at 1130. Jam at (1179,790). Keep crossings on front row.
Use table or garden crop. No live options.

## mn_porch
`P.door(day=14,inside=False,closed=False)` returns mn_porch:day+out14. Day range 1–31.
Outside use visitor on porch, host near hinge, bell at right, path below and window upstairs. Crops door and up.
Use window only outside. Sill and canopy cover lower body. Give Ben a downward gaze.
Inside use visitor outside, inside for host. Closed leaf at 1096 hides visitor. Cut between keys.
Snow rises daily. Cake on 1, umbrella on even days, scarf on later odd days. No seats. Items rest at threshold.

## mn_park
Seat elders at west, middle and lee from left to right.
Ben and Omar stand at ben and omar on the front path.
Dog mark dog to Lee's right is for the kit animal. Enter from path.
Boards and stone pedestals repaint at 1085. Walk across below 1110.
Use lee and board crops. No live options.

## mn_bedroom
Use :night for 00:01 or :day for 15:00.
Seat Ben on bed. Pillow centre (961,838). Supply lying pose and quilt overlap separately.
Stand at ben, foot or front. Bed and drawers are behind cast.
`P.live(s,ring=True)` lights Omar's call at 961. Default silent. Use phone=False once picked up.
Crops call and phone. Screen centre near (745,818).

## mn_street
Thrower ben, friend omar, targets one through four from left to right.
Use hits crop or full width for the throw. Walking lane below 984.
Aim at SLOW (659,489), bin lid (1090,746), shelter roof (1790,320).
Shelter bench is scenery. Cast stands in front.
Supply snowball and reactions in the shot. No live options.

## supermarket
Library checkout. mn_checkout is also registered for earlier shot keys.
Use customer, cashier and center for Ben, cashier and Mom.
Use checkout crop for the pair and full width for shopping.
Read props.till and props.belt from marks. Library checkout sorts over cashier.
Walk on the customer side. No seats or live options.

## mn_phone
+towel and +whisper place Ben automatically at selfie. No second actor. Use over=dict(mouth=.4) for manual playback.
`P.live(s,progress=.35)` sets the playback head. Default advances over 12 seconds.
+list or mn_list shows 21 entries in three columns, December 10–30. +roof is a photo only.
The bezel draws last at 2200. Keep camera near full width. No seats or walk action.
Use kit overlays for gestures and gallery swipes. The towel wrap is composed for the frontal idle pose.

## mn_watch
`P.live(s,time='08:12')` accepts HH:MM or HH:MM:SS.
Default 00:01. Drive digits from shot time.
Use near-full width and drift around (1200,657).
Readout paints over the watch. No cast, walking or seating.
Use the kit wrist prop in actor shots.

Run from midnight with `export FK_WORKERS=2 PYTHONPATH=../pipeline; ulimit -v 1500000; python3 mn_places_test.py`.
Append sheet stems such as hall porch calendar for a subset. Calendar groups each day as outside open, inside open, outside closed, inside closed.

## Reverse angle
P.hall_reverse_bg(c,"dusk") or "night" paints the whole world from two cached soft audience plates. Night adds gold paper. P.show schedules it at depth 810 in REVERSE_SINGLES (Ben close-ups), skipping poster, clock and foreground mic. No shot edit needed. See assets/kit_reverse.jpg.

# Daisy A · Room Nine and the tower

Use `from dy_kit import S` and `import dy_placesA as A`. The kit queues live layers once after paint. With plain filmkit call `A.live(s, **options)` before `s.flush()`. Bare plates are shells. The angle goes in the stage key, the crop in the view. Append states with a plus sign, e.g. `dy_room9_back+last`. Every key has wide, medium, close and low. All numbers use the 2400 × 1350 plate. Shared standing marks are center (1200,1100), hero (980,1100), left (760,1100), right (1640,1100).

## dy_room9 · c01–c08
- From the board toward 30 pupils. Use wide for the roll call, row for the third row. The table below gives the five other camera positions.
- Seat r3c1 or ben (1875,1005) is beside the radiator. Seat r3c2 or remy (1605,1005) is beside it. These numbers give floor points. Seat tops are .38 m above the floor.
- Use +morning for c01, +day by default, +dawn for c03_n13–15, +last for c07 and +new for c08. Last adds boxes, bare picture marks and crane. New adds plants, pale radiators, bowls and changed seating.
- Live controls include clock, board, houses, wipe, door, case, inside, case_open, light, bowls, crane, dust, rows, desks and teacher_desk. Use the camera that sees each object.
- `S('dy_room9','row',lambda f:A.class_sit(f,'mixed',rows=[3,4,5]))` leaves the two foreground rows outside the shot.

| Stage key | Useful views | ben / remy floor marks | Stand marks and use |
|---|---|---|---|
| dy_room9_back | wide, board, door, case, row | 525,1005 / 795,1005 | board 670,756 · teacher 1190,753 · door 2080,756 · step 2080,808. Board and entrance, pupils seen from behind. |
| dy_room9_door | wide, row, close | 2015,1005 / 1745,1005 | door 262,1270 · step 456,1210. Look into the class past the jamb. Use _back for the opening door. |
| dy_room9_row | wide, row, pair, close | 880,1155 / 1086,1077 | aisle 539,1155 · window 1117,1155. Across the class with six pupils along row three. |
| dy_room9_desk | wide, case, desk | 1875,1005 / 1605,1005 | Lit case centre 1220,1128 in the foreground. Use wide over it toward the pupils. |
| dy_room9_close | close, pair, row | 850,1155 / 1219,1077 | aisle 509,1155 · window 1087,1155. Isolated third row, radiator and window. Use pair for c04_n10. |

Rows count from board to back 1–5. Columns count from radiator to aisle 1–6. Get exact coordinates with `A.marks(stage)['stand']`, `A.SL.seat(stage,'r3c1')` (x, y at hips, floor at shoes) and `A.camera(stage,'close')`. Each angle projects its own seats. Off-camera seats can be outside the plate. Use `sit` facing d=-1 for side views, `sofa` for front, and `wear=dict(view='back')` with sofa from behind. Use `desks=False` for board inserts, or `teacher_desk=False` to remove only the large desk.

`A.class_sit(f,'mixed',skip=['BEN','REMY'])` leaves both chairs empty. Skip accepts character keys, seat names or 1-based positions. Use `occupants={'r1c2':'LENA'}` for replacements. Default is KIDS with Ben and Remy inserted at 13 and 14. In +new positions 13–15 become NEWGIRL, REMY, BEN. The physical aliases ben and remy always mean the original chairs. Override scarf or pencil_ear explicitly for changes within a line. Use `rows=[3,4,5]` in class_sit before the kit adds live, or pass identical rows to live if calling that first. Mood accepts a cast emotion, mixed, fear, whisper, giggle, a pose dict, a sequence, or a function of the zero-based pupil index. For c07_n5 use `A.class_sit(f,'fear',skip=['BEN','REMY'],slide=f.u(.2,.55))`. Each occupied chair slides with its pupil.

Clock accepts (hour,minute), '15:55' or decimal hours. Defaults are 8:50, dawn 6:20 and last 3:55. Set `board='12 × 3'` or `board=''`. Use `houses=True,wipe=35/36` to leave the last of three streets of twelve. Wipe, door, crane and case_open take 0–1. For c01_n1 use `S('dy_room9_back+morning','door',lambda f:None,live=dict(door=lambda f:f.u(.1,.6)))` and stage Crow with the door pose. The opening is 1.98 m high. Case uses dy_things.case with `inside=None`, 'stub' or 'fit'. Hide with `case=False` while hand-carrying. Defaults hide it before c01_n5 and on c07_n8, insert the stub from c07_b2 through c07_c2 and show both halves on c08_n9–10. Use explicit controls at the transitions. Dust defaults on. In +last animate `crane=lambda f:f.p`.

## dy_room9_old · c06_n5–7
- Same six keys and views with _old before the angle suffix, e.g. dy_room9_old_close and dy_room9_old_back.
- Same floor marks. Wooden chairs are .26 m high. CROW7 sits at r3c1 and PLUM7 at r3c2.
- Brown-gold flashback by default, empty board, wooden desks, no case. Twenty OLD pupils join the two leads. Eight desks remain empty.
- Use the same live controls as Room Nine. Override mood for the silent class.
- `S('dy_room9_old_close','pair',lambda f:A.class_sit(f,'focused'))`

## dy_corridor · c03_n13 and c04_n8
- Use wide for the lockers and bench, door for the full threshold, close for the gap.
- door (1460,984), step (1460,1080), peek (1310,1020).
- Day by default. +dawn darkens the hall and lights the door seam. +new adds a plant.
- Use door=0–1, clock, dust or through, a clipped painter behind the leaf. In kit live wrap the painter as `through=lambda f:paint_inside`.
- `S('dy_corridor+dawn','door',lambda f:f.on('BEN','peek','stare'),live=dict(door=.26))`

## dy_tower_in · c07_n11–12 and c07_n23–25
- Use wide, lost, door, window or stairs. The window centre is (1730,527) with 153 px of clear radius.
- lost (590,1090), door (1140,966), window (1730,1030), stairs (2130,1110). Move off stairs before impact.
- Default ok or +gone. Set hats=True only before Remy puts them on. The handleless door opens away.
- door 0–1, stairs 'ok', 'gone' or 0–1, fall 0–1 for the planks, shelf 0–1 follows fall unless overridden, dust 0–1 defaults to impact pulses. Leave fall=0 during the stair break. Clear the window mark before its plank drops.
- `S('dy_tower_in+gone','window',lambda f:f.on('REMY','window',tower=True),live=dict(fall=lambda f:.36*f.p))`

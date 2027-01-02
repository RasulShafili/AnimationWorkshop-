# Enemy King cast
Use through ek_kit.P. Each call returns the la_cast rig plus pose, move, hand, contact. d = 1 right or -1 left. k scales the real heights. Apply travel in the shot.
```python
from ek_people import person, WHITE, RED, MAIN
r = person(c,'RUFUS',830,910,t,-1,1,'backwards',crown=True,coat=True)
b = person(c,'BEN',510,910,t,1,1,'idle',helmet=.3,lace='open')
```
- MAIN includes RUFUS, BEN, BERTRAM, MUM, BO, RUBY, GIRL, RUFUS_YOUNG, ADVISER, HOTDOG, BAKER, TEACHER. WHITE and RED each contain 30 names. CITY contains both.
- Use front=True, view='three', 'side' or 'back'. Standard motion_yaw, face_yaw, face_roll, emo, mouth, look, reach, elbows, knees, ankles and wear overrides work.
- RUFUS starts crowned in his coat. coat=False reveals waist cord. crown=False, one_boot=True, wet=True, muddy=True are separate. Use approach, backwards, tie, flat, crawl, reach, string, shout, trying, laughcry.
- BEN defaults bareheaded. helmet=0 on hair, 1 over eyes, False removes. lace='open' or 'clover' or 'bow' or False. lace_side='r' by default, other_lace='bow'. wrist=True or 'l'/'r'. huge_shout or huge=True. sit is on the floor. Use sofa for a seat. stretch reaches both ways, slide is belly down.
- BERTRAM creak, flat, chase. MUM plates, tie, flat. GIRL slip=1 over eyes, 0 up, straw=False removes. BO, young Rufus and townsfolk wear helmets by default. RUBY key=False hides pendant.
- All can run, tag, frozen, boots, pull, pillow, throw_helmet, clap, stand_muddy. Use props=False for separately staged objects. Aim reach in H units at the partner. Use the kit SHOE and CHAIN for multi-person contact. Set crown=False and coat=False explicitly for Rufus in CHAIN.

## Contact and timing
- Use f.on for custom moves. f.walk queries M.pose directly, so reserve it for library gaits. Supply x/y travel in the shot. For backwards, the signed offset is rig['pose']['travel'] * rig['h']. Approach needs the shot's depth change.
- At c01_n3, c06_n5, c07_n26, c08_n8 see contacts() and cast_shoes.jpg. The croucher uses tie with props=False, head_x=-.111*d and face_roll=-.47*d. Place the hip .416 H behind the shoe. Connect the two returned hands to the actual ankle and redraw LH.grasp on top. The stander's front ankle label is M.lead(-d)[0]. Set lace_side to that label and sock_side to the other one for Rufus. Pass lace=False to omit the close shoe knot when drawing it separately.
- At c07_n10 through c07_n23 use flat or boots for prone bodies. The x origin is the hip. The standalone flat pose removes crowns and Rufus's coat by default. Use the two actual hands and ankles to register the next person. The kit's explicit reach, knees and elbows override cast poses and need their own checks. Direct tests of the current SHOE and CHAIN override values produced RUBBER_ARM. Avoid importing those targets into a new shot unchanged.
- At c07_n18 creak accepts down=0..1 and buttons=4..0. At c07_n25 use stand_muddy with coat=False and one_boot=True. string=False hides the waist winding. At c08_n7 and c08_n9 animate slip from 1 to 0.
- Bo's snack and the adviser's scroll are automatic in idle without explicit reach. Use props=False for separately drawn objects. The small helmet, plate table, cart and bridge props belong to the shot or set. The wearable young Rufus helmet is part of his rig.

## Review
From longform25/enemyking run `ulimit -v 1500000; PYTHONPATH=../pipeline python3 ek_people.py` to write the 24 cast sheets. Run `PYTHONPATH=../pipeline python3 -c 'import ek_people as p; assert not p.check(p.PEOPLE)'` under the same limit to check one sample per move and facing.

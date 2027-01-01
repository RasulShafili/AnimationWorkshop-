# Scared | T = sc_things
Use the film kit. Every insert paints 1920 × 1080 and takes (c,u,t), u in [0,1] per action, t the shot clock. Keep the camera close to centre. Extra options follow t.
```python
from sc_kit import T, ins, held
door_video = ins(lambda f,c: T.ins_phone_video(c,f.p,f.t))
with_bag = held('suitcase',hand='r')
```

| Line | T function and extra options |
|---|---|
| c01_n1, c02_n7, c03_n10, c07_n1, c07_n11, c08_n6 | ins_clock(hour='3:07') accepts '9:00', '3:00', '3:19'. For tower use clock(c,x,y,r,hour='3:07',t=0). ins_bell(swing=None) automatic or signed -1..1. |
| c01_n6 | ins_toes_salt |
| c02_n9, c03_n10 | ins_string_tie, ins_string_floor(walk=None) tracks by u unless walk supplied |
| c02_n10 | ins_cereal(milo=True) shows sleepy Milo in the bowl. milo=False for the bowl and salted thread alone. |
| c03_n3 | ins_fry picks up at .45 |
| c04_n7 | ins_phone_video uses sc_people knock. Pass continuous u across reaction cuts, contacts .30 .60 .90. |
| c05_n6, c05_n7 | ins_scissors(snip=.48), ins_string_finger |
| c05_n8, c05_n9 | ins_calendar(day=None) cycles Tue–Fri or takes 0..3 or English day, ins_poster |
| c06_n4, c06_n5 | ins_note, ins_salt_glass, ins_map(reveal=0) |
| c06_n7, c06_n8 | ins_photo, ins_photo_alive |
| c06_n9, c06_n12 | ins_map(reveal=None,walk=None,circle=0). Default reveal=u, eight X marks at 1. Pass reveal=1,walk=f.p to trace. circle=f.p draws around the room, withdraws the hand and centres the room for MATCH. |
| c07_n10, c07_n16 | ins_paper, ins_stone_bus contacts .30 .60 .90 |

## Small props
Pass the name string to held, so the kit converts height to **m = pixels per metre**. Direct calls use (c,x,y,m), at the grip, d=1 or -1 and rot in radians. These accept both d and rot unless noted.

- torch(on=1,reach=2.5) points right by default. suitcase, umbrella(view='closed' or 'front'), megaphone, phone(view='back' or 'front'), pot, spoon or wooden_spoon, stick, sign(text='STOP'), comb, cookie, blanket, cushion, lamp(on=0), cushion_lamp, stone, tongs with A, d_paper, paper or safe_paper.
- Centred props use (c,x,y,m) then the indicated options only. number_plate(number=7,rot=0), note(rot=0), photo(t=0,rot=0), mine_map(reveal=1,walk=None,circle=0), grade(letter='D',rot=0), fry(rot=0). Table anchors fries(count=17) or plate(count=0), cereal(t=0) at bowl base.
- string(c,x,y,X,Y,w=5,sag=15,knot=False), endpoint to endpoint in pixels. Use knot=True in c08.
- puff(c,x,y,r,u=.35), ring(c,x,y,r,u=.4) use max radius and particle age 0..1. wall(c,x,y,w,h,u=.6,t=0) grows from bottom left, falling(c,x,y,w,h,t=0,amount=1) from top left. Aliases dust_puff, dust_ring, dust_wall, dust_falling.
- For c05_n7 and c07_n12 call half_string(c,x,y,m,d=1,rot=0,t=0) directly after the hand. For c08_n9 use ins_string_knot(c,u,t) for the repaired loop.

# Kettle Lake cast and props

Use the filmkit imports from the film directory. Each actor returns a rig with head, hip, hands, ankles, height in pixels (h) and pose. Positive d faces right. Supply a line-local animation clock t. Use the shot's progress u from 0 to 1 for one-off actions.

```python
import bg_people as P, bg_things as T
r = P.person(c, 'BEN', x, y, t, 1, k, 'idle', outside=True)
g = T.axe_walk(c, x + T.ppm(k), y, t, 1, k)
```

## People

P.person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose) uses floor y. k is pixels per metre divided by K.PPM. The name lists are P.MAIN, P.KIDS and P.TOWN. K.CAST[who]['body']['height'] is in metres. See assets/cast_floor.jpg for the single baseline and cast_lineup.jpg for detail.

- Ben wears the pale scarf with outside=True. Toby has his hat and tooth gap by default.
- Greta uses emo='sad' or 'scared' for the vulnerable lines. coat_off=True shows her sweater for c05. later=True opens her coat and adds Toby's scarf for c08. Add badge=True once Toby pins it on in c08_n5. For the pin insert use T.badge(c,x,y,m).
- Import P before looking up cast heights. P installs the film-specific hair, garment and expression hooks on the in-process library. Shared files are unchanged. Use P.person for her boots.

## Staged poses

T functions below start with (c,x,y,t=0,d=1,k=1). Call once per frame. They paint directly, so omit the corresponding actors and furniture from other layers. Return a single rig unless noted. Pass face options such as mouth and look directly to actor poses.

| Line | Function and placement |
| --- | --- |
| c01_n1 | folded(desk=True) includes Greta, chair and table. desk=False keeps the chair. |
| c01_n2 | brock_salad() includes chair, table and bowl. |
| c02_n4 | bag() walks at supplied x. Use walk travel for tracking. |
| c03 | kneel() returns Greta, Toby. toby_pull() returns Greta, Toby moving at 1.16 m per clock second. Place x at Greta. toby_star(move='idle') includes stick and lantern. |
| c04_z1 | ben_hats() includes chair, desk and all eleven hats. Frame at least 2.65 m wide. |
| c04_n5 | shaking(amp=1) centres the insert between Greta's hands. Frame about 1 m across. |
| c04_n6 | otis_lunch(u=0,desk=True) sets the duck box down at u=1. Table height 0.74 m. |
| c05_n1 | brock_receipt() includes chair, with y at floor. Use receipt() for the text close-up. |
| c05_n8 | count_money(u=0) centres the insert on four bills, quarter, dime and tooth. Use a 0.44 m wide view and hold u=1. coat_arm(move='walk') carries her folded coat. |
| c06_n9 | axe_walk(move='walk') holds the axe low. axe_tap(u=None) loops, or supply u=1 for impact. |
| c07_n6 | axe_fall(u=0) starts at Greta's walking grip, anchored to her x and ice y. Draw her separately without the axe. |
| c07_n14 | carry() returns Greta, Ben, Toby. Track Greta's gait and supply her x. |

T.hold(c,who,thing,x,y,t,d,k,move='idle',props=None,**pose) draws a two-handed grip. Choose sandwich, pencil_case, notebook, tray, receipt, cocoa, lunchbox or tuba. Example props=dict(half=True). Use the kit's held hook for one-handed items.

## Rescue

- T.seal(c,who,x,y,t,d,k,stretch=None,target=None,slide=True,**pose) anchors x at hip and y at ice. The clock drives push and glide. Pass slide=False with a moving set or to fix the hip. Use d=-1 for retreat. T.SEALS lists eleven samples. TUBA includes the instrument.
- T.chain(c,x,y,t,d,k,stretch=1,pull=0,n=8,others=None,ben=None) starts with Ben's hip at x, ice at y. Use d=1. Increase stretch from 0 to 1, then increase pull in metres to move left. n includes Ben. others supplies names after Zadie. ben is a pose dict. Returns rigs in chain order.
- T.toby_jump(c,x,y,t,d,k,u=0,n=1,stretch=1,pull=0,gap=.48) includes the chain. Returns (rigs, Toby rig). Use the same n and anchor as the preceding chain. Keep pull at 0 through the catch, then hold u=1 while pulling. Toby starts at x + d*(1.12+gap)*T.ppm(k). The set supplies the plate, water and sinking light. Use lantern(star=True,stick=False) for the submerged light.

## Props

Pass (c,x,y,m) where m = T.ppm(k). Centre or grip at (x,y) unless specified. Text stays upright when the actor turns.

- sandwich(half=False,crusts=True,bite=False), tray(food='none'), salad, lunchbox, pencil_case, notebook(number=47), cocoa(huge=False), hat(i=0..10) with brim at y, scarf, coat, tuba, dog(d=1,t=0,walk=False,sit=False) at ground y.
- receipt(new=False), new_receipt, money(count=7), note, coin(value=25), tooth, badge. wall(state=0,brick=True) at floor centre, 2.65 m by 1.96 m. For the actual room use the kit's WALL(state).
- flag(base=False) at grip, base=True for planting. axe(d=1,rot=0) at grip. lantern(star=False,stick=True) at grip, stick=False at light centre. lake_map has fourteen flags.

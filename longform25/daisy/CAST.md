# Daisy cast

```python
import dy_people as P
crow = P.person(c, 'CROW', x, floor, t, 1, k, 'tiny', view='side', hand=1)
ben = P.person(c, 'BEN', bx, floor, t, -1, k, 'scratch', pencil_ear=True)
```

Use the shot's Cairo context, floor coordinates and local t. Facing d is +1 right or −1 left. Scale k is pixels per metre divided by K.PPM. H = K.height(who,k). Each call returns the shared rig with head, hands, arms, ankles, knees, h, pose, hand and contact. The hand entry follows the active hand. Use reach and elbows in fractions of H relative to the floor anchor. Use props=False when another layer draws the item. Use P.person for individual characters so wardrobe and custom movement are applied.

## Names and height in metres

| Name | m | Notes |
|---|---:|---|
| CROW | 2.06 | See below |
| BEN | 1.74 | pencil_ear=True through c01_n7. helmet=True includes harness. |
| REMY | 1.70 | scarf=True by default. Pass scarf=False after c04_n8. tower=True adds three hats and dust and removes scarf. ball=True also removes scarf. |
| DOT | 1.14 | Red ties and crayons |
| PLUM | 1.58 | Ladle on idle |
| LENA | 1.66 | Round glasses |
| CROW7 | 1.22 | Patched brown jumper |
| PLUM7 | 1.20 | Plum dress |
| FOREMAN | 1.85 | Clipboard on idle |
| CRANE | 1.79 | Crane driver |
| HEADMASTER | 1.78 | Cup unless another prop takes its place |
| GRANDMA | 1.61 | Remy's grandmother |
| DRIVER | 1.76 | Bus driver |
| NEWGIRL | 1.62 | Freckles and grey coat |

MAIN holds these 14 names. KIDS holds KID0 through KID27. For a class of 30 use BEN, REMY, LENA and KIDS[:27] when Lena is featured, otherwise BEN, REMY and KIDS. CITY has 40 adults. OLD has 20 brown-clad pupils. Drop two extras if CROW7 and PLUM7 count towards twenty. All have K.CAST body heights and K.HEIGHT entries.

## Crow by line

- c01_n1 use door. The door opening is 1.98 m. Use bend from 0 to .59 for the approach. For c01_n7 use nose or bend=1.115 and seat Ben facing him about .704H ahead. Animate look=(gx,gy) for the glance. stare with eyes from −1 to 1 isolates eye motion in front view.
- Use front=True, view='three', view='side' or view='back'. board writes with chalk from behind. egg holds the egg to his mouth. case holds the lit glass box. knock=0..1 drives the knock. walk and run take a local phase, with travel supplied by the shot.
- c03_n4 brow=1 lifts one brow. c03_n5 mouth=.4 opens the mouth. For c03_n14/n15 draw a chair first with its top .38 m above floor. Use tiny for front, tiny with view='side' for profile, front=True to force frontal in a kit shot. dy_kit.HAND can pass move='tiny', tiny_side=True and its own reach. The seat and desk always belong to the set or shot.
- c07_n18 use hand with child=True. Raised Crow defaults to worried eyes. shout, cry, smile and soft=True are available. c08=True adds the flower and an idle smile. Leave it off before c08.

## Shared gestures

hand=0..1 on a pose or **P.hand(u) raises the camera-side hand. The ear is .55. Use move='scratch' there. Other moves include lean, slide (slide=0..1 moves back .19H, move the chair too), wall, laugh, whisper, clap, desk, sit, break (snap=0..1), hug, point and bowl. For desk and sit place the seat top about .17H above floor and the desk surface .385H above floor. Draw the desktop edge after the character. Use break on classmates for the final snap, never Ben. P.hug(c,x,floor,t,d,k,hold=1) draws both boys on the ball and returns both rigs. Place x at the middle of the flat ring.

From the film directory with PYTHONPATH=../pipeline, call P.cast_sheets() for principal sheets and P.extras() for crowds. P.check_cast(P.MAIN) runs the short rig check. Run each of KIDS, CITY and OLD separately on a busy machine.

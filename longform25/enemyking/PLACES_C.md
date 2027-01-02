# Enemy King C · Home and boat

Use `from ek_kit import *`. Put controls in `S(..., live=dict(...))` or call `f.live(...)` in paint. The kit queues live layers once. For plain filmkit call `C.live(s, **options)` before flush. A bare bake supplies the shell. Every place has wide, medium, close and low. See `C.views[key]`, `C.points[key]` and `C.chairs[key]` in 2400 × 1350 pixels. See assets/placesC_*.jpg.

## ek_home · c02, c03, c05, c08

Default dusk. Use +evening or :dusk, +morning or :day, :night for one lamp, :night+party for lanterns outside. Filmkit accepts evening and morning as plus variants. Common marks center (1200,1100), hero (767,1160), mum (1665,1070), window (1110,985), table (1150,1170). Walk in front of the table at y 1150 or greater.

| View | What to queue |
|---|---|
| table, plates, chair | Three place settings at x 900,1160,1420 and y 779. plates=0..3 lays them left to right, including fractional values. fade=0..1 removes both outer plates for c05_n9. flat=True makes the third plate iron for c08_n6. table=False clears chairs too. Table depth 1110. |
| stairs | Stair seat at (420,861). Use f.sit('MUM','stairs') with Ben near (659,1120). Floor mark stairs (424,1044). |
| lamp | Night lamp over Mum. party=True also lights lanterns outside. |
| cupboard | Stand at cupboard (1810,986). Animate cupboard=0..1. The white helmet is on the upper shelf at (1820,357), clover at (1820,466). Set helmet=False on the pickup frame and draw T.helmet in Mum's hands. |
| cake | cake=True places the face cake on the counter. |
| door | Use ek_home:day+door for the flashback angle in place of the stairs. Stand Mum at door (384,955). door=0..1, default open in this variant. |

Named seats for f.sit are ben (900,843) on a booster, mum (1160,887) and rufus (1420,887). The right chair stays empty until c08. Dialogue, held objects and changing postures belong to the shot.

## ek_bedroom · c02_n8, c03_n7, c04_n3, c05_n1, c08_n4

Night default. Extra views bed, ruby and window. Bed seat (1120,748). Floor marks bed (1100,1040), pillow (1420,1040) and floor (1130,1200). Use +old with sleep='BEN' before he wins the bed, leaving his two shoes out. Default star quilt, head at right. sleep='BEN' or sleep='RUBY' draws the sleeping cast directly. Omit sleep when drawing the actor yourself. Use :day for Ruby's return.
Animate lift=0..1 (alias mattress) for the scratched name at (974,849). At full lift the fringe clears the letters. Set blanket=False to move the quilt to the floor yourself, bed=False for the empty room or stars=False for the old quilt. Bed depth 790. Do not lift with a sleeper.

## ek_boat · c04_n4

Night default. +sleep or sleep=True adds Rufus with boots out, blanket and pillow. Use boat or wide for the jetty, bunk and boots for sleeping, hook for the crown centred at (1905,506). Set crown=False after removal, blanket=False to clear the blanket, bob=0 to stop rocking. Bunk depth 175, hull depth 1120. The marks bunk (1160,1060) and hook (1810,1060) are behind the near hull. A custom sleeper should follow the bunk drift of 7 × bob × sin(1.6 × t) px.

```python
from ek_kit import *
reveal = S('ek_home:night','cupboard',lambda f:f.on('MUM',(1675,986)),live=dict(cupboard=lambda f:f.u()))
third = S('ek_home:day','table',lambda f:[f.sit(w,s) for w,s in [('BEN','ben'),('MUM','mum'),('RUFUS','rufus')]],live=dict(flat=True))
```

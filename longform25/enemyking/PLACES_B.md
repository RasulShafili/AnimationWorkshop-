# Enemy King B · Towns and river

Import `from ek_kit import *`. The kit calls `B.live` once after paint. Give controls to `S(..., live=dict(...))` or call `f.live(...)` inside paint. Plain filmkit needs `B.live(s, **options)` before `s.flush()`. A bare bake supplies the background only. Use 2400 × 1350 plate pixels. Every set has wide, medium, close and low. Read the floor marks with `B.points[key]` and crops with `B.views[key]`. Usual marks are center (1200,1100), hero (940,1100), left (700,1100) and right (1660,1100). Hill uses y 1190.

Put time before variant, e.g. `ek_whitetown:dusk+party`. Times are :day, :dusk, :night, :sunrise and :storm. A view changes framing only. Use the key or live controls to change the scenery. See assets/placesB_*.jpg.

## ek_whitetown · c02, c03, c06, c08
| Key | Extra views | Blocking and live controls |
|---|---|---|
| ek_whitetown | throne, biscuit | Stand Bertram at king (1780,865), Ben near (1130,1100). Seat throne at (1780,682). Dusty biscuit and March calendar at the foot of the dais. Stand on biscuit (1430,1016). Use biscuit=False after pickup, throne=False to clear dais. |
| ek_whitetown+street or +morning | medium | Clear street for running and carrying. |
| ek_whitetown:dusk+party | statue | Moving lanterns and bronze Ben at (660,1020). Set unveil from 0 to 1, or statue=False for just lanterns. +statue also works in the daytime square. Party guests belong to the shot. |
| ek_whitetown+map | room, map, biscuit | Pale room with the same biscuit, one red row and eight miniatures. Put Bertram at map (1750,1050). Set roll from 0 to 1 to move them. rollers controls count up to 8. Table depth 1115. Use the room crop for faces, map for detail. |
| ek_whitetown:night or :sunrise+doors | door | Stand near (903,987) below middle knocker at (970,452). door mark (970,930) is the step. Set lit from 1 to 0 for lights out, door from 0 to 1 for opening. +dawn and +doors also work. |

## ek_redtown · c02–c04

Use wide with actors or rows for the count. `ek_redtown:night+rows2` shows the c04_n4 view. Set rows=5,4,3,2,1 for opening, Saturday two, three, four and five respectively. White houses have dark windows. Animate paint from 0 to 1 on the lowest remaining red terrace, then decrease rows by one and clear paint. Keep rows at 1 after Saturday five. The little boat under the jetty appears at two or fewer. Override with boat=True or False. View boat for the boots. For the king close up use ek_boat+sleep in C. Shore mark (920,1010). pillows=True adds four people at x 315,769,1223,1677. Leave off for your own cast.

## ek_bank · c07_n23–m3

Storm default. Water beyond the mud. Edge (1400,954), mud (1200,1110). View mud for the landing. Give mud a local splash phase 0 to 1 with x, y and size (defaults 1200,1100,300). For cast use muddy=True and crown=False as needed. Use the kit SHOE for c07_n26.

## ek_hill · c02_n1, c08_n1–2

Wide for the whole valley. White left, red right. View bridge for the two paint colours, line and posts. Foreground overlook (1200,1190). +broken removes the span. :dusk+boats supplies seven boats carrying 41 people in alternating directions. Animate boats from 0 to 1. :dusk+new replaces the old bridge with a single wood colour and flowers.

## ek_newbridge · c08_n2–9

Dusk default. Flower swags on one continuous handrail, no centre paint. View rail, mark rail (1160,949). flowers=False clears swags. +mixed or mixed=True adds eight background people along the sides, leaving the middle open. Keep it off if using your own crowd.

```python
from ek_kit import *
map_move = S('ek_whitetown+map','room',lambda f:f.on('BERTRAM','map',d=-1),live=dict(roll=lambda f:f.u()))
last_knot = SHOE('BEN','GIRL','ek_newbridge',big_d=1)
```

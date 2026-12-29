# Bellwater locations B
Import ts_placesB before lookups in each worker. ts_kit queues live automatically. Give S a live=dict(...) or call f.live before it does. For raw Scene use
```py
import ts_placesB as B
s.seat('BEN','sofa','front')  # Scene on ts_stage:night+full
B.live(s,applause=1)
```
Flush once after actors. B.sets lists keys. B.views(key) gives rectangles, B.camera(key,name) gives filmkit coordinates. Every set has wide, medium, close and low (lower crop with fixed perspective). Add drift or push. B.walk(key)['floor'] holds polygons. B.marks(key)['stand'] includes hero, friend and center. Use B.SL.ppm(key,y)/B.K.PPM for actor scale. All numbers are on 2400 × 1350. A smaller y draws first. Use an explicit :day before +variants with ts_kit.

## ts_fair
c04_n1–4 :dusk, c05_n6–7 :night, c06 :storm+closing to :night+closing. Views match, swings, prize. Pair x952/1448 y1130, gate y937, swing x451, floss x2040. Walk y1050–1320, avoid swing and tub at back left/right. Spare chair x191 y1220. Swing and floss at depth 20, table y1165 (pads y844), chair y1210. Controls swing=.24 radians, bulbs=0..1 (switches in order), floss=1, table=True. Closing defaults to .28 lights and no table. Set table=False for P.wrestle.

## ts_stage
From hall use :day for rehearsal, :night+show, :night+dark, :dusk+gold. Views mic, high. Rosie center x1200 y975, pair x935/1465. Walk x430–1970 y879–1023. Lights behind actors. bulbs=0..1, curtain=0..1 rolls the wings up. Front chair backs are foreground scenery.
From stage use :night+full, :night+emptyhall, :dusk+final or :night+audience for bare chairs with bulbs. Use seat for both c05_n3–5 and c08_n5–9, row for wider. Ben's front at x1061 floor1160. Remaining seats r0c0 through r4c7, front replaces r0c3. Rows y1160/1004/898/819/761, chairs at row minus 5, actors at their seat depth. Walk only in the aisle y1230–1340.
Full adds 30 extras. Final adds 39 plus 260 baked standing on tiers. Supply Ben in front. crowd=N overrides seated extras, reserve=('front','r0c4') keeps seats for named actors, applause=1 animates seated extras. For a ticket leave front unoccupied. Use B.SL.seat(key,'front') for x,y.

## ts_home
c02_n1–3 and c08_n2 :day+kitchen (default room), :day+hall, c03_n6 :day+ben, :day+garden, :night+hall / +ben / +garden for midnight. View fridge in kitchen, seat in bedroom, kitchen and garden. Library room floor polygons, furniture and seat names carry through. Pair floor y1021 in kitchen, 1176/1092 hall, 1151/1091 bedroom, 1130 garden. Hall is standing room only. Garden walk y951–1320, chair x390 y1080. Bed and desk in +ben, table_l/table_r/end_l/end_r in kitchen. The kitchen table is a foreground layer. Use door=False with P.fridge. Closed grip x1693 y775 at depth 8. lamp=1, wind=1 control lamp and petals.

## ts_lake
c04_n5–10 :dusk, :night, c08_n3 :day or :sunrise. Views edge and water. Pair x525/997 y1110, edge x1280 y1090. Walk x40–1360 y966–1210, foreground chair x212 y1235. Water to right. Wave glints y8, van y1030, optional mask y1032. Use live=dict(van=(713,1030)) on jetty, then (1825,1090) in water. roll in radians, sink and wet 0..1. sink>0 clips behind jetty. Optional waterline=964 for lifting van at right (keep between 927 and 1214). wave=1 controls drift. Omit van if the shot draws Bell inside it.

## ts_park
c01_n1–4 :day+truck or :day, c03_n2 :day+ditch, c03_n3 :day+forest. Views high, ditch. Pair x756/1596 y1160. Run along y1160, walk y933–1200 except behind ditch bank y1018 or through truck. Chair on grass x175 y875. Wind leaves depth 20. truck=True draws T.pickup x1250 floor986, lift in px. car=True gives a trapped car behind the grassy bank (depths 980/994). Use truck=False or car=False when P.truck or P.car draws its own. P.throw supplies tree. wind=1.

## ts_stairs
c03_n4 :day, c03_n5 :day+piano. Views landing, high. step0..step10 have separate tread polygons, B.step(i) gives x,y. Advance one tread per footfall. Pair x1126/1480 y830. Walk landing x860–2350 y775–891, chair x2240 floor830. Piano defaults x1740 y837 and draws at y. Set piano=False for P.piano, open_=0..1 for the top lid. Window light behind the climb at depth 4.

## Five-line shot example
```py
from ts_kit import S
key = 'ts_stage:night+full'
def front(f):
    f.sit('BEN','front')
shot = S(key,'seat',front,live=dict(applause=1))
```

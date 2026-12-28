# Saltby places B

Import in every worker before resolving the stage. Example for a Scene on dr_cafe:night

```python
import dr_town as B
view = B.camera("dr_cafe:night", "six")
s.on("BEN", "idle", "bell")
s.on("OMAR", "idle", "guest", d=-1)
B.live(s, state="floating", water=1, drift=0)
```

Filmkit flushes once. Apply the view through the shot camera with the usual drift. Use 0..1 controls driven by line progress. Live motion uses s.u. Static bake alone omits live furniture and effects.
All keys have wide, medium, close and high. High is a crop in SL. For actual downward pitch use B.high_view(full_scene_PIL,key) on the complete 16:9 composite instead of cropping. This rotates the view from the same camera position. See placesB_art_high.jpg.
B.marks(key) lists stand and seats. B.walk(key) gives floor and block polygons. Use s.seat(who,"sofa",seat,d=1) or d=-1 for the front-facing test poses. Avoid walking through occupied furniture or moving props.

| Key | Extra views | State and live options | Marks, seats and depth |
|---|---|---|---|
| dr_cafe | six, counter | dry, floating, wet, good via state. Use night for c04. water overrides state. cat=True waves beside cake. drift 0..0.55 carries chairs left | bell and guest stand in aisle. chair1..chair6 left to right only when grounded. front crosses before chairs. Water covers feet at 1400 then floating chairs |
| dr_street | bell | dry, flooding, flooded via state. water 0..1. Automatic crest peaks at .5 or set crest=0..1. At full water animate drift 0..1 to pass six chairs | left, center, right along curb. cafe by door. bench_l/r and cafe_l/r are fixed. Same water order |
| dr_art | page, clay, door | rainy day. rain=1, clay 0..1 flattens mound, opening 0..1 | ben and omar seats behind desk. center aisle, teacher behind clay at (1559,920), door right. Tables at 1190 |
| dr_studio | sofa, window | day. on_air=True pulses tally. opening=1 for c06 exit | left_guest, middle, right_guest on sofa. host stands right. Window behind actors centred (1947,475) |
| dr_kitchen | pair | dusk or night. steam=1 over pot | table_l/r behind bare table, end_l/r at ends. sink to center clear |
| dr_mayor | frame | day, night, storm. page=True until removed. glint=1. artwork(c) optional override at page origin | frame behind host at (1210,445). host_chair behind desk, armchair right. left to front around desk |
| dr_cinema | pair | night. light=.7 projector | Lock pair for c03_n10, c05_n7, c08_n4. Seat omar right, add ben left for reunion. side outside pair. aisle between rows. Foreground backs 1320 |
| dr_room | writing | night lamp=.7 or day lamp=0 | bed, desk seats. right by door. Use page insert for pen contact |
| dr_garden | van | dusk or night. arrival 0..1, signal=1 | lawn and left beside bench_l/r. Keep path and right clear for van at 1054. front passes before it |
| dr_school | pair, ticket | day. ticket=0 absent, positive slides left to 1 | ben and omar seats, use omar for copy c05_n5. approach to exit along front. Chairs 1159, table 1245 |
| dr_beach | paper | sunrise or day. roll 0..1, wind=1 | left, center, right behind sheet. lounger_l/r. Paper at 1290 spans x=0..126+2108*roll, y=1100..1288 |
| dr_roof | moons | night. moon 0..1 adds shared second moon. fold=0 | left and right flank sofa_l/c/r. edge by parapet. Moon behind cast. Crowd by shot |

From drawn run `ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 dr_town_test.py cafe street` with any place names without dr_. Add --high for pitched previews. JPGs read left to right in cases order in dr_town_test.py.

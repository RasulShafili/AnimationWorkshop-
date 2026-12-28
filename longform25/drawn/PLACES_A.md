# Saltby index
- `dr_harbour` offers wide, medium, close, high, lamp, bridge, moons, seller, chase.
- `dr_pier` offers wide, medium, close, high, pair, brows.
- Both follow `dr_harbour.STATES[lid]`. Use the v4 line ID including dialogue.
- Import `dr_harbour as H` before stage lookup in each worker and use `H.camera(key,view)`.
- Call `H.live(s,lid,**overrides)` once before Scene flush. Bake alone gives a dry daytime plate.

## Coordinates and layers

Use 2400 × 1350 world pixels. The high framing looks up at the elevated subject from deck level. It uses the same perspective as wide. Add camera drift or a 2–4% push per second in the shot. `H.marks(key)`, `H.walk(key)` and `H.bake(key)` use SL conventions.

Harbour feet left 810,1200 and right 1210,1200. Center 1050,1200 and front 1320,1300. Walk across x 10–2390 at y 1130–1349. Stage 1650,914 is a separate standing mark for the festival. Bench floor 2180,1120 and seat top 1062. Avoid the far right while approaching a sitter. High frames the gallery, lamp isolates the beam. Seller shows the cat at its ticket counter.

Pier feet left 695,1210 and right or rosie 1920,1210. Center 1360,1210. Walk x 10–2390 at y 1070–1349. Door 2125,1060 is a threshold. Bench floor 259,1050 and seat top 972. Ladder 1000,1210 and brace 1390,1210. Keep x 980–1320 clear when deployed. Pass ladder=True to show the A-frame. Omit it when a pair move draws its own. Use `H.grips(down=1)['brow_l']` for the nominal left pen target. Pass identical hx, hy, hm, down to live and grips. Check actual tip contact in the shot.

Scene sorts the bay, pier rail and shore at 0, descending head at 1110, ladder at 1208 and actors by foot y. Water bands interleave with the actors. Breaking foam at 1700 and rain at 1800 cover the scene. Use Scene.put for additional people. Keep talking faces above the foam.

## Line states and transitions

The single executable table is CHANGES in dr_harbour.py. STATES applies each change forward in script order. c01_n7 alone borrows c07_n1. Defaults show the outcome of each line. Drive progress p from 0 to 1 inside the chosen shot. The shot clock animates clouds, ripples, boat, whale, chimney, cat, crowd umbrellas, beam and rain.

| From | Default picture | Suggested live override |
| --- | --- | --- |
| c01_n1, c02_n8 | rain, then dusk | rain=.55 |
| c03_n1, c03_n6 | break, then showers | sky='rain' |
| c03_n8 | gold, bridge up | bridge=p for lift and splash |
| c03_n10, c03_n11 | midnight, then whale following boat | boat=180*p, sing=p |
| c04_n1, c04_n2 | stalls and cat, then second moon | crowd=.8, moon=p |
| c04_n4, c04_n5 | rising tide, then flooding | water=.35+.65*p, surge=p |
| c05_o1, c05_n2, c05_n5 | grey, night, grey through wet search | water=.3 |
| c06_n9 | storm festival | beam=3.14 |
| c07_n1 | wrapped tower | tight=p, down=1-p |
| c07_n5, c07_n9 | descent to .49, then 1 | down=.49+.51*p, ladder=True |
| c07_n12 | sorry | brow=2*p-1, wet=p, jaw=.1 |
| c07_n14 | torn moon gone | moon=1, fold=p until cut |
| c08_n1 | sun, keeper dragon, happy whale | sing=0 |

Moon controls the extra moon only. Overcast skies hide both. Pier shows the seaward side, with the festival behind camera. Dragon stays above pier frame until down increases. Set dragon=False for separately choreographed rescue hands. Pass look=(.6,.5) for pupils. Shots own walking, lifting, pen contact and transitions.

## Round 2 choreography
Use the high harbour view for c07_n1. Pass rise=u to live, with u running from 0 to 1 over the climb, then cut to lamp. Default rise=1 keeps c01_n7 fully coiled. The splash and beam are automatic. For c07_n5 ease down from 0 to .49. On dr_pier finish down to 1 at c07_n9. The brows view and grips follow the original head geometry. For c07_n12 animate brow from -1 to 1, wet from 0 to 1 and jaw from .24 to 0. The line state gives the end pose. For c07_n13 use dr_ink.cradle with dr_people.rosie and omit the separate standing Rosie. The waterline and festival changes are automatic.

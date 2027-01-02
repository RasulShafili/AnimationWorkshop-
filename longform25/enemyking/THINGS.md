# Enemy King props and inserts

```python
from ek_kit import T, ins
shoe_detail = ins(lambda f,c: T.ins_knot_steps(c,f.p,f.t,hands='king'))
flat_iron = ins(lambda f,c: T.ins_mill(c,f.p,f.t,item='crown'))
```

Pass the shot fraction u in [0,1] and the local animation clock t. Inserts draw in 1920 × 1080 coordinates with their own subtle camera move. Use the IDs below to place them. Look in assets/things_*.jpg.

| Line | T.ins_ function suffix and options |
| --- | --- |
| c01_n2 | helmet_dark |
| c01_n5 / n6 / n7 | crown_rule / crown_gap / tagged |
| c02_n3 / n4 / n7 | week (repaint including cat) / calendar / knot_close |
| c03_n5 / n9 | closed / string572 (one new knot in the crop) |
| c05_n1 / n4 / n5 | mattress / two_knots / tagged |
| c06_n2 / k2 / n6 / n7 | map / knot_steps / string572(touch=True) / post_crack |
| c07_n4 / n7 | dominoes / mill(item='helmet') |
| c07_n14 / n15 / n16 | unwind / wrist / tight |
| c07_n19 / n22 | above / tight with u=1 for a taut hold |
| c08_n5 / n6 / b1 | finds / mill(item='crown') / knot_steps(hands='kid') |

The wrist insert shows a **loose loop held in the hand**. The waist end stays tied. Overhead is a schematic with white on the left. The 572 knots extend beyond the macro frame. For the three spoken steps drive u through .32, .61, .90 at the line cues.

## Direct drawing

- knot(c,x,y,size,progress=1), bow2 with the same arguments, lace_open(c,x,y,size). Anchor at the crossing. Size is tied width in pixels. Run bow2 progress backwards to open.
- string_line(c,points,knots=0,width=5) uses plate pixel points, count or fractional distances along the path, and pixel thickness. string_waist(c,x,y,m,turns=9,t=0) starts at belt centre, width .45 m. coil(c,x,y,m,turns=5).
- throw_arc(c,start,end,u,height=380,knots=6,width=6) returns the moving end. tight(c,start,end,u=1,knots=3,width=6) removes sag. Both endpoints are (x,y) pairs.
- Props take (c,x,y,m,d=1,rot=0,**options). m is pixels per metre, d is ±1, rotation in radians. Origin is centre unless given below. Repaint the round grasp over a held object.
- helmet(flat=False,strap=True,tiny=False,tied=False) anchors on the dome. tiny or tied adds the strap knot. Scale m down for the cupboard helmet. crown or crown_red (iron), crown_white (gold), flat=True gives a plate. plate(col=T.WHITE), three_plates(fade=0,flat=False) fades outer two or makes right plate iron.
- biscuit(dust=True), sausage, key or house_key(string=False), pillow, blanket, cake, scroll, paint_pot, brush, lantern(t=0), scarf(t=0), flag(t=0) at pole foot. Paint pot grip at y−.202m, brush grip y+.08m. Lantern hoop at y−.18m.
- cart or hotdog_cart(t=0,roll=0), steamroller(t=0,driver=True,smoke=True,roll=0,angry=False), map_roller(roll=0) all at ground centre. Driver accepts a cast ID. Use roll=travel_px/(.585*m) for a forward steamroller, .245 for cart, .02925 for model. Real roller width 2.9 m. Driver requires ek_people.
- splash or soft_splash, mist, mud, wood_dust, confetti take (c,x,y,t,size). Confetti starts at top left, mist at centre. For bursts pass elapsed time from impact.

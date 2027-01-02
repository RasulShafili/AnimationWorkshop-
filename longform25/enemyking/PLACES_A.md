# Enemy King A · the bridge, under the bridge, the mill
`from ek_kit import *`, module `A`. The kit queues the live layer by itself (`S(stage,view,paint,live=dict(...))`); a live value may be a function of f. Plain filmkit: `A.live(scene,**options)` once after the people.
Plate 2400 x 1350. One world in all views: white side LEFT, red side RIGHT, mill and current DOWNSTREAM = away from the camera. Only the two views along the bridge look at a town: `_red` has downstream on its left, `_white` on its right. Planks always run across the bridge. Sheets: assets/placesA_*.jpg.

## Light and states (in the stage key)
- Light comes from the chapter by itself: c01 morning (cold, mist) · c02 gold · c03 and c05 sun · c04 rain · c06 night · c07 storm · c08 honey. Name one to override: `ek_bridge+gold`. For c06 write `ek_bridge:night` (the kit then adds the rim light on people). For the c05 memories write the light yourself.
- `+match` = both crowds (ek_people WHITE / RED as cheap moving pictures, never named rigs). Without it the bridge is empty. `+gate` = closed gate (ek_bridge_red). `+broken` = middle gone (side, high, main view).

## Keys
| key | use | views besides wide, medium, close, low | marks (x,y) |
|---|---|---|---|
| ek_bridge | at the line, side-on, on the planks. Default for dialogue | line, shoes, red, white, river | center/line 1200,1100 · hero 1000,1100 · left/white 760,1100 · right/red 1640,1100 · far 1200,760 · far_white 700,760 · far_red 1700,760 · white_out 150 · red_out 2250 |
| ek_bridge_low | plank height, people big against sky, crowd and river. **Best for SHOE** | - | center/line 1200,1150 · far 1200,930 |
| ek_bridge_red | over the white half towards the red town: he comes, c06 gate | line, town, gate | hero/near 1200,1180 · gate 1200,923 · slide 1200,930 · mid 1200,740 · line 1200,669 · far 1200,545 |
| ek_bridge_white | over the red half towards the white town with Bertram's stand | the same | the same |
| ek_bridge_redend | last red plank, shallow water, steps, red bank (c03_n3, c07_n1) | water | heels 1410,1000 · front 1000,1000 · water 1850,1180 · bank 1740,800 |
| ek_bridge_whiteend | Bertram's stand, white bank | stand | `f.on('BERTRAM',**A.KING)` · heels 990,1000 · front 1400,1000 |
| ek_bridge_side | whole bridge, posts, water; the break | white, red, posts | line 1200,690 · left 900,697 · right 1500,697 · white_bank 160,700 · red_bank 2240,700 |
| ek_bridge_high | from the hill | town_white, town_red | line 1446,805 · hill 520,1290 |
| ek_bridge_last | c07: last piece on one post, two plank tongues at water height | post, red, white, mill | post/hero 1200,735 · red_tip 2075,821 · white_tip 325,821 · water 1200,1060 |
| ek_bridge_above | straight from above: the chain. Downstream = up | red, white | center 1200,760 · left 560,760 · right 1840,760 |
| ek_under | posts, dark water, dry ledge at the left | crack, post, ledge | hero/ledge 330,1165 · left 190 · right 560 |
| ek_mill | wheel, press, bank at the right | wheel, out, inlet | hero 1620,1150 · left 1450,1180 · right 1950,1150 · door 2180,945 |

## Live options
- All: `light='gold'`, `crowd=True|'white'|'red'|False`, `mood='idle|frozen|shout|cheer|worried|run'`, `mist=0..1`, `rain=0..1`, `flags=False`, `grade=0..1` (night tint over people), `clock=s` (shifts the movement when a cut goes on in the same place), `rows=5..1` (red rows that are still red; follows the line by itself).
- ek_bridge: `rollers=0..1` eight steamrollers roll in from the left behind the line (x to about 1180, floor rows y 660 to 840; keep people in front, y > 900); `roll_m=6` metres; `broken=0..1` opens a hole round the line.
- ek_bridge_side / _high: `broken=0..1` posts go one after another from the white side, one post with the 2 x 2 m piece stays; `rollers=0..1`; they fall with the deck; `sink=0..1` forces them into the mud; `lean=0..1` tilts the last post.
- When the whole town lies down set `crowd=False` (or only the other side), or the same people also stand behind.
- ek_bridge_last: `lean=0..1`, then `fall=0..1` (post goes, piece tips in, splash; take Ben off it at .2), `bend_l`, `bend_r` or `bend` 0..1 (weight at the tip, planks go under water), `hole=7.4` (one plank missing, metres from the middle, red side: the big man's leg), `tongues='lr'|'l'|'r'`, `post=False`, `boards=14`, `rollers=0..1` (three wrecks at the left).
- ek_bridge_redend: `wade=(x,y,230)` water in front of a standing person, y = water line. `splash=(x,y,u)`, u 0..1, `splash_m`.
- ek_bridge_whiteend / _white: `stand=False`. ek_bridge_red: `gate=0..1` (0 closed, .34 m of air below; draw the slider with z=930).
- ek_bridge_above: `gap=(560,1840)` tips of the tongues, `y=760`, `ppm=134` (80 for the pull-out), `half` (half width of the planks), `chain=True|'red'|'white'` small lying townspeople behind your own CHAIN (`skip` changes who), `pull`, `post=1` the square.
- ek_under: `crack=0..1`, `broken=0..1` (deck opens, posts fall), `lantern=0..1`, `lantern_at=(760,560)`, `dust=0..1`.
- ek_mill: `item='helmet'|'crown'`, `go=0..1` (.45 enters the wheel, .74 leaves the press flat, 1 rests in the water), `speed=.8`, `size=62`.

## Helpers
`A.post_frame(lean,fall)` -> x,y,angle of the front edge of the last piece (sit Ben at y-14). `A.tongue_y('l'|'r',x,bend)` -> floor row for a lying person. `A.steamroller(c,x,y,m,t,d,roll,sink)`. `A.top_person(c,who,x,y,ppm,d,t)`. `A.splash`, `A.flag`, `A.item`, `A.boat`, `A.lantern`.

## Examples
```python
SHOE(stage='ek_bridge_low+match',live=dict(mood='frozen'))                              # c01_n3; c06_n5: 'ek_bridge_low:night'
S('ek_bridge_side+match','medium',lambda f:None,live=dict(rollers=lambda f:.6+.4*f.p,broken=lambda f:f.p),shake=.3)   # c07_n4
S('ek_bridge_last+match','red',lambda f:CHAIN(f,['RUFUS','RUBY','BAKER','TEACHER'],A.tongue_y('r',2100,.5),f.t,x=1830,d=-1,k=.45,poses=dict(RUFUS=dict(crown=False,coat=False))),live=dict(bend=.5))   # c07_n12
```
Sheets again: `ulimit -v 1500000; PYTHONPATH=../pipeline python3 ek_placesA.py bridge_main` (also bridge_ends, bridge_far, bridge_last, under, mill).

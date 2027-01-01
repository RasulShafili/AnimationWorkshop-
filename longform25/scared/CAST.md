# Whitepan people
Import sc_people as P. P.person(c,who,x,y,t=0,d=1,k=1,move='idle',**pose) uses floor y and returns the shared rig. P.MAIN, P.TOWN, P.KIDS. K.height(who,k) gives pixels.
BEN defaults to day. pj=True for rockets, add hoodie=True for c06–07. MILO defaults to raincoat with torch and string. day=True green shirt. torch=False, string=False or spoon=False disable props.
move='sleepwalk' uses 0.57 walk speed. With f.walk use move='walk', speed=.57, asleep=True, pj=True. For still poses use 'asleep', 'sit_asleep' (supply seat), 'wake', 'kneel', 'cry'. front=True for straight on.
move='knock', knock=u (0..1) strikes at .30 .60 .90. BEN defaults asleep here, use asleep=False,pj=True,hoodie=True for c07. r['hand'] centre and r['contact'] outer point in pixels. P.hug(c,x,y,t,d,k,hold=u) returns hero and Milo rigs.

## Staging
```python
import sc_people as P
r = P.person(c,'BEN',x,y,t,d,k,'knock',knock=u)
hx,hy = r['hand']
```
- c01_n2, c03_n12, c07_n6 and c08_n7 share sc_kit.KNOCK for word timing. For standalone moves use P.BEATS. At impact the bare hand centre is x + d × .333H, y − .602H for height H. The leading arm is r facing right and l facing left. Pixel coordinates include pose and scale. With a prop the contact point estimates the prop edge. A caller-supplied reach overrides the gesture.
- For side walking use view='side'. For a straight-on walk use front=True and animate the depth separately. P.person leaves x,y under the shot's control. The returned pose has travel in body heights. Use sc_kit.WALKNIGHT for distance and the trailing beam. Milo's r['torch'] is the lens centre. Milo carries his torch by day too. Turn off built-in props if using an after callback. String is a short hand loop. Use the things kit for the full toe string and story knots.
- For c07_n19 pass hold from 0 to 1 to hug over the catch. Feet stay planted. Queue both as one painter. The hero is on one knee in the hoodie and rocket bottoms.
- For c01_n3 and c07_n3 use f.put(1099,lambda c:P.family_sofa(c,t=f.t,hold=f.p,sofa=False)) on sc_living with the wide sofa. Defaults align to the sofa top at (1005,770). Frame around (1005,691) at width 1280. The function returns the four human rigs. It clips hidden bodies for this view. Standalone family_sofa draws its own couch. P.dog(c,x,y,k,hold) takes the head centre.
- JUNO wears headphones. listen=True moves them to her neck. MAYOR dusty=True changes sleeves, hands and expression. DAD is Juno's father. MOTHER, FATHER, IVY and BABY are the sofa family. IVY carries the spoon. BARBER carries the comb when idle, comb=False disables it. GRANDPA sepia=True warms his clothes. Use sc_things.photo or ins_photo_alive for the complete brown picture and stick.
- Crowd move or mood accepts polite, flat, scared, happy, normal, run and knock. For different objects use move='knock_with',knock=u or **P.knock_with('stone',u). Choices are spoon, stone, pot, sign, comb and stick. A custom painter receives (c,0,0,1000,1) in a mirrored hand-local frame. Place a wall or vehicle in the set for bare-hand contact.
- Pass an actual seat under sit_asleep. The review bench is about .19H high. A direct filmkit seat call bypasses P.person's costume choices. Use the returned rig with a drawn bed or chair for the special sleep pose.

See assets/cast_floor.jpg for metres, cast_main0–2 for variants, cast_ben0–2 and cast_milo0–2 for poses, cast_hug, cast_sofa, cast_tools, cast_moods and cast_crowd for staging. The first 40 crowd figures are TOWN, then 24 KIDS.

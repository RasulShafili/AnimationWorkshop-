# Sister cast and returns

Import si_people before building the cast height table in every worker. It registers the wardrobe in K and adds a garment hook for the cord and sash. All coordinates are plate pixels. Pass a Cairo context in a queued painter. The shot owns the stage, depth, camera drift, dialogue and action progress. Use one action per frame.

```py
import si_people as P, si_things as T
ben, rosie = P.stairs(c, 1+7*u, age=17)
T.tick(c, 1200, 675, 900, u, 'van')  # separate insert
```

## People
P.PEOPLE lists individual IDs. BEN, LBEN, ROSIE4, ROSIE7, ROSIE10, ROSIE, OMAR, MAYOR, PIANO, UNCLE, STRONG, BAKER, TEACHER, POLICEMAN. P.KIDS runs from KID1 to KID11 (red nose). P.TOWN holds 18 extras. P.ages(7/10/13/17) returns Ben ID, Ben scale multiplier and Rosie ID. LBEN at seven and ROSIE4 use their own builds. Age 12 uses scaled BEN with ROSIE10 as the closest match.
- P.person(c,who,x,y,t,d,s,move='idle',**pose) returns a rig. x,y are the feet, d is ±1, s is scale, t is the local move clock. Pass summer=True for Ben, cord=False for Rosie off duty, cord=True for Ben after the handover. Use pose overrides with the walk, idle or run family. Use filmkit for seat moves.
- T.equipped(c,who,x,y,t,d,s,value='4:00') for OMAR, BAKER or PIANO with props. Set value='3:00' for the rescue watch.
- P.piggyback(c,x,y,t,d,s,age=17,rider=None,move='walk',ben={},girl={}) returns two rigs. The feet are caller positioned. Add P.M.pose(move,t,d,b)['travel'] * P.K.height(b,s*k) to the starting x for straight travel, with b,k from ages. Set rider='PIANO' for c03_n7 / c07_n7. Use girl and ben dictionaries for face, voice or cord changes. Reach overrides replace the grip.
- P.stairs(c,step,d=1,s=1,age=17) for si_steps+side. Animate step 1 to 9, using fractional values. Defaults match step0 (1685,1007) and increments (70,-30). Mirror the set or supply x,y,dx,dy for the opposite climb. For arbitrary stair paths use piggyback with move='steps' and supply world feet.
- P.load(c,x,y,t,d,s,kind='two',move='run') or piggyback rider='two', 'five', 'family', 'eleven' gives Ben and a list of passenger rigs. Reserve 2.4 Ben heights vertically. The sofa cushion is at y + (root_y - 1.437) * H. Register that seat in chapter QA. Avoid reusing TOWN indices 0 through 6 and 9 in the same rescue.
- P.lava(c,u,x=640,end=1680,y=855,s=1,age=17,rider=None,miss=False,rise=0,runup=525) returns Ben and optional rider. c02_n7 use age=7, miss=True over carpet. c07_n5 pass each pair of edges and rise in pixels. c07_n16 defaults use si_tower gap. c07_n17 swap x and end and set rider='ROSIE'. Run until .32, apex .585, plant .85, settle by 1. Track the same profile using the rig head. Avoid a second root translation.

## Inserts and props
u is normalized 0..1. Use identical camera and anchors for repeats.
- T.notebook(c,x,y,w,page='cover',u=1,entry='van',turn=0) centred. Pages cover, first, levels, times, index (zoom into the grid), sunday, last, entry, tick. Entry options van, comic, laugh, hide, rescue. Animate turn as a paper wipe and switch page at 1.
- T.tick(c,x,y,w,u,entry='van') c01_n5. For c03_n9 use hide and animate u from 0 to -1 for withdrawal. T.first_page(c,x,y,w) c06_n2 and T.last_page(c,x,y,w,u) c06_n5–6 reveal Just play after .35. T.handprint(c,x,y,w,u,d=1,both=False) c03_n6 on paving, crop above cuffs.
- T.pea(c,x,y,u,d=-1,s=1,mode='catch',t=0) draws Ben too. Returns rig and projectile centre. x,y are feet. Use s=.86 at twelve. Modes catch, rock, hit for c02_n6, c07_n6, c08_n7. Hit includes Rosie and transferred cord. Supply t for step cycle and move feet. Mayor is separate.
- T.stop_van(c,x,y,u,d=1,s=1) includes both people and lunch. Contact .53. T.van(c,x,y,s,d,dent=1) alone extends from the palm in direction d. T.lift_boat(c,x,y,u,s=1,d=1) includes Ben and uncle, reverse u to lower. T.boat(c,x,y,s,d,t) alone at keel centre.
- T.thing(c,name,x,y,w,t=0,d=1,value='4:00') centred. Names melon cactus goldfish sock cake metronome clipboard watch lunch pea rock. T.whistle(c,x,y,w,d) for the loose whistle. Props do not auto-attach outside equipped and the specific action helpers.

From sister run each module separately with PYTHONPATH=../pipeline and the workspace memory limit. See assets/cast_*.jpg. The proof sheets use plain backgrounds for contact inspection.

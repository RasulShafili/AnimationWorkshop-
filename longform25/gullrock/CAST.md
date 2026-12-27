# Gull Rock cast and inserts

Import gr_people in each worker before scene setup. gr_things imports it too. From gullrock use PYTHONPATH=../pipeline.
All coordinates are plate pixels, angles in radians, t in local seconds. Use actor scale for s.

```python
import gr_people as G, gr_things as T
r = G.K.draw(c, 'ARTHUR', 810, 960, G.pose('ARTHUR', t, 1, 'holding'), t, 1)
T.scarf_wear(c, r, 2)
```

## Names and continuity

cast_line.jpg shows G.PEOPLE at common scale. cast_0 through cast_4 have five rows each except the last.
Columns are neutral, laugh, worried, holding, soft smile and cry. G.face also accepts holding tears back and crying.
Use G.pose(who,t=0,d=1,emo='neutral',version=None,move='idle',state='dry') or update an existing pose with
G.wardrobe(who,version,state) and G.face(emo,t). Set face_yaw before acting. Mood inserts yield to live speech.

- BEN, ARTHUR, WARDEN, TINA, FINCH
- BORIS, BOY, ELSIE, ROSIE, OMAR
- MOM, JUDGE, BAKER, GUARD1, GUARD2
- GUARD3, GUARD4, TRAM1, TRAM2
- TRAM3, TRAM4

G.GUARDS are the bread guard, tall guard, moustache and young woman in that order.
G.LINE has 212 stable entries. Indices 0–3 are Arthur, Tina, Finch, Boris. 4–210 are G.CROWD (GR001–GR207).
211 is Ben. Hide 211 for the first gap and 2 for the second. cast_crowd.jpg shows the first twenty extras.
The hall owns placement and distant rows. Keep those indices fixed when substituting foreground actors.

- state is dry, morning (Ben's shoes and cuffs), wet or muddy. Choose per shot. No general rain before c09.
- version coat for Rosie at breakfast and Elsie from c09_n2. rain for Omar in c10–12.
- gown for Holt in c08 and Mom or Judge in c11. haul for Finch in c05_n6. pillowcase for Ben in c07_n10.
- Use T.scarf_wear after drawing Arthur from c04_n12 until he takes it off. Skip when the set already draws it.
- T.carry(c,who,kind,x,floor,t=0,d=1,scale=1,p=None,version=None,state='dry',**opts) draws one standing actor and one prop.
  Returns rig with prop at hand. Supply wardrobe in p if passing a pose. Use page for Boris and pan for Rosie.
  Carrying photo or clicker hides the corresponding costume prop. Use p['_held'] for custom reaches.
- T.tina_kevin(c,x,floor,t=0,d=1,scale=1,state='muddy',emo='neutral') draws both once, with the cat behind the arm.

## Recurring inserts

Pass c first. Large hands are cropped inserts with their own sleeves. Keep their wrist ends beyond frame.
- scarf_line(c,x0,y0,x1,y1,sag=30,tension=0,s=1) returns centre samples. 1 is taut. Width 43s.
  scarf_pile(c,x,y,amount=1,s=1) grows upwards from its bottom fold. buried_omar(c,x,y,s=1) includes pile and glasses.
  scarf_wear(c,rig,turns=2) anchors at the head. Keep the fringe clear of hands in tight shots.
- click_hand(c,x,y,n=212,press=0,s=1) centres the digits. clicker or CLICKER has the same arguments without hand.
  Pulse press 0 to 1 to 0. Set n from speech. Use 211 on Sunday and include 213 on Thursday.
- board or BOARD(c,x=0,y=0,rows=None,arthur=9,s=1,wipe=0) has a 1080 × 535 frame from top left.
  The hall uses (655,68). Use one board layer. Arthur's digit is near (975,80) locally.
  Pass integer 9, 4, 3, 365, 'blank' or float 0.0 to 1.0 to erase 3. wipe clears everything vertically.
  rows overrides the 211 (name, days) pairs below Arthur. Default names replace two duplicates in the hall draft.
  Move wipe_hand(c,x,y,s=1) across the number. sponge or SPONGE(c,x,y,s=1) is loose.
- bars(c,x,y,bend=0,s=1,h=140,gap=30) draws the middle two bars and both hands. Draw only outer bars on the set.
  Use bend 0 to 1 for opening and reverse for closing. h is half height in local units.
- butter_hand(c,x,y,u=1,s=1) includes plate, toast, knife and Rosie's hand. Reuse framing in c06 and c13.
- hold_hand(c,x,y,kind='cup',s=1,skin=T.BEN,cuff='2879dc') takes cup, oil or scarf. Match both colours to the actor.
- hinge_hand(c,x,y,lift=0,s=1) draws the hinge, door edge and hand. lift 0 to 1 frees the pin.

## Animals and loose props

- kevin(c,x,y,mode='sit',s=1,t=0,d=1,wet=False,muddy=False) takes sit, asleep (includes salmon), bite, arm or wet.
  Anchor at floor except arm, centred. gull(c,x,y,mode='stand',s=1,t=0,d=1) takes stand, eat with bread, or fly centred.
  Maximum peck at t = pi/7. Flight and tail use seconds.
- prop(c,kind,x,y,s=1,angle=0,**opts) uses a centre anchor except the pan grip and closed suitcase handle.
  Use photo, page (reply=True), letters (count=61), letter (name='ELSIE' or view='back', open=1), suitcase
  (opened=True, packed=False after unloading), socks, pan, jam, horse, lamp (lit=False when out, t for flicker),
  bread, keys, tuba, watch, wallet, sandwich (bite 0–1), sponge, bucket, door, oil, cup, toast (butter 0–1), clicker.
  Finch has 19 watches, 4 wallets and one tuba. Door is a flat insert. Sets own perspective and raft motion.

See assets/cast_special, cast_hands, cast_board, cast_animals, cast_things, cast_carry and cast_return JPGs.

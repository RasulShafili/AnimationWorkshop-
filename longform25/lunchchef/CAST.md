# Lunchchef cast and inserts

Import lc_people before scene setup in every worker. lc_things also imports it.
Use PYTHONPATH=../pipeline from the film directory. The hooks extend la_cast in this process only.

```python
import lc_people as C, lc_things as T
r = T.carry(c,'BEN','spoon',640,860,t,version='kitchen')
r2 = T.taste(c,'OMAR',1200,860,'sleepy',t,-1,kind='pancakes')
```

Both calls paint the actor once and return a rig. Pass local seconds and plate coordinates.
Use the set scale for scale. Place these painters in the actor layer before foreground furniture.

## Roster in cast_line.jpg order

- BEN OMAR ROSIE GRUBB CRUMB
- VANCE NIA DEX GRANDMA GUS
- BELL HEADMASTER MATH NEIGHBOR1 NEIGHBOR2
- POLICEMAN WALTER FRANK NEWBOY

cast_0 through cast_3 show those rows. An extra kitchen Ben ends the lineup. Columns are neutral, laugh, cry, hurt, numb, surprise.
The _more sheets show sob, holding, proud, furious, shouting. 'holding tears back' also works. Use frontal or three-quarter views.
Crumb reacts with his eyes. Frank appears in photos only. NEIGHBOR1 takes shears, NEIGHBOR2 a rake.
C.CROWD has 48 fixed extras. Grubb wears her net by default. Vance has her headset. The policeman has his bag.

Use C.pose(who,t,d,emo,version,move) or update your existing pose with C.wardrobe(who,version)
and C.face(emo,t). Draw with C.K.draw(c,who,x,floor,p,t,scale) so NUMB gets the live clock.
Use 'numb' in c06–07 for half lids, a flat mouth and a slow blink every 4.6 seconds.
'hurt' means a hurt smile. Ben's first tears are c09_n6. For Cool use look=(0,1).
Versions are 'kitchen' for Ben, 'disguise' for Grubb, 'wedding' for Bell or Gus, 'winter' for the three leads.
Use the default for others. Keep Grubb in disguise for the stadium reveal.

## Props

T.prop(c,kind,x,y,s=1,label='',printing=0,angle=0,opened=False,contents=None).
Anchor at centre, shaft grip or luggage handle. Angles in radians.
T.carry(c,who,kind,x,floor,t,d,scale,p=None,version=None,**opts) accepts the same label and state options.
With p supplied put wardrobe in p. Use standing poses. The resulting rig stores the anchor in r['prop'].
Two hands use A.Hold, one hand uses A.touch. Keep the prop in a matching direction on cuts.

- maker takes label and printing from 0 to 1. T.tape(c,x,y,label,w) prints a loose strip.
- box accepts any label. Use opened=True with contents='cheese' or 'bad' for the open insert.
  Use "FOR WHEN YOU CAN'T SAY IT" then "I MISS YOU, STUPID" after the turn. Allow close shots for reading.
- spoon, hairnet, mop, tray, ring, folder, cups, suitcase, phone, camera, mic, oar, headset, shears, rake, music, bag, cup.
  Phone label is GRANDMA, OMAR or VICKY VANCE. The two cups look identical. Use cup separately for each on the table.
  Tray takes contents. Use suitcase twice for the hall. Use music for Bell. Pass the spoon Grubb → Ben → Grubb.
  Use a separate ring insert for the bench. Keep it in Gus's bag until c11_n6.

## Food and signature

T.food(c,kind,x,y,s=1,bitten=False,plate=True) uses a table contact point. T.dish(c,kind,x,y,feeling,t,s=1,bitten=False)
adds steam. Use T.steam(c,x,y,feeling,amount,t,scale=1,side=0) for a custom source. Amount runs 0 to 1.
Use side=1 or -1 at a collar. Ordinary food has thin white steam. Nothing is cold.

Food order in cast_food.jpg, intact beside bitten, two dishes per row

    beans pancakes wasp toast porridge pasta rice_pudding pie
    custard mash soup cold_soup cake slice cheese bad

Steam order in cast_steam.jpg

    joy sleepy wasp annoyed calm brave
    missing love sad ordinary nothing

T.taste(c,who,x,floor,feeling,t,d=1,scale=1,kind='soup',seat=None,version=None,before='neutral',after=None).
Bite at .55, close by .68, chew twice to 1.12, freeze until 1.52. Collar breath 1.52–3.03, reaction at 1.93.
Supply seat=(seat_x,seat_top_y) only over a real chair or bench with a table for the resting hand.
Paint the dish separately and set bitten at .55. The helper supplies the raised utensil or food.
Use after='numb' for an empty reaction or after='hurt' for a deliberate choice.
Cake, slice and cold_soup force nothing. Grubb has no magic reaction. Pass 'ordinary' for Omar's bad sandwich.

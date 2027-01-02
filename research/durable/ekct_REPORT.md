# Enemy King people handoff
Ready in longform25/enemyking/ek_people.py and CAST.md. Progress is in research/durable/ekct.md.
12 named rigs, WHITE and RED with 30 people each, CITY, K.CAST heights and speech_rigs.
24 review JPGs in assets/cast_*.jpg. Start with lineup, scale, shoes, contact, rufus_l and ben_r.
The largest sheet is 1584 px wide. Every JPG is below 300 KB.

```python
from ek_people import person, WHITE, RED, MAIN
r = person(c,'RUFUS',830,910,t,-1,1,'backwards',coat=True,crown=True)
b = person(c,'BEN',510,910,t,1,1,'idle',helmet=.3,lace='open')
```

I used the shared lib_anime rig and round hands, plus film-local costume and footwear hooks.
Ben starts bareheaded with an open right lace. Use helmet=0 to wear it, 1 to cover his eyes.
Rufus starts crowned and coated. coat=False shows a representative winding of knots, not a count of 572.
Bo carries food in idle and the adviser holds a scroll. props=False disables these.
Travel, the flying cord, the loose helmet insert, the food cart and scenery belong to the shot or prop helper.
Use the returned hands, ankles and arms to stage contact. See contacts() for the review examples.

## Checks
Ran PYTHONPATH=../pipeline python3 ek_people.py under ulimit -v 1500000.
Ran check(PEOPLE) with M.rig_issues for 72 people x 27 moves x both directions, 3888 clean samples.
Ran nine motion phases on nine moves for all 12 leads both ways, 1944 clean samples.
Also checked ek_kit import, back/side/three views and scalar arm angles.
Looked at both facings of the requested poses and the cast and contact sheets.
The extra crowd combinations were checked numerically. I did not inspect every frame of every combination.
Ran longform25/pipeline/fk longform25/enemyking qa --pending --stride 1 and sheet.
QA exited 0 with an empty pending list. The first film sheet showed missing frames. No rendered shots to verify.

## Lead follow-up
Separate mock-frame tests of the actual ek_kit overrides found RUBBER_ARM in SHOE at tie=.5
for Rufus, Ben and Mum and in side CHAIN for Rufus, Ruby, Baker and Teacher at crawl=0.
The kit supplies explicit targets beyond the standalone rig's reach. I preserved them and left ek_kit.py untouched.
For SHOE see the tested pose in contacts() at .416 H behind the shoe. For CHAIN use flat and align
the next grip to the last ankles. Recheck shot contacts, differing scales, crowd blocking and audio timing in production.

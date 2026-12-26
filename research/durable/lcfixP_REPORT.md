# Lunchchef cast handoff

Changed lc_people.py, lc_things.py, CAST.md and assets/cast_*.jpg in longform25/lunchchef.
Progress is in research/durable/lcfixP.md. Existing signatures retained.

## Use
```python
import lc_people as C, lc_things as T
p = C.pose('NIA', t, 1, 'holding tears back')
r = T.taste(c, 'DEX', 640, 860, 'joy', t, kind='soup')
```

Use local seconds. Bite .55, closed .68, two chews to 1.12, freeze through 1.52.
Allow 1.93 seconds for the reaction and 3.03 for the full breath. Previously the face switched at 1.30.
Check short cuts against the new timing. Grubb and cold dishes have no magic.

## Steam comparison
Before, pointed ribbons
![Before](../../longform25/lunchchef/assets/cast_steam_before.jpg)
After, feathered drifting strands with only WASP jagged
![After](../../longform25/lunchchef/assets/cast_steam.jpg)

## Checks
Ran single-process Python Cairo and Pillow renders with PYTHONPATH=../pipeline.
Reviewed 19 people across 11 expressions, lineup, grips, standing and seated bites, steam, inserts and food.
Dex and Grandma now have light skin and red-blond and white hair respectively.
Crumb keeps a straight mouth per BIBLE. Use frontal or three-quarter close-ups for the full expressions.
Checked head and hand positions at 1.13 and 1.51 for 76 combinations of person, direction and seating.
Verified cast JPGs at most 1600 px wide and under 4 MB each.
Ran fk longform25/lunchchef qa --pending --stride 1. Empty queue, exit 0, no shot coverage.
Ran fk longform25/lunchchef sheet. Retry produced 56 pages. First page showed missing frames.
No rendered film frames available to check shot timing, set contact or final playback.

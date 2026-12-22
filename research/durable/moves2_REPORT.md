# moves2 handoff

Ready in longform25/lib_anime, including the earlier helper's work.
- la_moves_extra.py registers 44 moves and 13 pairs. la_fx_extra.py registers 25 effects and 70 objects.
- README_EXTRA.md contains recipes. la_extra_index.json lists the registered entries and parameters.
- test_la_extra.py builds the index, checks the maps and draws sheets/extra_*.jpg (24 files).
- See longform25/{lastplace,nolook,drawn,healer}/library_map.md for exact names.
- Checklist and decisions live in research/durable/moves2.md.

## Use inside a shot
```python
from filmkit.lib import K, M, A, SL, FX, OB
import la_moves_extra as X, la_fx_extra as XF
M.draw(c, "jog_talk", "BEN", 320, 380, .4, 1, .8)
```

Search M.find("jog"), FX.find("heal"), OB.find("umbrella"). Import extras once after filmkit.lib.
Try A.pair with bed_ride, push_wheelchair, hold_ladder, fly_hands, baton_pass or carry_under.
Use X.push_rolling for trolley, laundry_cart and hospital_bed. Use X.hand_chain and FX.heal_run together.
For stopped shots cache X.FrozenCrowd. For living drawings see XF.peel and X.ink_draw.

## Verified
- From longform25/lib_anime with FK_WORKERS=2 and ulimit -v 1500000, python3 test_la_extra.py all exited 0 in 11.4 s.
- Both facings sampled for registered moves, pairs and object grips. Default motion continuity sampled frame by frame.
- 23 effects checked by the FX harness. stop_grade and stop_wave checked in misc.
- Also tested chain contact, bike grips, cart handles, deterministic crowd, peel end and README examples via filmkit.lib.
- Ran python3 test_la_extra.py sheet with individual groups and inspected all 24 JPGs including inherited sheets.
- All JPGs at most 1600 px wide and below 4 MB. I adjusted overview framing and corrected contact and FX issues.
- Map lookup found zero unresolved names. 265 rows ready, 19 nearest only, 20 build in the film.

## Limits and missing work
- Map status checks name availability. Shot counts are estimates. Grouped needs can still require assembly.
- Custom sets include glass arena, festival tower, harbour, riverbank and hospital exteriors.
- Baby rig, festival peg, clay table, paper roll and blanket still need film work. Sofa needs yellow upholstery.
- Bed ride covers seated Ben. Standing passengers, top-down flight, tram and worn inserts still need shot staging.
- Check extreme height differences, stepped chains, moving contacts and tilted masks in the actual camera.
- The harness retains X.WAIVE exceptions for hang_rope reach and mask_on / lift_off elbows.
- No film shots changed or rendered. Film-level fk qa --pending --stride 1 and fk sheet remain unverified.

# Last Place sets handoff
Ready for shot authors. Scope follows the 12:55 lead split in lastsets.md.
The Sets section of longform25/lastplace/NOTES.md maps 188 shots to 16 places and gives controls.
Import lp_sets first. It registers the hero sets plus lp_places by the other helper.

Example with a plate-space Cairo context c and shot seconds t (keep scene between frames)
```python
import lp_sets, lp_world as LP, la_moves as M
scene, q = LP.Scene("arena:stop+high+withhole"), LP.at("arena+high", "grass")
scene.draw(c, t, movers=[(q["floor"], lambda g: M.draw(g, "jog", "BEN", t=t, d=1, **q))])
```

Files in lastplace
- Existing lp_sets_track.py and assets/sheet_track.jpg were completed before continuation.
- lp_world.py, lp_crowd.py, lp_sets.py, lp_sets_arena.py, lp_sets_gate.py, lp_sheets.py, lp_sets_test.py.
- assets/sheet_{arena,arena_gate,arena_stand,sickroom,cafeteria,classroom}.jpg, NOTES.md (Sets only).
- research/durable/lastsets.md and this report track the handoff.

Commands in lastplace under ulimit -v 1500000 and FK_WORKERS=2, one Python at a time
- python3 lp_sets.py check passed for 19 registered layouts, including the other helper's places.
- python3 lp_sets_test.py passed 29 storyboard keys, 200 seats in both bowl views, clock,
  stationary crowd pixels with dust off, colour changes through snaps and hospital plate size.
- python3 lp_sheets.py arena, arena_stand, arena_gate, sickroom, cafeteria, classroom (separate or grouped).
  Reviewed all six sheets at full size. Rechecked arena, concourse and exterior after corrections.
  Single cells via python3 lp_sheets.py arena:1 arena_stand:3 go to /tmp/lps.
- Recounted storyboard rows with grep, cut, sort and uniq. No film text, voice or shot changes.

Limits
- Other ten new places belong to lpplaces. Checked registration and marks here, not their artwork.
- No shot renders, fk qa or fk sheet in this sets-only job. Actual cuts, moving hand contacts,
  camera crops and seat occupancy across rescues still require chapter QA.
- The exterior is an optional angle. Interior glass progress and board values are shot inputs.
- The 200 places are selectable rescue marks. The baked background crowd is illustrative.
  For exact removals hide block and draw CR.Seated with fill=1. Grass defaults show a subset.
- Import lp_sets before LP.bake or LP.Scene. No changes to filmkit or the film's sets.py.

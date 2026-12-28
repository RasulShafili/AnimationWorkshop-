# siplB delivery
Ready in longform25/sister — si_placesB.py, si_placesB_test.py, PLACES_B.md and assets/placesB_{garden,harbour,home,museum,tunnel,fair}.jpg.
Shared coordinates in research/durable/si_GAP.md. Checklist in research/durable/siplB.md.
Import before stage resolution. Example for a scene with stage si_tunnel:red+smoke
```py
import si_placesB as B
s.on("BEN", at="hero")
B.live(s, smoke=1)
```
Use B.camera(s.stage, "wide") plus shot drift. PLACES_B.md covers views, marks, controls and depth.
Garden and tower match at x640 and 1680, y855. The cushion is lower. Use rise=-285 with miss=True and squash=0.
Ran SL.find, SL.check, camera and floor checks, and direct garden/tower camera equality.
Ran ulimit -v 1500000 then FK_WORKERS=2 OPENBLAS_NUM_THREADS=1 PYTHONPATH=../pipeline python3 si_placesB_test.py NAME per location.
Inspected all six two-person JPGs, 22 panels. Fixed garden tangents, water glints, peas, hall window, fossil joints, arrow and booth edges.
Low views use group A's crop convention, no second perspective. Seats only at furniture. Deck marks are for standing.
Depends on sister/si_town.py and shared sets_home. No frozen-film imports.
No chapter edits or registration in sets.py. Lead must import the module before resolving stages and queue live in shots.
Not verified in chapter motion QA or a film render. Jump landing, moving cast contacts, passenger boarding and camera moves remain shot checks.

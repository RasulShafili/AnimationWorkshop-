# wplA handoff
Ready in longform25/wrongkid. wk_placesA.py registers wk_rink, wk_rinkout and wk_street through sets.py. PLACES_A.md has the index and line-specific controls.
Three-line example inside a Filmkit scene, with the stage selected before baking
    import wk_placesA as P
    key = 'wk_rink:night+slide'
    P.live(s, fall=.48)
wk_kit.S already queues live. Pass live=dict(fall=lambda f: f.p) there instead of calling twice.
Review JPGs in assets/placesA_*.jpg
- rink, rinkout, street are two-person set tests. contact, whole and escape are details.
- Checked the held contact at y650 with wk_people Rosie. The rising pose still needs shot-specific animation.
- The 60 m run uses hundred(u). The side escape goes right. The roof drops in eight bays.
Checks run under ulimit -v 1500000 with FK_WORKERS=2, one Python at a time
- PYTHONPATH=../pipeline python3 with film.load, wk_kit import, SL.check, camera and seat lookups, SL.bake and Scene.flush.
- Inspected all three baked sheets and earlier roughs. Corrected bench overlap, stars, sign timing, trusses, lamp clearance and shelter shadow.
- Exercised 246 live samples with matrix restoration assertions. Rechecked the revised slide separately.
Limits
- This is scenery. No final shot choreography, timed contact, full movie, fk shot QA or rendered video verified.
- The boots view uses twelve nearby spectators. The full interior audience, action props and escape poses are shot layers.
- Walk polygons are shared by variants. Observe the bank, hill and bench exceptions in PLACES_A.md. Low is a crop.

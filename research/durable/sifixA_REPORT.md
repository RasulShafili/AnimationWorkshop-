# sifixA handoff
Changed longform25/sister/si_town.py, si_town_test.py, PLACES_A.md.
Refreshed assets/placesA_{steps,town,tower}.jpg and added seven placesA_motion_*.jpg strips.
Progress and report in research/durable/sifixA.md and sifixA_REPORT.md.

Gladys joins the left hillside. The switchbacks reach the bakery entrance.
Use poster, +high with high, +side with poster, or strip on the default hero mark.
Only side uses step0..step23. Going 78, rise 29. 23 contacts apart at .36 s gives 8.28 s.
Use a stair gait with STAIRS coordinates. Scene.walk stays at one height.
For c07_n1 use si_town:sunrise+party with eased line progress u from 0 to 1.

    import si_town as P
    P.live(s, level=0, front_x=550+820*u)
    s.on("BEN", at="safe", d=-1)

wrong is behind the cut on the bakery side. Clear both marks before full lava.
P.front(t,x) can also be queued alone at 21.

Ran from sister with ulimit -v 1500000, FK_WORKERS=2 and PYTHONPATH=../pipeline
python3 si_town_test.py motion
python3 si_town_test.py steps town tower
python3 si_town_test.py steps
All passed. Inspected set sheets and three-frame strips. Fixed shrinking cast and distorted chair.
Strips sample raw artwork and live layers without baked tint or chair. Baked sheets include both.
The poster suggests 312 steps through perspective. It does not draw 312 individual treads.
Side samples show Ben standing at three heights. Full gait, age changes, van, final shot timing
and chapter motion QA remain with shot production. No shots or voices changed.

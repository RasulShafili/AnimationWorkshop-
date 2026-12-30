# Bodyguard fxC
- Done c06_n11_a4. Replaced the nearest 18 silhouettes with two depth-scaled TOWN ranks. Kept 399 walkers plus Toby.
- Done c07_n13_a3. Joined corresponding ice corners along both ends and the front through the roll.
- Done c07_n12_a3. The live school tower reads 11:58 during the rescue. The separate 11:59 close-up is unchanged.
- Done c07_n5_a1. TOWN36 replaces the second green runner. Raised the lights and moved grips outward.
- Done c07_n11_a1. Greta and Brock retract their feet independently of the cracks’ growth.
- Done c07_n13_a3 (maybe). Kept the star’s shaft across the cut and progressively hid it during turnover.
- Done c06_n6_a3. Deepened the cabin snow patch over both stems.
- Done tower defaults. Dawn 5:00, day 10:05, dusk 3:40, night 11:40. Chapter 6 evening including house window 7:30. Chapter 7 from n9 11:58.
- Done shared lantern placement. Light position follows the carrier’s hand and clears their head. Neighbours can overlap in dense rows.

Use in a lake or mill paint function
```python
def rescue_view(f):
    f.live(clock=(11,58),crack=1)
    f.on('BEN',(945,1095),outside=True)
```

Files changed in longform25/bodyguard are bg_placesB.py, shots_c06.py and shots_c07.py.
Conservative rerender list by action, including shared art (some tower views clip the face)
- c01_n6_a1–a3, c03_n4_a2, c03_n5_a2, c03_n10_a2
- c06_n6_a3, c06_n10_a3, c06_n11_a3–a5
- c07_n3_a1, c07_n5_a1–a2, c07_n9_a6, c07_n10_a1–a3, c07_n11_a1–a2
- c07_n12_a1 and a3, c07_t1_a1, c07_b3_a1, c07_n13_a1–a3
- c08_n1_a1, c08_n2_a1
Rebake affected plates. The underwater cuts cover the tower and c06_n10_a2 frames it out.
Inspected serial draft.py JPGs (one-column in-memory adaptation for worker and width caps), camera bounds, and core.render_frame strips for parade, runners, boots, snow and turnover.
Ran longform25/pipeline/fk longform25/bodyguard qa --shots <IDs> --stride 1 --workers 1 --out /tmp/fxCqa...
30 selected shots across batches. No new hits on the corrected shots. Recast both initially flagged lookalikes and passed their rechecks.
Combined sunrise batch flagged 13 CUT_SIDE hits on unselected c08_n1_03. Both selected sunrise shots passed individually. That intervening cut remains unverified.
No full render, audio, or package check. Draft JPGs and QA logs are temporary under /tmp/fxC*. No missing rvC items.

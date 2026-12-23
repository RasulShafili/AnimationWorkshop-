# hvfix2 — Heavier shared drawings
Changed longform25/heavier/hv_kit.py, hv_places.py, KIT.md and PLACES.md.
Created assets/kit_hvfix2_{writing,pages,arm,arm_field}.jpg and assets/places_hvfix2_{windows,hill,shots}.jpg.
Progress and handoff live in research/durable/hvfix2.md and hvfix2_REPORT.md.
No chapter code, timeline, voices or shared engine edited.

Use the usual cut and Frame. Saturday actions choose snow automatically.
```python
with Frame(s, sink=.6) as f:
    f.arm_around("BEN", "OMAR", (1850, 1090), d=-1, amount=1,
                 over={"OMAR": dict(emo="sad"), "BEN": dict(emo="shock")})
```
d=1 puts Ben left. Replace both actor calls together. Use amount 0→1 for reach and 1→0 for release.
Do not also draw the pair. Keep lunch, rope, fans and acting cues in the chapter.
The helper targets standing teens before the injury. I checked both roles and facings.
The existing c04 action has its own pose. No shot automatically calls the new helper.
Candidate cuts after adoption are c04_n4_02 c04_n5_01 c04_n6_01 c04_o1_01.

Rerender list from the registry, including tight crops where the background may be off camera

c01_n3_01 c01_n5_01 c01_n5_02
c02_n1_02 c02_n1_03 c02_n1_04 c02_n1_05 c02_n2_01 c02_n2_02 c02_n2_03 c02_n3_01 c02_n3_02 c02_b1_01 c02_n7_01 c02_n7_02 c02_n7_03
c03_n2_02 c03_n3_02 c03_n13_01 c03_n13_02 c03_n13_03 c03_n14_01 c03_n14_02 c03_n6_01 c03_n6_02 c03_n6_03 c03_n12_01
c04_n2_02 c04_n2_03 c04_n11_01
c05_n4_01 c05_n4_02 c05_n8_01 c05_n8_02 c05_n8_03
c06_n2_01 c06_n2_02 c06_n3_01 c06_n4_01 c06_n5_01 c06_n5_02 c06_n5_03
c07_n18_01
c08_n5_01 c08_n5_02 c08_n5_03 c08_n6_01 c08_n6_02 c08_n6_03 c08_n7_01 c08_m1_01 c08_n8_01 c08_n9_01 c08_n9_02

Winter panes in both rooms. c06 has settled snow, c07 memory stays dry and c08 has clear winter light.
Use hv_hill:day+pavement for c02 and hv_hill:day+withsnow for c06. c03 road unchanged.
Writing at ×2/×5 only in current cuts. Guarded ×20/×50 even with write supplied.
Notebook grip defaults to Omar. The full-size letter has Ben’s grip. Small held pages keep rig hands.
Legacy c05 insert calls for the oval and small extra ×100 fist are suppressed in their callbacks.

Verification
Ran local Python Cairo probes and core.render_frame, then fk . sheet --out /tmp/hvf2 --shots for six cuts.
Inspected all seven JPG sheets. Checked all six room lights and two snow views each.
Use +withsnow or +snow. The engine rejects :snow as a time of day.
Tested c04 in memory at 6755, 6784, 6906 and 6993 with a simplified field action.
Checked the wrist against the far shoulder (0.017 actor heights apart) in all four role/facing combinations.
Confirmed byte-identical hand pixels for ×20 and ×50 with and without a writing cue.
Ran fk . qa --pending --stride 1 --out /tmp/hvf2 using a serial jobs runner to avoid forks.
The QA output stem redirects results only. Filmkit updated the shared out/qa_pending.txt for passed shots.
Exit 1 on 69 pending shots, 5424 frames, seven hits outside the rerender list. No render errors.
c03_b2_01 and c03_n11_02 DEPTH_SCALE for DRIVER vs TOWN3.
c03_n12_03 FROZEN for Ben. c08_n4_01 and c08_n4_03 HANDS_LOW for team members.
No waivers added. Chapter reviewers own these shots.
Separate serial filmkit.qa runs at stride 1 passed all 517 frames of the six sheet shots
c02_n1_05 c03_n2_02 c05_n8_03 c06_n2_01 c06_n5_03 c08_n7_01.
No full film render or complete 54-shot motion pass. Recheck after chapter edits and arm adoption.

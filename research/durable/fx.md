# fx helper — progress (la_fx + la_objects)
## Checklist
- [x] read rules, la_core, la_props index
- [x] A la_fx kit + fire family (fire_ground, fire_column, tornado, fireball)
- [x] B smoke, steam, dust, sparks, explosion, debris
- [x] C water (splash, wave, rain, flood edge), ice, lightning, wind
- [x] D glow, speed lines, impact star, power ring, flying trail, magic cloud
- [x] E confetti, hologram, formulas, money, sound waves
- [x] F test_la_fx.py + sheets fx_* + la_fx_index.json + README_FX.md
- [x] G la_objects hand props
- [x] H la_objects vehicles + big props
- [x] I in-world graphics (board, TV, phone, ticker, calendar, counter)
- [x] J objects sheets + tests + index, final report
## Decisions
- API: fx.<name>(c,x,y,t,size,*,night=0,seed=0). kinds loop / shot / hold; all numbers tested in test_la_fx.py (sheet, index sub-commands)
- fire body = silhouette + climbing side licks + spiral sheets + two crown rows (first try read as a candy cane, second had a flat lid)
- vehicles + phone/book/backpack/cup come from assetlib (owner-approved, not a film): la_objects wraps them
- la_fx done: 50 effects, 0 failures. Next la_objects: every draw returns its grip points in screen px
- la_objects.py written (53 objects, 18 components); next: checks 'obj', sheets objects_*, index
- added ob.hold / ob.hold2 (object in one / both hands of a la_cast rig), checked on carry, phone_text, point, cruise
- vehicle front views: assetlib has none, drawn simple here -> background only
- ALL DONE: 50 effects + 53 objects + 18 screens, test_la_fx.py all = 0 failures. Report: fx_REPORT.md

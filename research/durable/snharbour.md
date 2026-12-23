# snharbour: progress (set "harbour" of longform25/sayno)
Checklist (tick at once)
- [x] U1 sn_harbour_core.py: waves (drawn, ink + foam), light table, Harbour painter, play/at/camera/bake
- [x] U2 view wide
- [x] U3 view rock (Omar in the water, water 0..1)
- [x] U4 view boat (Ben seated, rowing, reaching)
- [x] U5 view wall (300 people, 4+ rows, states, boats out, Rosie)
- [x] U6 view fishing afternoon
- [x] U7 test (sheet camera x light, 8-frame strip, numbers) + assets/harbour_*.jpg
- [x] U8 HARBOUR.md, filmkit trial (0 QA hits), REPORT
## Decisions
- One world in metres for all cameras: x along the wall, d = metres from the wall to the sea, h over the rock top. Wall top 2.4 m, rock at d=12.
- Crowd stands on 6 harbour steps behind the railing (rows are visible, reason in the world). 300 = 6 x 50.
- Sea = rows of wave shapes at fixed distances, painted far to near between people and things.
- Files: sn_harbour_town.py (world, light, cameras, backdrops), _sea.py (waves, wall, rock, pole, spray, rain), _crowd.py, sn_harbour.py (import this), _test.py
- Own light table instead of the library's grade: storm must stay night blue and faces readable. Extra light "night" (calm, moon).
- Extra view "end" = Rosie big at the open end of the wall (the book throw and the No! need her face).
- The town's smile = drawn grin + sad open eyes + tears (emo "smile" was too small to read from 12 m).
- Omar holds the pole beside him, so his face stays free. Ben and Omar meet at one point computed from the waves (rescue()).

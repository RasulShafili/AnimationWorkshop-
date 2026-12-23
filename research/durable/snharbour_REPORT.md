# Report snharbour: the harbour of "sayno" (2026-12-23)

## Ready (all in longform25/sayno/)
- One place in metres, 6 cameras (wide, rock, boat, wall, end, fishing) x 5 lights (day, dusk, storm, sunrise = calm morning, night).
- Sea of drawn wave rows (ink, foam, world-locked), tide 0..1 or by name (shoes, knees, belt, chest, chin), waves 0..1, rain, spray, moving clouds.
- Omar at the pole / standing / floating, really in the water; armbands (2 or 1); whistle. Ben in the rowing boat: row, sit, reach, pull.
  `rescue()` places both so that the hands meet on every wave.
- 300 people in 6 rows on harbour steps (40 different ones, repeated): smile_wave, smile_still, shock, run_help with ropes, lifebelts, lamps;
  three rescue boats. Rosie at the end of the wall: book, throw, shout, fight. Fishing afternoon: rods, floats, gulls, sails, lighthouse.
- Files: sn_harbour.py (import this), sn_harbour_town/_sea/_crowd.py, sn_harbour_test.py, HARBOUR.md, assets/harbour_{sheet,story,crowd,tide,strip}.jpg.

## Use
```python
import sn_harbour as HB                                             # sets.py bake: if HB.is_harbour(stage): return HB.bake(stage)
("c01_n1", [beat("sn_harbour_rock:storm", "omar", "c01_rock")], [])
def c01_rock(s): HB.play(s, water="chest", things=[HB.omar(s, "pole", blow=True)])
```

## Checked
- `sn_harbour_test.py numbers`: all ok. 40 neighbouring frames in 3 scenes change evenly (largest / median 1.18), same second = same pixels,
  hands of the rescue at most 3 cm apart (24 samples over 6 s), 0.13-0.23 s per 1920 frame.
- Water stays under Omar's mouth at the pole for 60 s at "chin", also with wave 1.0 (closest 2 cm; at the default .85: 4 cm).
- Real filmkit in a throwaway film: 5 shots rendered; Motion QA ended with 0 hits: the hand shot at stride 1, eight other shots at stride 5.
- I looked at all five sheets, the filmkit sheet and one full-size frame.

## Not verified
- No shot of the real film uses it yet; sayno/sets.py was not mine: the lead adds the two lines above.
- Motion QA did NOT run on: throw + flying_book, the run_help crowd (its people are pictures, QA cannot see them), night light, fisher bite,
  boat sit / empty / dir=-1. Boat sit, empty, dir=-1 and bite were not looked at either.
- Voice-driven mouths on Omar, Ben and Rosie go through filmkit's own function, but no dialogue shot was rendered.
- After the last edits (finer wave points, wall floor, Rosie's breathing) QA and sheets ran again, but no new video was rendered and watched.

## Weak or missing
- pull at "chin": the jacket is under water, so Ben's hands end beside Omar's ear, not on the jacket. Better with water="chest", or a close shot.
- Ropes of run_help end in the water near the wall; nobody pulls one in. The three boats stop before the rock.
- "NO. 7" on the boat is partly hidden by Ben's arm when he reaches. The No Book here is small and closed: close shots need the kit's book.
- People of `s.on(...)` get no water and no night light in this set; use the functions of HARBOUR.md.
- The first use of a camera + light bakes its backdrop into lib_anime/cache (a few seconds, not in git).

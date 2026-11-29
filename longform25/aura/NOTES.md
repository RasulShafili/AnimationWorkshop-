# What If You Had Unlimited Aura? — reference style (Infinite-IQ look), started 2026-11-29

## Files
- `lines.py` script (77 lines, ~1,470 words) · `vo/jobs.json` Chatterbox jobs · `vo/refs` voices (narrator, max=tyler, jay, kai=host, mom, lily=lila, principal=dad)
- `rlib.py` style library: characters (black round heads, white eyes, warm rim crescent, capsule torso, stick limbs), poses
  (walk/run cycles from distance, sit/kneel/floor, rot for faint/lie/backflip, `*_to` IK hand targets), aura FX, panels,
  tags, big words, callouts, captions (Montserrat XB, ∞/✓ fall back to DejaVu), set baking (blur + desaturate), camera clamp.
- `sets.py` 12 sets at 2400×1350 world px (FLOOR 1080): kitchen, hallway, gym (crowd painted), bedroom (+night), bathroom,
  street, school_gate, classroom, cafeteria, stage, field. `props.py` sharp props + phone/TV inserts + mini_scene.
- `core.py` shot engine (shots start at a word; captions 2–4 words with one lime keyword; lip-sync from env.json);
  `shlib.py` helpers (`S(line, word)`, `tw_`, `lt`, `crowd_row`, `name_card`, `lying_head_right`); `sh_a/b/c.py` 118 shots.
- `show.py list|stills|render`, `strips.py` motion strips, `timeline.py [fake]`, `audio.py` (beds from each shot's set).

## Lessons
- Cast-scaled furniture for this body: legs are only .375 h, so seat/mattress top = .2 h above the floor line (bed at 1000 world
  px), tables .34–.42 h. The first bed (mattress .6 h) made sitting impossible — Max floated in front of it.
- Lying in bed: rotate the body +90° at the feet, tilt the head back to upright, quilt drawn sharp over the body; aura glow
  separate (the standing aura FX points the wrong way when rotated).
- Camera must be clamped to the set (black bar at the hallway edge in the first stills).
- Hands on objects: use IK targets (`ra_to=(x, y)`) — fixed angles left the toothbrush at the chest and the book floating.
- Students "moving aside" must take real steps (walk_pose while they move), never slide.
- Python 3.14 multiprocessing starts workers fresh (forkserver): register shots inside the worker (`_job` calls load_shots).
- `show.py render A B` takes SECONDS; passing 9999 rendered 300k frames — use `show.py render force` for a full redo.
- IK picks the lower elbow (natural arms); the first version chose the outward one and Max stood like a T.
- Counters must hit their spoken number on the word (Kai's counter crosses zero exactly on "zero").
- BUG found 2026-11-29 (v3 QA): "worried/sad" brows had the OUTER end raised (= angry) and "angry" had the inner end raised (= worried);
  mom looked furious while asking "are you happy?". Fixed in rlib._face — check brows on a face sheet after any face change.
- Hook: never hold a dark logo for the whole first line; show the hero + the power within ~1 s.
- Max's 'sigma' look (owner reference: chad line-art) = rlib CHAD_POLY head morph + pompadour + thick neck + V torso; level = AURA(t).

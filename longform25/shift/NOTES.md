# shift — "What If You Could Shapeshift Into Anything?"
Started 2026-12-05 from the stats engine (newfilm.sh). Topic: 2026-12-05 outlier scan ("Shapeshift Into Anything" 464k/9 days, 2.5k subs).
Owner picked it and asked: hands/arms/body move EVERY second, the first 30 s must grab the viewer.
Script v2 (villain Crane, fake-Finn twist, duel, fire vs rain) in lines.py, awaiting owner approval. Voice refs copied (narrator, max=FINN, zia=MAYA, mom, lily kid, brock=TANK, kai old=KEEPER, doctor=CRANE, news).
Owner: "script good, start" (v2). Owner mid-build: "no errors in transformations and animals".
Built: beasts.py (25+ shapes, quad() generic animal, morph()), kit.py (cast, city bus, helpers), zsets.py (hill_city, reptile_house), sh_a.py c01 (21 shots).
QA for animals/morphs: strips2.py (8 frames at 960 px) on every morph/animal shot. Lessons: animals on a slope must be rotated to the slope;
the elephant is drawn AFTER the bus at impact (raised trunk visible); story logic check — the cheetah must overtake the bus from behind.
timeline.py hybrid = real voice lengths where vo16 exists (preview while Chatterbox runs). Preview: ~/Desktop/YouTube_uzun_videolar/shift/ONIZLEME_ilk_56san.mp4
2026-12-06: voices done (86 lines, 10:15). Fixed: c02_n3 first word clipped (pipeline start_silence 0.05→0.15, all re-posted), c14_lily4 replaced by alt r1.
Built sh_b (c02–c05, 51 shots), sh_c (c06–c09, 47), sh_d (c10–c14, 50); new sets in zsets: gym_class, sea_day, harbor, factory_in, old_town, crane_lab,
forest_edge/forest/forest_fire, camp_lake (beach band 950+). Props in kit: glass_box, bathtub, cage, drain, police_car, apartment_fire+family_window (clipped),
truck_ladder, cruise_ship, rocks, cctv, vault_door, tree_trunk, cardboard_drawing, tent, steam, rain_band, air_box, snake_wrap, kangaroo_legs, monkey_arm, big_fist.
QA fixes worth remembering: chameleon placed on r["hands"], sleeping cat eye="shut", landed eagle tuck=1, kid on Tank's shoulders drawn behind his head,
sign held ABOVE heads, Mimic's box on the floor (desk is taken by the monitor), the reptile house's baked 5th tank relabelled GECKO (the sharp glass box is Mimic's).
Audio: cues for c02–c14 in audio.py, -14.4 LUFS. Teasers: bus / fire / fake (vo/cta). Thumbs A (ANYTHING?!) / B (BUS vs ME) + gemini_thumb_prompt.txt.

# snkit progress (kit for longform25/sayno)
- [x] 1 cast.py: people per chapter, state(), continuity data
- [x] 2 sn_kit.py: faces (kit_faces.jpg looked at), Frame, cut, frame, dialogue written; Frame still to be tested in shots
- [x] 3 sets.py: 34 keys bake, no stand-ins
- [x] 4 props drawn and looked at (kit_props.jpg, kit_pages.jpg)
- [x] 5 page-turn transition, water people (pole grip, tread, boat), exact repeat c01 = c07
- [x] 6 yes_state(shot) check, motionqa_cfg.py
- [x] 7 KIT.md with ten examples, all render + QA; review sheets
- [x] 8 snkit_REPORT.md
## Log
- Forced smile / TOK: painted as head_overlay (own mouth over the face, in head units) -> no second body, no DOUBLE_DRAW, works with every move.
- Pizza jacket RED (lead's job text) although storyboard says mustard; red is only forbidden in harbour shots. Mia = honey yellow cardigan, own hair.
- Speaker name of Mrs. Bell in lines.py is BAKER; Pike = PIKE.
- Defaults (water, boxes, frame, clothes, armbands, who smiles) come from cast.state(line); a builder writes only what differs.
- sn_extra (4th helper) has better bus/field/cinema than mine: sets.py routes to them, mine deleted; only sn_page is drawn in sets.py.
- One python at a time (job rule) kept; slow checks are split by line id instead (sn_kit.py qa c07_n6 ...), harbour lines cost about 11 s each.
- fisher: view looks out to sea, Ben x=1.05 (left), Omar x=-1.05 (right); defaults do it, rods point outwards.
- Added after reading the storyboard again: insert_tug, insert_phone, insert_shake, kit_bag, street_bin, hairdryer, page_line, tired Mrs. Bell (automatic), ask(caught=).
- open_book rows now match page (410 a dog, 411 ice cream). c02_n2 marks moved inside the hallway floor.
- Final: 38 storyboard keys bake, ten examples render, motion QA of the ten: 0 hits.

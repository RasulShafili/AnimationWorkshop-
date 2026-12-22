# moves2 — progress (moves, pair actions, objects, effects missing for lastplace / nolook / drawn / healer)
Unit = code + test both facings + sheet looked at. Most used first.
## Checklist
- [x] read library API, storyboards, registry
- [x] library_map.md x4 written; status column = `test_la_extra.py maps`
- [x] U1 jog family + frozen world (jog_*, frozen, FrozenCrowd, chair_pose, after_images; stop_grade, hang_dust/drops, hot_soles)
- [x] U2 hand chain + healing glow (hand_chain, heal_hand, heal_shin, yawn; heal_pulse/run/done, light_line)
- [x] U3 ink look (inked, peel, tear, banana_hands, omar_two)
- [x] U4 flight without cape (glide, lift_off, drop, face_down, fly_hands, fly_carry, air_catch, flap, eyes_shut, crowd states, hang_rope; eyelid, eye_insert, tink, wind_trail)
- [x] U5 relay + carrying (hand_slap, baton_pass, carry_heavy, carry_under, sack_hop, tired_walk, pant, start_block, trip ...)
- [x] U6 glass roof (glass_roof, shard, rain)
- [x] U7 ink creatures (dragon, head, cat, whale, pony, bike, sandwich, knight, bridge, moon)
- [x] U8 healer things (wheelchair, bed, cart, gloves, booth ...) + moves
- [x] U9 nolook / lastplace things (umbrella, mask, balloon, trolley, sign ...)
- [x] U9b drawn (12 unresolved rows found by maps)
- [x] U10 rest
- [x] U11 grouped film-only props, set matches and overview crops
- [x] README_EXTRA.md, la_extra_index.json, moves2_REPORT.md
## Decisions
- Names are fixed in the maps first; code follows the maps. Extra moves/pairs/fx/objects go into M.MOVES, A.PAIRS, fx.REG, ob.REG on import.
- U8 short pushers get adjustable handles. Smoothed light_beam and extended cast_pop fade. Both hospital sheets reviewed.
- [x] U9a lastplace 11 objects tested, raceprops sheet reviewed.
- Festival sheet reviewed. Use XF.phone_lights directly for audience blackout.
- [x] U9b studio and drawn_moves reviewed. Bike grips now follow pitch and wheel clearance. Short brush handle clears face.
- Reviewed 22 JPGs including overview crops. 256 ready rows, 33 nearest or custom sets. Added bike contact checks and fail-on-missing maps.
- [x] U12 unlisted storyboard inserts and wearable props
- [x] U13 rolling props and bed passenger contact
- Final all exit 0. 24 sheets reviewed. README examples passed via filmkit. 265 ready, 19 nearest, 20 film builds. See moves2_REPORT.md.

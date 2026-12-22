# Library map — Fly Only When Nobody Watches
needed thing -> exact name in the shared library. The status column is written by `python3 longform25/lib_anime/test_la_extra.py maps`
(it looks every name up in the live registries). Prefix: `M:` la_moves.draw, `A:` la_acting.pair, `fx:` la_fx, `ob:` la_objects, `K:` outfit or
wear of la_cast, `set:` sets_lib key, `X:` function of la_moves_extra, `XF:` function of la_fx_extra. Moves, pairs, effects and objects of the
extra modules are found under the normal prefixes after `import la_moves_extra, la_fx_extra`. `-` = build in the film.

## Sets
| needed | shots | library name | status |
|---|---|---|---|
| festival, lawn | ~40 | - | build in the film |
| tower_air | 16 | - | build in the film |
| roofs | 9 | `set:rooftop` nearest (standing on it) | nearest only |
| school_roof | 4 | `set:rooftop+empty` | ready |
| corridor | 14 | `set:hallway` | ready |
| cafeteria | 3 | `set:cafeteria` | ready |
| class2 | 5 | `set:classroom` | ready |
| garden | 11 | `set:front_yard:night` | ready |
| street | 16 | `set:city_street` | ready |
| alder | 9 | `set:house_street:night` | ready |
| hall | 16 | `set:assembly_hall` and `set:assembly_hall+stage` | ready |
| rosie_room | 6 | `set:kids_room` or `set:bedroom` | ready |
| ben_room | 4 | `set:bedroom:night` | ready |
| bus inside | 3 | - | build in the film |
| max_room | 7 | `set:kids_room` nearest | nearest only |

## Moves
| needed | shots | library name | status |
|---|---|---|---|
| lift-off from the ground | 6 | `M:lift_off` | ready |
| glide, no cape, like the wind | 10 | `M:glide` | ready |
| fly up fast | 4 | `M:fly_up` | ready |
| dive / come from the side | 2 | `M:dive` | ready |
| hover, legs loose | 4 | `M:hover` | ready |
| tink: straight drop | 9 | `M:drop` | ready |
| face down in the grass / cake | 4 | `M:face_down` | ready |
| lie on a cloud | 1 | `M:lie_back` + `ob:cloud` | ready |
| arm flapping, mean | 9 | `M:flap` | ready |
| arm flapping, slow thank-you | 2 | `M:flap_slow` | ready |
| eyes closed, one person | 8 | `M:eyes_shut` | ready |
| cover the eyes with the hands | 2 | `M:hide_eyes` | ready |
| crowd: look up / eyes shut / flap / phones | ~25 | `X:add_states` (look_up, eyes_shut, flap for A.Audience and A.group) | ready |
| hang on a rope with one hand | 6 | `M:hang_rope` | ready |
| put on the mask with one hand | 1 | `M:mask_on` | ready |
| fall, small and calm | 2 | `M:fall_calm` | ready |
| falls away backwards, arms up | 2 | `M:fall_away` | ready |
| sit on the edge of the roof | 2 | `M:sit` | ready |
| microphone | 8 | `M:talk` + `ob:mic` | ready |
| hammer at the aerial | 1 | `M:hammer` | ready |

## Two people
| needed | shots | library name | status |
|---|---|---|---|
| hand-in-hand flight | 5 | `A:fly_hands` | ready |
| carry a child under the arms in the air | 1 | `A:fly_carry` | ready |
| carry a grown-up under the arms in the air | 3 | `A:fly_carry` | ready |
| catch in the air | 1 | `A:air_catch` | ready |
| stand under one umbrella | 2 | `M:walk` + `ob:big_umbrella` | ready |
| hold hands, heels lift | 2 | `A:hold_hands` then `A:fly_hands` | ready |

## Effects
| needed | shots | library name | status |
|---|---|---|---|
| eyelid transition / blink | ~10 | `fx:eyelid` | ready |
| an eye opens (INSERT), somebody small in it | 9 | `fx:eye_insert` | ready |
| tink: the look that drops him | 9 | `fx:tink` | ready |
| leaves and paper turn after him | 8 | `fx:wind_trail` | ready |
| sheet music / paper up | 2 | `fx:paper_burst` | ready |
| rain | 4 | `fx:rain` | ready |
| phones go dark in a wave | 1 | `XF:phone_lights` | ready |
| splat, leaves, thud | 4 | `fx:splash` `fx:dust` | ready |
| wind | 5 | `fx:wind` | ready |

## Things
| needed | shots | library name | status |
|---|---|---|---|
| sleep mask front / back | 12 | `ob:sleep_mask` | ready |
| mask worn | 6 | `X:wear_mask` | ready |
| umbrellas in 4 sizes, FWUMP | 8 | `ob:big_umbrella` | ready |
| hot-air balloon, torn | 10 | `ob:hot_air_balloon` | ready |
| rope with threads | 6 | `ob:rope` | ready |
| biscuit plate FOR THE WIND | 5 | `ob:plate` | ready |
| small camera eye | 4 | `ob:mini_cam` | ready |
| cat (chimney, masks) | 5 | `ob:cat` | ready |
| ladder | 2 | `ob:ladder` | ready |
| poster, page, phone | 6 | `ob:paper` `ob:phone` | ready |
| crutch | 3 | `ob:crutch` | ready |
| piano, stool, kite, swing | 6 | `ob:piano` `ob:cafe_chair` view=stool `ob:kite` `ob:swing` | ready |
| fire ladder | 1 | `ob:fire_truck` + `ob:ladder` | ready |
| video counter | 2 | `ob:viral` | ready |
| pudding, two spoons | cafeteria | `ob:bowl` view=pudding `ob:spoon` | ready |
| roof aerial and nightcap | alder | `ob:aerial` `ob:nightcap` | ready |
| sheet music, microphone, phone | stage | `fx:paper_burst` `ob:mic` `ob:phone` | ready |
| baby with dummy | festival | `ob:pacifier` nearest, baby rig needed | nearest only |
| festival peg | festival | `ob:rope` nearest, peg in set | nearest only |

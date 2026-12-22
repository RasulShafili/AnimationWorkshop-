# Library map — Fastest Human / Last Place
needed thing -> exact name in the shared library. The status column is written by `python3 longform25/lib_anime/test_la_extra.py maps`
(it looks every name up in the live registries). Prefix: `M:` la_moves.draw, `A:` la_acting.pair, `fx:` la_fx, `ob:` la_objects, `K:` outfit or
wear of la_cast, `set:` sets_lib key, `X:` function of la_moves_extra, `XF:` function of la_fx_extra. Moves, pairs, effects and objects of the
extra modules are found under the normal prefixes after `import la_moves_extra, la_fx_extra`. `-` = build in the film.

## Sets
| needed | shots | library name | status |
|---|---|---|---|
| arena: glass athletics hall | ~45 | `set:stadium` nearest (open air); hero set to build, glass roof = `fx:glass_roof` | nearest only |
| arena_stand | ~25 | `X:FrozenCrowd` in rows on a film plate | ready |
| track | ~30 | `set:stadium_ground` nearest; needs lanes | nearest only |
| street | 7 | `set:city_street` | ready |
| aerial | 3 | - ; the run line = `fx:run_line` | ready |
| square with fountain | 13 | - ; water = `fx:hang_drops` | ready |
| bank | 3 | - | build in the film |
| pool | 2 | - | build in the film |
| tower | 1 | - | build in the film |
| classroom | 1 | `set:classroom+board` | ready |
| hall (stairs, window) | 11 | `set:upstairs_hall` nearest; `set:living_room` for the window | nearest only |
| hill | 11 | `set:house_street` nearest | nearest only |
| cafeteria | 2 | `set:cafeteria` | ready |
| balcony | 2 | - | build in the film |
| warehouse | 3 | - | build in the film |
| sickroom | 9 | `set:hospital_room` | ready |

## Moves
| needed | shots | library name | status |
|---|---|---|---|
| jog on the spot | ~50 | `M:jog` | ready |
| jog + talk / whisper with hands | ~14 | `M:jog_talk` | ready |
| jog + look around, search faces | 8 | `M:jog_look` | ready |
| jog + eat a sandwich | 4 | `M:jog_eat` | ready |
| jog + wave a hand before a face, poke | 4 | `M:jog_reach` | ready |
| jog + tie laces / set down | 4 | `M:jog_low` | ready |
| jog, exhausted | 5 | `M:jog_tired` | ready |
| jog + any other upper body | any | `X:jog_with` | ready |
| sprint, run | many | `M:sprint` `M:run` | ready |
| frozen person, any move | ~60 | `X:frozen` | ready |
| frozen crowd | ~30 | `X:FrozenCrowd` | ready |
| chair pose of people set on the grass | 6 | `X:chair_pose` | ready |
| sack hop | 4 | `M:sack_hop` | ready |
| hands on knees, panting | 4 | `M:pant` | ready |
| tired walk over the line, noodle legs | 3 | `M:tired_walk` | ready |
| crouch in the start block | 3 | `M:start_block` | ready |
| trip and fall forward | 4 | `M:trip` | ready |
| face on the pavement, legs pedalling | 1 | `M:floor_run` | ready |
| on his back, thumb up / shoes smoking | 2 | `M:lie_back` | ready |
| knees fold, arms over the head | 2 | `M:cower` | ready |
| on hands and knees | 2 | `M:crawl` | ready |
| asleep on the stairs | 2 | `M:sleep` for a bed; `M:slide_down` last pose | ready |
| yawn (Rosie) | 2 | `M:yawn` | ready |
| push the trolley | 5 | `X:push_rolling` trolley | ready |
| sit on a seat, legs out | 1 | `M:sofa` | ready |
| sit on the grass | 2 | `M:sit_floor` | ready |
| cheer, clap, laugh crowd | 10 | `M:cheer` `M:clap` `M:laugh` | ready |
| bend, hang things, stack | 2 | `M:pick_up` | ready |

## Two people
| needed | shots | library name | status |
|---|---|---|---|
| carry a grown-up on the back, shoes drag | 4 | `A:carry_heavy` | ready |
| carry under the arms, stiff | 5 | `A:carry_under` | ready |
| relay: slap hands and swap | 5 | `A:hand_slap` | ready |
| baton pass | 3 | `A:baton_pass` | ready |
| Dad carries sleeping Ben | 1 | `A:carry_arms` | ready |
| small Rosie hangs the medal | 1 | `A:hug` | ready |
| two hands, four feet stop | 2 | `A:hold_hands` | ready |
| Dad's hand on the hood | 1 | `A:comfort` | ready |

## Effects
| needed | shots | library name | status |
|---|---|---|---|
| snap to the stopped world and back | ~20 | `XF:stop_grade` `fx:stop_wave` | ready |
| hanging dust | ~15 | `fx:hang_dust` | ready |
| hanging drops | ~12 | `fx:hang_drops` | ready |
| after-images | 10 | `X:after_images` | ready |
| smoking soles | 9 | `fx:hot_soles` | ready |
| glass roof cracks, breaks, hangs, lands | 9 | `fx:glass_roof` | ready |
| a single big shard low overhead | 3 | `fx:glass_shard` | ready |
| glass lands on seats | 1 | `fx:glass_rain` | ready |
| gun smoke | 2 | `fx:smoke_puff` | ready |
| dust, sweat, warehouse smoke | 5 | `fx:dust` `fx:smoke_column` | ready |
| letters fly like birds | 1 | `fx:paper_burst` | ready |
| camera flash finish photo | 1 | `ob:photo` | ready |

## Things
| needed | shots | library name | status |
|---|---|---|---|
| scoreboard 8. BEN 0 m | 4 | `ob:ranking` | ready |
| hall clock 9:00:04 | 1 | `ob:wall_clock` | ready |
| shopping trolley + kit | 9 | `ob:trolley` | ready |
| backpack kit | 3 | `ob:backpack` | ready |
| cardboard medal | 5 | `ob:card_medal` | ready |
| baton | 5 | `ob:baton` | ready |
| sandwich, whole and bitten | 5 | `ob:sandwich` | ready |
| banana | 4 | `ob:banana` | ready |
| hot dog | 3 | `ob:hot_dog` | ready |
| radio | 4 | `ob:radio` | ready |
| yellow road sign + stand | 6 | `ob:road_sign` | ready |
| pram | 2 | `ob:pram` | ready |
| post bike | 2 | `ob:bike` | ready |
| letter, bag | 4 | `ob:letter` | ready |
| shoes with a bow | 4 | `ob:sneakers` | ready |
| fire engine, tram | 3 | `ob:fire_truck` `ob:bus` nearest | nearest only |
| tea cup, ribbons, hurdle, mattress | 5 | `ob:tea_cup` `ob:last_ribbon` `ob:hurdle` `ob:mattress` | ready |
| paper bag disguise | bank | `ob:paper_bag` at eyes | ready |
| headband | race | `ob:headband` at centre or grip | ready |

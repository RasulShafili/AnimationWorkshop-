# Library map — Secretly Healed Everyone
needed thing -> exact name in the shared library. The status column is written by `python3 longform25/lib_anime/test_la_extra.py maps`
(it looks every name up in the live registries). Prefix: `M:` la_moves.draw, `A:` la_acting.pair, `fx:` la_fx, `ob:` la_objects, `K:` outfit or
wear of la_cast, `set:` sets_lib key, `X:` function of la_moves_extra, `XF:` function of la_fx_extra. Moves, pairs, effects and objects of the
extra modules are found under the normal prefixes after `import la_moves_extra, la_fx_extra`. `-` = build in the film.

## Sets
| needed | shots | library name | status |
|---|---|---|---|
| riverbank | ~35 | - | build in the film |
| valley | 8 | - | build in the film |
| hospital_out | 19 | - | build in the film |
| corridor | 19 | `set:hallway` nearest | nearest only |
| ward | 25 | `set:hospital_room` nearest | nearest only |
| sickroom | 14 | `set:hospital_room` | ready |
| waiting | 7 | - | build in the film |
| stairs | 5 | - | build in the film |
| canteen | 4 | `set:cafeteria` nearest | nearest only |
| roof | 6 | `set:rooftop` nearest | nearest only |
| office | 3 | `set:office` nearest | nearest only |
| flash | 5 | `set:kids_room` | ready |
| home_street | 13 | `set:house_street` | ready |
| rosie_room | 4 | `set:bedroom:night` | ready |
| hill_road | 1 | - | build in the film |
| track | 2 | `set:stadium_ground` nearest | nearest only |

## Moves
| needed | shots | library name | status |
|---|---|---|---|
| heal touch, kneeling at a shin | 6 | `A:heal_shin` | ready |
| one hand on a hand | 8 | `A:heal_hand` | ready |
| yawn, mass yawn | 5 | `M:yawn` and crowd state yawn | ready |
| slide down the wall asleep | 1 | `M:slide_down` | ready |
| collapse sideways | 2 | `M:faint` | ready |
| crawl on the knees | 2 | `M:crawl` | ready |
| hop with every hiccup | 1 | `M:hiccup` | ready |
| drum with two spoons | 2 | `M:drum` | ready |
| glove off with the teeth | 1 | `M:glove_teeth` | ready |
| knit | 3 | `M:knit` | ready |
| sit up in the rolling bed / stand on it | 2 | `A:bed_ride` seated, `M:raft` nearest for standing | nearest only |
| feet on the floor, sway | 1 | `M:sway` | ready |
| conduct with both arms, megaphone | 2 | `M:conduct` `M:cone` | ready |
| push a bed / cart | 4 | `X:push_rolling` | ready |
| walk with a crutch / cast | 3 | `M:limp` | ready |
| sit on a step | 4 | `M:sit` | ready |
| lie in bed | 8 | `M:sleep` `M:lie` | ready |
| lie hurt on the grass | 6 | `M:lie_back` | ready |
| folds sheets | 1 | `M:fold_cloth` | ready |
| carry a box | 3 | `M:carry` | ready |
| dance, stand up healed | 3 | `M:dance` `M:get_up` | ready |

## People together
| needed | shots | library name | status |
|---|---|---|---|
| chain of hands with the passing glow | 9 | `X:hand_chain` | ready |
| three down the stairs hand in hand | 3 | `X:hand_chain` (floors per person) | ready |
| wheelchair push | 4 | `A:push_wheelchair` | ready |
| collapse, she catches the head | 1 | `A:catch_head` | ready |
| held up between two | 2 | `X:hold_up` | ready |
| grab the wrist | 2 | `A:heal_hand` | ready |
| high five | 1 | `A:high_five` | ready |
| comfort, handshake | 3 | `A:comfort` | ready |
| put on a plaster | 2 | `A:heal_shin` + `ob:plaster` | ready |

## Effects
| needed | shots | library name | status |
|---|---|---|---|
| gold pulse under the skin | ~20 | `fx:heal_pulse` | ready |
| gold runs along an arm | 6 | `fx:heal_run` | ready |
| healed: soft ring + motes | 12 | `fx:heal_done` | ready |
| flickering, dying glow | 6 | `fx:heal_pulse` flicker= | ready |
| gold ripple transition from a palm | ~8 | `fx:gold_ripple` | ready |
| blue-grey shimmer back | 1 | `fx:heal_run` col= | ready |
| cast bursts in two halves | 4 | `fx:cast_pop` | ready |
| river line of light from above | 2 | `fx:light_line` | ready |
| siren light | 3 | `ob:ambulance` | ready |
| helicopter light | 1 | `fx:light_beam` | ready |
| bridge breaks, spray | 2 | `fx:splash` `fx:debris` | ready |
| snore, hiccup, note | 6 | `fx:emote` `fx:snore` | ready |

## Things
| needed | shots | library name | status |
|---|---|---|---|
| wheelchair | 7 | `ob:wheelchair` | ready |
| hospital bed on wheels | 9 | `ob:hospital_bed` | ready |
| laundry cart | 5 | `ob:laundry_cart` | ready |
| wool gloves, six fingers | 9 | `ob:wool_glove` | ready |
| plaster cast on an arm | 8 | `K:cast` | ready |
| leg cast / splint | 6 | `X:leg_cast` | ready |
| puppet booth + puppets | 4 | `ob:puppet_booth` | ready |
| soup pot, gold ladle | 5 | `ob:soup_pot` `ob:gold_ladle` | ready |
| megaphone | 5 | `ob:megaphone` | ready |
| parrot | 6 | `ob:parrot` | ready |
| foil blanket | 6 | `X:foil_blanket` | ready |
| dinosaur plaster | 2 | `ob:plaster` | ready |
| heart monitor | 3 | `ob:monitor` | ready |
| folder, sign, badge | 6 | `ob:clipboard` `ob:paper` | ready |
| phone counter | 5 | `ob:viral` | ready |
| ambulance | 8 | `ob:ambulance` | ready |
| race number | 3 | `X:race_number` | ready |
| crutch | 2 | `ob:crutch` | ready |
| oxygen mask and tube | insert | `ob:oxygen_mask` at mouth | ready |
| phone on tripod | ward | `ob:tripod` mount `ob:phone` at base on phone grip | ready |
| soup bowl, box, sock puppet | ward | `ob:bowl` `ob:box` `ob:sock_puppet` | ready |
| growing kit | multiple | `M:wear_pack` `M:pull_cart` `M:push_cart` props=True | ready |
| casts split | insert | `fx:cast_pop` | ready |

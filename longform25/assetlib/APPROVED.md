# Approved assets (frozen: bug fixes only, version bump + owner re-approval)
| asset | file | version | approved | made with | notes |
|---|---|---|---|---|---|
| box truck (Keys & Cargo piano delivery) | vehicles/box_truck.py | v1 | owner 2026-12-14 ("mükəmməldir") | Codex gpt-6.3-astra ultra, ~3 % weekly | views: side (facing ±1), 3/4 front, rear; state: wheel_angle, brake_dip, smoke, driver; rear door fixed closed; base for news/ladder-fire/ambulance variants |
| batch 01–12 + 13 (except seated poses) | vehicles/, street/, home/, school/, props/, nature/, animals/, interact.py | v1 | owner 2026-12-14 ("yaxşıdır", via gallery.html) | Codex gpt-6.3-astra medium + fix jobs | seated poses (sit_on) pending job 16_fixsit: torso looked shortened |

## Pending owner review (not approved yet) — asset job F, film heavyhouse, 2026-12-17
Sheets: review/heavy_*.png (script review/heavy_review.py). Made by Claude; frozen assets were only imported, never edited.
| asset | file | sheet | state params | notes |
|---|---|---|---|---|
| gravity dial (brass G gauge + knob + DON'T tape) | home/gravity_dial.py | heavy_dial_a/b/c | value 0-1000 (log 1-100, linear 100-1000, 4-digit counter), glow, crack, knob ok/broken/none, knob_turn, tape, wobble, mount_h | `draw_at(c,cx,cy,radius_px,state)` for close-ups; front view, never mirrors |
| hallway door frame + height marks | home/door_frame_marks.py | heavy_doorframe | marks, extra (new marks), extra_text ("WE DID."), wear, beyond | Ben 3-17 left, Rosie 3-14 right; Grandpa's "GROW STRONG. STAY TOGETHER." on the head casing |
| handwriting strokes | props/_hand.py | (used on all text above) | hand_text(c,text,x,y,height,col…) | no handwriting font installed, single-stroke glyph set A-Z 0-9 . , ' / - ! ? |
| heavy damage helpers | home/heavy_fx.py | heavy_damage_c, heavy_car | crack_star(amount grows continuously), sunk(any draw fn, depth_m, auto-measured hole, material) | materials tile/wood/carpet/grass/asphalt/concrete |
| floor crack decal | home/tile_crack.py | heavy_damage_c | amount, dent, dust, width_m, material | |
| squashed fridge | home/squashed_fridge.py | heavy_damage_a | squash 0-1 (1 = 0.5 m, suitcase size), leak | wraps approved fridge.py |
| sagging shelf | home/sagging_shelf.py | heavy_damage_b | sag, length, mount_h, items | items slide to the middle |
| gravity machine (truck-size) | machines/basement_machine.py | heavy_machine_a/b | lever 0 ON-1 OFF, glow, pulse, steam+steam_t, photo, recorder ("BEN"), shake, pipe_top | 5.6 x 3.0 m; contacts for lever grip up/down |
| basement set | machines/basement_room.py | heavy_basement_a/b/c | fold 0-1 (stairs buckle), bulb, swing, top_light, cracks, machine dict | 2400x1350 floor 1120; stair_point(t,fold) for walking down |
| bendable lamp post | street/lamp_post_bend.py | heavy_lamp | bend 0-1, dir ±1 (arm always points the bend way), on, crack | same look/size as frozen lamp_post.py |
| sinking car | vehicles/sinking_car.py | heavy_car | depth_m, kind (any car module), pop (springs out), material, car state | wraps approved sedan etc. |
| porch steps | street/porch_steps.py | heavy_steps | view front/side, crack, sink, width_m | |
| police tape | street/police_tape.py | heavy_van_tape | length_m, stakes, sag, flutter, broken, text | |
| science van (National Gravity Lab) | vehicles/science_van.py | heavy_van_tape | any van state + lights | approved van.py repainted at draw time (palette remap), lab livery |
| suburban house front | city/suburban_house.py | heavy_house | style side_gable/front_gable, colours, time, lit, heavy, dial_glow, number | Ben no. 12, Maya no. 14 |
| Ben's street set (+ tape/van variant) | city/ben_street.py | heavy_street_a/b/c | time, pull 0-1, car_depth, car_pop, tape, van, dial_glow, lights | depth_ppm(y) for scaling actors behind the sidewalk |
| motel room set | city/motel_room.py | heavy_motel | neon, lamp, tv dict, suitcases | reuses bed, nightstand, airport suitcase |
| city night + shop-window TVs | city/city_night_tv.py | heavy_city_tv | tv dict, t, rain | |
| TV news feed + flat TV | city/tv_news.py | heavy_tv_news | headline, kicker, viewers, channel, ticker, picture street/house/hex/callable, t | reusable broadcast graphic |
| set frame helper | city/_setkit.py | — | place(draw_set) → draw(c,x,ground_y,ppm) | sets never mirror |

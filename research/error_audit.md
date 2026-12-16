# Error audit: recurring error classes and automatic numeric checks (2026-12-17)

Sources: 24 `longform25/*/NOTES.md`, 12 `research/owner_errors/*.md`, `ifn/ifnlib.py`, `ifn/autoqa.py`,
`ifn/camera.py`, `hidden/{hdcore,shots_hd,hd_cast}.py`, `cartoon-longform/SKILL.md`.
How the counts were made: "Owner" counts separate owner reviews that name the class (the 12 owner_errors files plus the
owner reviews quoted in NOTES: adults ×2, mafia ×2, discipline, gravity, hidden, youtuber, nevermiss, money).
"Films" counts the films whose NOTES record the class as a bug that was found and fixed. Both were counted by hand
after reading every error line, not by keyword search: a keyword search counts every hair or chair description in the
NOTES as an error.

## 1. Ranked recurring error classes

| # | Class | Owner | Films | Example quotes (file) |
|---|-------|------:|------:|-----------------------|
| 1 | **Seat/contact for sitters**: sitting in the air, on or inside the table, in front of the table, no chair, shrunk torso | 9 | 12 | "Sam sitting in air" (owner-error-list-youtuber); "Mom seated in front of the table reads as sitting ON it" (nevermiss); "card players on no chairs", "Sal inside the guest armchair" (mafia/NOTES:31-33); "Ben floating seat" (luck/NOTES:27); "floating sit on pile" (money/NOTES:69); "boyları balacalaşır" (owner-error-seated-torso); bike riders sit inside the bike (parentskid) |
| 2 | **Floating / detached** props and body parts | 8 | 13 | "plates/spoons floating" (aura); "Dad's beard not sitting on his face" (youtuber); glasses and dog tail (invisible); "car door hanging in the air, mug handle not touching" (detail-and-realism-qa); "Volcano floated 20 cm" (discipline/NOTES:25); "floating bear/ticket, firefighter floating" (luck/NOTES:24,27); "Lily floating" (backpack/NOTES:27,40); "wallet/cane floating" (timecoin/NOTES:25) |
| 3 | **Draw order / overlap / passing through**: prop through prop, people through furniture, kid pasted outside the bus, karts overlapping | 7 | 10 | "door drawn through a window", "kid glued outside bus" (nevermiss); "bodies through chairs/sofa, cars through cars" (gravity/NOTES:2); "piano through head", "kids over Ben" (backpack/NOTES:27,40); "alley rendered behind the street" (mafia/NOTES:47); "cracks drawn past the phone body" (reaction); "karts overlap" (youtuber) |
| 4 | **Hands not on the object/person** (holding, carrying, rescue, grip) | 6 | 8 | "Max pulled the old man without touching him" (reaction); "Don not carrying Nico in 5 raid shots" (mafia/NOTES:44); "toothbrush at the chest, book floating" (aura/NOTES:20); "held_ball … was floating", "Rosie holds her sign (was floating)" (nevermiss/NOTES:50-52); "barbell looks thrown" (discipline); "hands not on props" (hidden/NOTES:46) |
| 5 | **Arms broken**: reversed elbows, arms swapping sides, stretched, T-pose, extra arms, arm across a face, hands low | 6 | 8 | "əli arxasında kimi görünür", "elbows bend backwards / arms swap when a character turns" (arm-pose-check); "nervous … looked like masturbation" (no-low-hand-motion); "kids with 3–4 arms" (detail-and-realism-qa); "axe arm stretch" (backpack/NOTES:40); "close Lily T-pose arms" (luck/NOTES:24); "arms across faces at the gate" (timecoin/NOTES:25) |
| 6 | **Walking in place / sliding without steps / moonwalk** | 4 | 7 | "Walk cycles that don't travel (walking in place)" (hidden/NOTES:39); "a child stands still while legs walk" (youtuber); "Running … characters SLID" (discipline/NOTES:47); "Students moving aside … never slide" (aura/NOTES:21); "moonwalk (stance foot 1.12× body speed)" (gravity/NOTES:9); "truck sliding" (luck/NOTES:29) |
| 7 | **Facing / orientation logic**: back to the desk, head one way and arms the other, hoop backwards, wheels turning backwards | 6 | 7 | "head looks one way and the arms point the other" (parentskid); "hoop turned its back" (nevermiss); "FBI agent sitting with his back to the desk" (mafia/NOTES:31); "Sam backwards to monitors" (youtuber/NOTES:46); "wheels and pedals turning backwards" (detail-and-realism-qa); "bus wheels didn't roll" (adults/NOTES:35) |
| 8 | **Empty / low-detail backgrounds** | 6 | 9 | "many empty grey or green backgrounds" (detail-and-realism-qa); "details extremely low" (mafia/NOTES:53); "first 60 s flat/empty" (youtuber); "water scenes … too simple" (parentskid); "grainy, empty" (backpack/NOTES:17) |
| 9 | **Scale and depth**: vehicles too small, giants in the back, a tiny hug | 4 | 7 | "Limo far too small next to a person" (nevermiss); "the car is smaller than the man" (scale-aim-selfcheck); "wide kids depth (giants)" (luck/NOTES:24); "adult scale" (backpack/NOTES:32); "tiny climax hug" (money/NOTES:69) |
| 10 | **Pop-in, continuity, cut jumps** | 3 | 6 | "Characters pop in/out or slide sideways" (owner-error-list-discipline #4); "after Omar fell out, the car still showed 2 heads" (reaction #5); "continuity between cuts" (hidden/NOTES:46); "city street popped in" (discipline/NOTES:62) |
| 11 | **Lying / bed** (quilt, pillow side, floating over the bed) | 4 | 6 | "quilt not over the lying boy" (aura); "head looked like it was at the feet" (reaction #6); "two blankets on the bed" (detail-and-realism-qa); "Mom floating over bed" (youtuber/NOTES:47) |
| 12 | **World-lock / parallax**: props move with the camera or the actor, heads detach | 2 | 3 | "finish line and tires travel WITH the karts", "heads look detached from bodies", "text on paper slides" (youtuber); "camera inside heads" (mafia/NOTES:51) |
| 13 | **Frozen / static** | 1 | 4 | "scoreboard clock frozen" (nevermiss/NOTES:55); "frozen shots" (hidden/NOTES:46) |
| 14 | **Lookalikes / doubles** (an extra dressed like a lead, a character drawn twice) | 2 | 3 | "duplicate look-alike on top of soccer goal" (nevermiss #6); "double-drawn kids (3–4 arms)" (adults/NOTES:43) |
| 15 | **Edge cuts / framing** | 1 | 4 | "Ben half-cut at left edge during Rosie's line" (nevermiss/NOTES:56); "gym extras cut at frame edges" (hidden/NOTES:66); "June leaves frame on the push-in" (timecoin/NOTES:26) |

Classes 1–7 and 9–15 can be checked from rig data. Class 8 needs a pixel metric (see BG_EMPTY below). Story logic
("sister turned her back", "show all 4 train cars") needs a script check, not a numeric one.

## 2. Numeric checks (definitions)

Hs = the character's screen height in px (autoqa already computes it). Coordinates are screen px unless "world" is
stated. To get world coordinates, invert the camera: `ifn/camera.py` has `apply` (l.133) and `world_to_screen`
(l.144) but no inverse, so a `screen_to_world(k, sx, sy)` has to be written. All per-shot checks skip the first and
last 2 frames of each shot.

Per-frame checks (extensions to `autoqa.check`):

| Check | Inputs | Rule | Class |
|---|---|---|---|
| SEAT_MISSING | rig with `sit` or `root_y > .08` (sit_down pose); seats registered with `Q.seat(x0, x1, top_y)` | the hip point (x, y − .36·Hs + drop) must have a registered seat with `x0 ≤ x ≤ x1` and `|top_y − hip_y| ≤ .03·Hs`; also the feet: `floor_y − ankle_y ≤ .02·Hs` unless the `feet_free` flag is set (bed, bike) | 1 |
| SEAT_TORSO | sitter rig + the same character standing (HEIGHT) | `(floor_y − head_top)/Hs` must lie in [.68, .78] (owner: seated head ≈ 70–75 % of standing) | 1 |
| SIT_FRONT_OF_TABLE | draw order index of the sitter and of `Q.table(x0, x1, top_y, front_y)` | sitter's feet `y < front_y` (behind the table), but the sitter was drawn after the table → flag; or the sitter's hip is above the table top inside x0..x1 → "on the table" | 1, 3 |
| FLOATING | standing rig without a `jump` or `carried` flag; `floor` argument of `act()` | `min(ankle_y)` must be within 8 px of a registered floor line of the stage (`Q.floor(y, x0, x1)`: ground, stairs, stage); otherwise flag | 2 |
| PROP_DETACHED | `Q.prop(name, anchor_xy, held_by=(who, "l"/"r"))` | `|anchor − rig.hands[side]| > .05·Hs` (≈ 25 px at Hs 500) | 2, 4 |
| PROP_UNSUPPORTED | `Q.prop(name, bottom_xy, rests_on=None)` | a prop that is not held must have its bottom within 6 px of a floor, a seat or a `Q.surface(...)` top (plates, cups, signs, volcano) | 2 |
| ATTACH_DRIFT | rig head, collar + accessory anchors (glasses, beard, tail) reported by `hd_cast.head_details`/`draw` | `|accessory − head_center| / R` deviates > .08 from its value in the frame-0 pose at the same yaw; also `|head − collar|` deviates > 4 % of Hs from the pose's nominal value ("heads detach") | 2, 12 |
| RUBBER_ARM | `(sh, el, wr)` already captured in `autoqa._sleeve` | `|el − sh| > .17·Hs` or `|wr − el| > .17·Hs` (the rig uses .157–.16), or `|wr − sh| > .33·Hs`: the IK target is out of reach and the sleeve is stretched | 5 |
| FACE_COVER | sleeve polylines + prop boxes + head circles | a sleeve segment or a prop box (not the speaker's own phone hold) intersects any face circle at radius .7·R, except `allow_touch` pairs | 5 |
| HEAD_ARM_DIR | yaw `f = sin(motion_yaw)` or `face`; sleeves | if `|f| > .3`, an arm reaches `|wr.x − sh.x| > .2·Hs` and `sign(wr.x − sh.x) ≠ sign(f)` → flag, unless the pose has a `back_reach` flag | 7 |
| EYELINE | `shot.line["who"]` + the rigs in frame | in a two-shot, the speaker's `sign(f)` must point toward the nearest listener (`sign(listener.x − speaker.x)`) | 7 |
| DOUBLE_DRAW | names seen in `_draw_char` during one frame | the same lead name drawn twice in one frame | 14 |
| LEAD_LOOKALIKE | `ch.col` + hair of every drawn Ch | an extra with a hoodie within ΔRGB < 40 of a lead's hoodie (or blue ≠ hero) and the same hair kind → flag | 14 |
| EDGE_CUT | head circle, speaking rig | a speaker or a lead with `hx − R < 0` or `hx + R > W` for more than 15 frames; or any rig with only 20–70 % of its body box inside the frame for more than 1 s | 15 |
| PROP_SCALE | `Q.prop(..., real_h_m=)`, the character's metric height | `prop_px / (Hs / char_m)` must lie in [.8, 1.25] × real_h_m (rule: 240 px/m at s = 1) | 9 |
| BG_EMPTY | `hdcore.background(stage)` plate (cached once per stage) | split into 80×80 tiles; if more than 40 % of the tiles have a Sobel mean < 3 (grey/green walls) → flag the set once | 8 |

Temporal checks (they need a per-shot track: a list of per-frame records keyed by rig name, see §3):

| Check | Rule | Class |
|---|---|---|
| WALK_IN_PLACE | over any 1-s window with a gait pose (`"stance"` in the pose and `travel` changing): world root `|Δx| < .5·Hs·|Δtravel|`, or the sign of Δx ≠ facing → flag. This catches hidden c03_n7_01, c05_n5_03 and the students(mood="walk") extras | 6 |
| FOOT_SLIDE | for each ankle in `pose["stance"]`, world `|Δankle_x|` between consecutive frames > max(3 px, .006·Hs) → flag (walking in place, moonwalk and over-travel all show up here) | 6 |
| SLIDE_NO_STEPS | no gait pose, not seated or carried or in a vehicle, and world root `|Δx| > 2 px/frame` for ≥ 6 frames (aura students, mafia "slide") | 6 |
| WHEEL_ROLL | `Q.vehicle(name, x_world, wheel_r, roll_angle)` | `Δroll` must equal `Δx / r` within 20 % and with the same sign; a moving vehicle (`|Δx| > 1 px/f`) with `Δroll = 0` → flag | 7 |
| WORLD_LOCK | `Q.prop(..., static=True)` (finish lines, tires, paper text, signs) | world position changes > 2 px within a shot → flag | 12 |
| POP | a rig whose head is fully on screen in frame n is missing in frame n+1 of the same shot (or the reverse), with no `occluded`/`exit` flag | 10 |
| FROZEN_CAST | per shot: the max displacement of every lead's head and hands, in world coordinates (camera push removed) < 2 px for ≥ 2 s, while the shot is longer than 2 s. The pixel-based `static_check` misses this, because the always-on push-in moves every pixel | 13 |
| CUT_JUMP | consecutive shots with the same `stage`: the same rig's world x jumps by > .4·Hs and the zoom ratio < 1.3 → flag (unless the shot's action is a time jump) | 10 |
| CROSS_LINE | consecutive shots, same stage, ≥ 2 shared rigs: their left→right screen order swaps | 10 |
| BUBBLE_FLIP | same speaker in consecutive shots: the bubble side (`side` in `hdcore.render_frame`) changes while the speaker's screen x stays on the same half within 300 px. Also flag the hard-coded exceptions | 10 |
| COUNT_CHANGE | a `Q.count(group, n)` set per beat (riders in a car, kids on a bus) must not go up later in the story without a `Q.add` | 10 |

## 3. What autoqa already checks, what is missing, where the data is

autoqa (`longform25/ifn/autoqa.py`) already has HEAD_CUT, FACE_CLASH, BUBBLE_FACE, BUBBLE_OUT, SUBJECT_LOST,
HANDS_LOW, TINY_CAST, DEPTH_SCALE and ELBOW (all per frame), plus a pixel-based STATIC. Of the classes above, only arms
(part of class 5), framing and depth scale are covered. **Nothing checks across frames**: there is no track and no
memory between `begin()` and `end()`.

Gaps in how it is wired:
- `hdcore.inspect_shot` (hdcore.py:234) checks only the middle frame unless `every_frame` is set, and `qa` mode wires
  autoqa through `Q.watch(I, shots_hd, …)` (hdcore.py:272). The temporal checks need `every_frame` at stride 2–3 with
  `qa_preview` (.25 scale) and no images kept.
- `_draw_char` (autoqa.py:63) records `foot = (x, y)` (the floor point passed in), not the returned `ankles`, `collar`
  or `travel`/`stance`, and does not keep the draw order. Add `ankles` from `r["ankles"]`, `collar`,
  `p.get("travel")`, `p.get("stance")`, `p.get("motion_yaw")`, the user-space `x`, `ch.col` and a draw counter.
- `hidden/shots_hd.sit_chair` (l.313) writes a hand-made rig `{"head": …, "hands": {}}` and draws through `SB.sit`,
  so seated characters never pass through `I.draw_char`. autoqa does not see them at all: SEAT and HANDS checks are
  blind for every chair sitter. Fix: register `Q.seat(...)` inside `SB.sit`, and record the real rig.
- HANDS_LOW skips every `sit` rig, but the seated-torso report is about sitters.
- No registries for props, seats, tables, floors or vehicles. Props are free draw calls (`jar` l.458, `bag(c, rig)`
  l.986, `flyer` l.863, `truck` l.402). Only `ifnlib._draw_hold` (l.351) ties the 5 built-in holds to the hands.
  Add `Q.prop / Q.seat / Q.table / Q.floor / Q.vehicle` (no-ops when not recording) and call them from these helpers,
  so the checks need no per-shot work.
- The camera is not passed to autoqa. Pass it: `Q.begin(shot.id, wide=…, camera=camera, frame=frame)` from
  `hdcore.render_frame` (camera built at l.181-186). Then add `CM.screen_to_world`.

Where the data is (ifnlib):
- `draw_char` (ifnlib.py:421) returns `{"head": (hx, hy, R), "hands", "collar", "ankles"}` (l.623). The ankles come
  back only for motion poses (yaw not None).
- `_gait` (l.688) sets `travel = stride·cycles` and `stance` (l.703, l.716). `feet_lock` (l.735) gives the root x
  that matches the gait. `hidden/shots_hd.walk_dx`/`kdx` (l.299/305) already use it; WALK_IN_PLACE verifies that it
  was used.
- Arm geometry: `_arm` (l.240, L1 = .16 and L2 = .15·Hs) and the IK `_joint` (l.640, .157·Hs). The `_sleeve`
  wrapper in autoqa (l.47) already captures `(sh, el, wr)` for RUBBER_ARM, FACE_COVER and HEAD_ARM_DIR.
- `sit_down` (l.744) sets `root_y` and `lean`; `jump` (l.848) is the only legitimate airborne root_y, so flag it as
  `airborne`.
- Shot boundaries, stage, size and action: `hdcore.Shot` (l.28) and `Registry.at`. The rigs dict for each frame is
  filled by `shots_hd.act` (l.271): `k.rigs[key or who] = rig`.
- Bubble side: `hdcore.render_frame` l.222 (`side = 1 if shot.id in (...) or px <= W*.5`).
- Prior art: `longform25/gravity/motion_check.py` (3D film) already did per-point jump and planted-foot-slide checks
  numerically. It was never ported to the 2D engine.

Suggested build order, by cost to benefit: (1) the temporal track + FOOT_SLIDE/WALK_IN_PLACE/SLIDE_NO_STEPS/POP/
FROZEN_CAST (rig data only, about 120 lines); (2) RUBBER_ARM/FACE_COVER/HEAD_ARM_DIR/DOUBLE_DRAW (data already
captured); (3) the seat, floor and prop registries + SEAT_MISSING/FLOATING/PROP_DETACHED/PROP_UNSUPPORTED (calls in
the helpers); (4) CUT_JUMP/CROSS_LINE/BUBBLE_FLIP from the per-shot first and last records; (5) BG_EMPTY once per set.
Output: one text line per hit, `shot frame CODE detail`, grouped by shot. The film may go to visual QA only when this
list is empty or every remaining hit is waived in the code.

## 4. Other token wasters

1. **Backups as file copies.** There are 39 `*_vN.py`/`*_pre_*.py` files. `hidden/` alone keeps 5 copies of shots_hd
   (1646–2197 lines each) and 3 each of hd_cast and hd_sets, so every grep or Codex read hits them. The repo is in git:
   commit before each fix round instead of copying (`git tag hidden-v2`).
2. **Copied pipeline per film.** `timeline.py` exists 25 times and `assemble*.py` 26 times, and `pipeline/newfilm.sh`
   copies the engine into each film. A bug fixed in one copy stays in the others (the forkserver registry bug and the
   faster-whisper load are written up in separate NOTES). Make one `longform25/pipeline/` module that takes a film
   argument; a film folder keeps only lines, cast, sets, shots and config.
3. **Full re-renders.** `render_hd.py` skips a frame only if the file exists (l.23), so a code change needs
   `rm -rf out/frames` (4.0 GB, the whole film) or a hand-written `changed_v3c.txt`, which caused stale-frame risk
   (SKILL.md:611). Fix: per-shot key = hash of the `Shot` fields + a 64×36 `qa_preview` render of frames
   first/mid/last. Re-render only the shots whose key changed, and write `out/changed.txt` automatically.
4. **Visual QA as the first gate.** In hidden v3, 176 motion strips went to 2 subagents, which found about 70 items,
   then 3 Codex rounds followed, and the walking-in-place class was still found by the owner first. The numeric gate
   above would have flagged class 6 (all 6 named shots) without images. Visual QA should then look only at shots with
   no numeric hits and at the realism or detail questions.
5. **One 2,200-line shot file.** Each Codex fix round reads the whole of `shots_hd.py`. Split it by chapter
   (`shots/c03.py`) so a fix round loads one chapter.
6. **Per-shot-id patches.** `move()` has a 17-entry `framing` dict keyed by shot id (shots_hd.py:2168), and the
   bubble side is hard-coded for `c01_t1_01`/`c07_t1_01` (hdcore). These are hand fixes of automatic framing that the
   next film copies blindly. Put the framing in the `beat(...)` registration (shots_hd.py:41), and let BUBBLE_FLIP
   justify the side automatically.
7. **QA rules repeated as prompt text.** The ELBOW, HANDS_LOW, glasses and tails rules are pasted into every Codex
   prompt (AGENTS.md, luck/NOTES:8). Once the checks exist, the prompt line becomes "`python3 hdcore.py qa all` must
   print 0 hits", which is shorter and can be verified.
8. **Owner as the final detector.** Every owner review re-reports classes 1–6. Log each new owner error with a
   check code (or "no check possible") in `research/owner_errors/`, so the next film's gate grows instead of the
   checklist prose.

# Owner error registry (built 2026-12-17, helper job E)

Every error the OWNER reported (not errors that only our own QA found), one row per distinct error. A repeat in a later film
is added to the same row's "When / film". Sources: `research/owner_errors/*.md`, owner-review sections of
`longform25/*/NOTES.md`, the owner lists in `.claude/skills/cartoon-longform/SKILL.md`, the owner list in AGENTS.md.

**Class** = class number from `research/error_audit.md` §1 (1 seat, 2 floating, 3 draw order/passing through, 4 hands not
on the object, 5 arms, 6 walk in place/slide, 7 facing logic, 8 empty/low detail and realism, 9 scale, 10 pop/continuity,
11 lying/bed, 12 world-lock, 13 frozen, 14 doubles, 15 edge cut) or **S** = story logic.
**CHECK** = the `longform25/ifn/motionqa.py` code that catches it (run `motionqa_run.py`, see cartoon-longform SKILL
"Motion QA (auto)"), **VISUAL** = needs eyes (see the checklist at the end), **SCRIPT** = story or picture-vs-line logic
(check the script and storyboard), **TODO:** = a proposed automatic check that is not built yet.
"(cfg)" = the check works only when the film registers the object in `<film>/motionqa_cfg.py` or with `M.prop/M.seat`.

## A. In the picture

| id | When / film | Error | Owner's words (short) | Class | CHECK |
|---|---|---|---|---|---|
| OE-001 | 11-14 hearing/never-forget; 11-27 mafia; 12-11 youtuber (karts); 12-12 backpack (bus); 12-15 nevermiss | Vehicles look crude: blob body, wheels at the corners or over the body, ball headlights, unrealistic bus/karts | "maşınlar, polis maşını … çox pis görünür"; "bus not realistic" | 8 | VISUAL |
| OE-002 | 11-14 | Liquid/coffee spill looks bad | "kofenin dağılması çox pis görünür" | 8 | VISUAL |
| OE-003 | 11-17 ai-takeover; 11-26 adults; 12-15 nevermiss; 12-13 luck | Object scale wrong: car smaller than a man, tiny limo the man steps off, Ferris wheel position/scale | "the car is smaller than the man" | 9 | TODO:PROP_SCALE (`M.prop(real_h_m=)` → px/(Hs/char_m) in .8–1.25×) |
| OE-004 | 12-13 luck; 12-12 backpack; 12-14 money (tiny hug) | People at the wrong depth scale: giants in the back, a small person in front of a big one | "wide kids depth (giants)" | 9 | DEPTH_SCALE (cfg HEIGHTS) |
| OE-005 | 11-17 ai-takeover | Rifle held like a stick / one hand / across the face | "the man holds the gun wrong" | 4 | VISUAL |
| OE-006 | 11-17 ai-takeover | Projectile not aimed: robot throws the net to the side, shot doesn't start at the tip | "the robot throws the net to the side" | 7 | VISUAL |
| OE-007 | 11-17 ai-takeover | Design instruction ignored (hostile robot = two red eyes) | "I said two red eyes" | 8 | VISUAL |
| OE-008 | 11-24 gravity 3D | Backwards walk / moonwalk: stance foot slides faster than the body | "backwards walk" | 6 | FOOT_SLIDE |
| OE-009 | 11-24 gravity; 11-26 adults; 11-27 mafia | Bodies or cars pass through each other or through furniture (people through chairs/sofa, cars through cars) | "cars through cars, bodies through chairs/sofa" | 3 | VISUAL |
| OE-010 | 11-24 gravity | The same event shown twice (pool fall) | "pool fall shown twice" | S | SCRIPT |
| OE-011 | 11-24 gravity; 11-28 discipline | Class with their backs to the teacher/board | "class with backs to the teacher" | 7 | EYELINE (speaking beats) + VISUAL |
| OE-012 | 11-24 gravity; 11-26 adults | Unreal big set pieces: planets, power plant | "unreal planets", "an unrealistic power plant" | 8 | VISUAL |
| OE-013 | 11-26 adults; 11-27 mafia | Draw order: things on top that should be behind (car door over the body, chair over the desk, door over columns, alley behind the street) | "things on top that should be behind" | 3 | VISUAL |
| OE-014 | 11-26 adults | Car door hanging in the air / never goes away, not on its hinge | "the car door never goes away" | 2 | VISUAL |
| OE-015 | 11-26 adults; 11-28 discipline | Parts that should touch don't: mug handle off the mug, clock/speaker beside its stand, air freshener with no mirror, bars without stands, benches without legs | "mug handle not touching the mug" | 2 | TODO:PROP_UNSUPPORTED (`M.prop(rests=True)` bottom within 6 px of a floor/seat/surface top) |
| OE-016 | 11-26 adults | One object drawn as two (two blankets on one bed) | "two blankets on the bed" | 11 | VISUAL |
| OE-017 | 11-26 adults; 12-15 nevermiss (pasted kid) | A person drawn twice in one frame → 3–4 arms | "kids with 3–4 arms" | 14 | DOUBLE_DRAW |
| OE-018 | 11-26 adults (bus, bikes); 11-27 mafia (car) | Wheels/pedals turn backwards or don't roll | "wheels and pedals turning backwards" | 7 | TODO:WHEEL_ROLL (`M.vehicle(x, r, roll)`: Δroll = Δx/r ±20 %) |
| OE-019 | 11-26 adults; 12-10 invisible (dog tail); 12-06 shift | Animals don't read as the animal (deer, goats), tails detached/floating/through the body | "a deer that does not look like a deer"; tail "had problems" | 8 | VISUAL |
| OE-020 | 11-26 adults | Babies look like balls held at the waist | "babies that look like balls" | 8 | VISUAL |
| OE-021 | 11-26 adults; 11-27 mafia #2; 11-28 discipline; 12-04 parentskid; 12-11 youtuber; 12-12 backpack | Empty / low-detail backgrounds and big beats (grey/green walls, maze, water/dam/flood, city shots), foreground "like trash" | "many empty grey or green backgrounds"; "details extremely low"; "first 60 s flat/empty" | 8 | TODO:BG_EMPTY (Sobel mean < 3 on > 40 % of 80 px tiles of the stage plate) + VISUAL |
| OE-022 | 11-26 adults | A person faces backwards for the job (bus driver) | "bus driver faced backwards" | 7 | VISUAL |
| OE-023 | 11-26 adults (dogs .15 m); 11-27 mafia (plaster); 11-28 discipline (girl behind barrier, volcano); 12-12 backpack; 12-13 luck | Person floating above the floor | "Lily floating", "floating girl" | 2 | FLOATING |
| OE-024 | 11-27 mafia; 11-29 aura; 12-11 youtuber; 12-13 luck | Sitter with no seat: in the air, on nothing, on a box, beside the blanket | "card players sat on nothing", "Sam sitting in air" | 1 | SEAT_MISSING |
| OE-025 | 11-27 mafia; 11-28 discipline; 12-15 nevermiss; 12-11 youtuber | Sitter reads as sitting ON the table or in front of it | "Mom seated in front of the table reads as sitting ON it" | 1, 3 | SHOES_ON_FRONT for sofas and beds (cfg WALK); tables: TODO:SIT_FRONT_OF_TABLE (`M.table(x0,x1,top,front)`: sitter drawn after the table while behind it) |
| OE-026 | 11-27 mafia | A person stands inside furniture or on stairs (inside the armchair, between chairs) | "Sal stood inside the guest armchair" | 3 | ON_PROP / FEET_OFF_FLOOR (cfg WALK, 2026-12-22) |
| OE-027 | 11-27 mafia; 12-11 youtuber; 12-12 backpack | Sitting with the back to what they use (FBI agent to the desk, defendants to the judge, Sam to his monitors) | "back to the desk", "Sam backwards to monitors" | 7 | VISUAL |
| OE-028 | 11-27 mafia | Baby stands where he should sit (playpen) | "Nico standing in the playpen" | 1 | VISUAL |
| OE-029 | 11-27 mafia; 12-03 iq_alien; 12-05 reaction; 12-16 hidden | Held/carried thing not in the hands or not on screen when the line names it (bear on the floor, Nico not carried in 5 shots, hands not on props) | "Don not carrying Nico"; "hands not on props" | 4 | PROP_DETACHED (cfg) + SCRIPT |
| OE-030 | 11-27 mafia | Vehicle/action logic: pursuers U-turn into you, alley mouth jammed the wrong way, agents enter before the door opens, debris hangs in the air | "the same errors again" | S | VISUAL |
| OE-031 | 11-27 mafia | Camera inside a head or a seat | "camera inside heads" | 12 | VISUAL |
| OE-032 | 11-27 mafia #2; 12-11 youtuber | Street or props regenerated from the camera: parked cars drive along, finish line and tires travel with the karts, text on paper slides | "finish line and tires travel WITH the karts" | 12 | WORLD_LOCK (cfg `{"static": True}`) |
| OE-033 | 11-28 discipline | Table legs in the wrong place, furniture misplaced | "table legs in wrong places" | 3 | VISUAL |
| OE-034 | 11-28 discipline | Run has no run cycle (no knee lift, arm pump, lean) | "the most visible, stupid error" | 6 | VISUAL |
| OE-035 | 11-28 discipline; 11-29 aura; 12-13 luck (truck) | Characters slide sideways with no steps | "characters SLID" | 6 | SLIDE_NO_STEPS |
| OE-036 | 11-28 discipline | Characters pop in/out (culled crowds, city popped in) | "pop in/out" | 10 | POP, across cuts CUT_GONE |
| OE-037 | 11-28 discipline | Exercises look fake (paralysed push-up, barbell thrown) | "the barbell looks thrown, not lifted" | 4 | VISUAL (+ PROP_DETACHED for the bar, cfg) |
| OE-038 | 11-28 discipline | Sitter as tall as a stander: seats too high, feet dangle | "sitters read as standing" | 1 | SEAT_TORSO |
| OE-039 | 12-14 (owner-error-seated-torso) | Seated torso shrinks (head on the knees, waist too short) | "boyları balacalaşır, bel uzunluqları azalmış" | 1 | SEAT_TORSO |
| OE-040 | 11-28 discipline | Sister turns her back to her brother while they talk | "sister turned her back" | 7 | EYELINE + SCRIPT |
| OE-041 | 11-28 discipline | Door-closing look and phone slide animation look wrong | "door-closing look; phone slide" | 8 | VISUAL |
| OE-042 | 11-29 aura | Plates/spoons floating above the table | "boşqab və qaşıq stolda durmurdu havada idi" | 2 | TODO:PROP_UNSUPPORTED (see OE-015) |
| OE-043 | 11-29 aura | Everything blurred (only far walls may be) | "hər şey bulanıq idi" | 8 | VISUAL |
| OE-044 | 11-29 aura; 11-28 discipline; 12-05 reaction; 12-11 youtuber | Lying in bed wrong: quilt not over the body, head looks at the feet, floating over the bed | "yorğan üstündə deyildi"; "head at the feet" | 11 | VISUAL |
| OE-045 | 12-03 iq_alien | Key object only in the blurred set reads as "nothing there" | "ship … reads as nothing" | 8 | VISUAL |
| OE-046 | 12-03 iq_alien | CROSS/HIPS arms in side view send the hands to the wrong side of the body | (iq_alien review) | 5 | ARM_DIR |
| OE-047 | 12-03 iq_alien; 12-11 youtuber | "Holding X" without both hands on it (handlebar, vacuum, gun, mic, camera held illogically) | "Mia holds the camera illogically" | 4 | PROP_DETACHED (cfg `held_by`) + VISUAL |
| OE-048 | 12-03 iq_alien | Flying birds without flapping wings slide like frozen | (iq_alien review) | 13 | VISUAL |
| OE-049 | 12-03 iq_alien | Collision targets not shown before the hit | (iq_alien review) | S | SCRIPT |
| OE-050 | 12-03 iq_alien; 12-05 reaction (stroller); 12-04 parentskid | Props named in the narration are plain (microwave, bike, stroller, karaoke, beam gun) | "stroller not detailed" | 8 | VISUAL |
| OE-051 | 12-03 iq_alien | Hat stays on after the helmet is pulled off (rig not swapped) | (iq_alien review) | 10 | VISUAL |
| OE-052 | 12-04 parentskid | Bike riders sit inside the bike frame | "riders look like they sit inside the bike" | 1 | SEAT_MISSING (cfg: register the saddle in SEATS) |
| OE-053 | 12-04 parentskid | Head looks one way, arms point/reach the other way | "head looks one way and the arms point the other" | 7 | ARM_DIR |
| OE-054 | 12-05 reaction | Screen effect drawn past its screen (cracks outside the phone) | "cracks drawn past the phone body" | 3 | FX_OUT (cfg EFFECTS circle) + VISUAL |
| OE-055 | 12-05 reaction | Rescuer pulls a person without touching him | "pulled the old man without touching him" | 4 | PROP_DETACHED (cfg: `M.prop(c, "victim", point, held_by=(who, side))`) |
| OE-056 | 12-05 reaction | Line says "last car" but the picture shows one car | "showed only one car" | S | SCRIPT |
| OE-057 | 12-05 reaction | Count out of sync: a rider who fell out is still in the car | "the car still showed 2 heads" | 10 | TODO:COUNT_CHANGE (`M.count(group, n)` per beat must not grow without `M.add`) |
| OE-058 | 12-10 money/ifn demo; 12-11 money | Arms broken: arms crossed/clap look wrong, hand behind the back, elbows bent backwards, arms swap on a turn | "əli arxasında kimi görünür"; "bend the wrong way" | 5 | ELBOW |
| OE-059 | 12-10 ifn demo | Brows not mirrored → irritated look | (ifn NOTES) | 8 | VISUAL |
| OE-060 | 12-10 sprint demo | Both hands together low in front (groin), moving | "qəribə və pis" | 5 | HANDS_LOW |
| OE-061 | 12-10 invisible; 12-11 youtuber | Face accessories off the face: glasses float/offset/cover the pupils, beard not on the face, headphones inside the eye | "beard not sitting on his face" | 2 | TODO:ATTACH_DRIFT (accessory anchor vs head centre at the same yaw, > .08 R) + VISUAL |
| OE-062 | 12-11 youtuber | Hair reads as something else (braids look like horns) | "braids look like horns" | 8 | VISUAL |
| OE-063 | 12-11 youtuber | Floating screen-space text in the world ("INCOMING Mom") | "floating INCOMING Mom text" | 12 | VISUAL |
| OE-064 | 12-11 youtuber | Karts/vehicles overlap each other | "karts overlap" | 3 | VISUAL |
| OE-065 | 12-11 youtuber; 12-16 hidden | Background never moves while the action travels (static race background, no pan) | "background static" | 13 | VISUAL |
| OE-066 | 12-11 youtuber; 12-16 hidden | Walking in place: legs walk, body stays | "a child stands still while legs walk" | 6 | WALK_IN_PLACE |
| OE-067 | 12-11 youtuber | Heads look detached from bodies during camera moves | "heads look detached" | 12 | HEAD_DETACH |
| OE-068 | 12-15 nevermiss | Hoop turned its back (pole between the players and the board) | "hoop turned its back" | 7 | VISUAL |
| OE-069 | 12-15 nevermiss | Set props overlap (front door drawn through a window) | "door drawn through a window" | 3 | VISUAL |
| OE-070 | 12-15 nevermiss | A person pasted outside the vehicle body (kid outside the bus window) | "kid glued outside bus" | 3 | VISUAL |
| OE-071 | 12-15 nevermiss | Background extra dressed like a lead, standing on a big prop | "duplicate look-alike on top of soccer goal" | 14 | LOOKALIKE (+ FLOATING if off the floor) |
| OE-072 | 12-16 hidden | Rope marks not on the rope line | (owner list #3) | 3 | VISUAL |
| OE-073 | 12-07/12-10 (cast rule) | Cast all dark-skinned (owner wants a mixed cast) | "not everyone dark-skinned" | 8 | VISUAL |

## C. Found by our critics in rankzero (2026-12-22; the owner has not seen them, frames = before the fix)

| id | Error | Frame | CHECK |
|---|---|---|---|
| RZ-01 | A rise or fall starts again from the ground at a cut | 13987, 14065 | CUT_LEVEL |
| RZ-02 | Two people swap sides, or one changes size, at a cut | 3351, 5462 | CUT_SIDE, CUT_SIZE |
| RZ-03 | A person standing in both pictures is gone after the cut | 5412 | CUT_GONE (S3; only when the rest of the scene goes on) |
| RZ-04 | A held thing vanishes at the cut | 1720 | CUT_ITEM (cfg PROPS) + VISUAL for things on tables |
| RZ-05 | The same extra is on screen twice | 12560 | EXTRA_TWICE |
| RZ-06 | Bubble or tail over the face; tail at the back of the head | 3040, 14950 | BUBBLE_FACE, TAIL_BEHIND; `[render] bubble_face` avoids both |
| RZ-07 | Shoes and shadow on the front of a sofa, bed or desk | 11420, 1273 | SHOES_ON_FRONT, ON_PROP (cfg WALK) |
| RZ-08 | A fire column ends in a straight cut | 13155 | FX_FLAT (cfg EFFECTS: register the whole effect, body + foot) |
| RZ-09 | A painted crowd stands still | 7190 | CROWD_FROZEN (cfg CROWDS + LAYERS) |
| RZ-10 | Text wider than its sign | - | TEXT_OUT (live text only; text inside baked sets: sets_lib check + VISUAL) |
| RZ-11 | Power lost outside the radius, crowd over a screen, wrong pose, prop unreadable, picture against line | many | VISUAL: longform25/pipeline/VISUAL_QA.md |
| PR-01 | A head cut off by the top of the frame in a close shot (proof film) | - | HEAD_EDGE (also when only the chin is visible) |
| PR-02 | After arriving with a box he goes on walking on the spot | - | `A.Walk` refuses a gait as stand= |
| PR-03 | Sits in front of a high bed; soles hang above the floor beside a chair | - | VISUAL; `A.on_seat` and `M.draw` place hips and soles |

## B. Outside the picture (story, audio, package)

| id | When / film | Error | Owner's words (short) | CHECK |
|---|---|---|---|---|
| OE-101 | 11-15 never-forget | Thumbnail doesn't answer the title | "tumbnail mənasızdır, adı ilə uyğun gəlmir" | SCRIPT (thumbnail-style skill) |
| OE-102 | 11-16 | On-screen chapter cards every minute | "CHAPTER 10/13 every minute lowers interest" | SCRIPT |
| OE-103 | 11-16 | Beep/tick counters sound like echolocation | (SKILL §5) | SCRIPT (audio cue list) |
| OE-104 | 11-17 | A "real science" fact card in every chapter stops the story | "every scene has errors" / story first | SCRIPT |
| OE-105 | 11-26 adults | Teaser opens weak and ends on silence | "start with something gripping; no silence at the end" | SCRIPT (Shorts parked since 12-06) |
| OE-106 | 11-28 discipline | Child voice by pitch-shifting the ref sounds raspy | (owner 50-error list #7) | TODO:HNR (voices.py: HNR ≥ 6 dB per line) |
| OE-107 | 11-29 aura | Story "boring": small school-only stakes | "boring" | SCRIPT (`story/check_script.py` + recipe) |
| OE-108 | 12-03 iq_alien | Scenes too short: 2–3 beats per scene | "spend longer on every scene" | SCRIPT |
| OE-109 | 12-10 money v2 | Script reads as an "AI word pile, too neutral" | "AI word pile" | SCRIPT |
| OE-110 | 12-10 mayor | Ugly music at the start and end | "ugly music" | SCRIPT (listen once) |
| OE-111 | 12-11 youtuber | The first 60 s must be the best part; show it first | "First 30 s MUST be the best part" | SCRIPT (process) |
| OE-112 | 12-13 backpack | Engine-drawn thumbnails rejected | "zibil, mənasız" | SCRIPT (thumbnail-style skill) |

## Counts (2026-12-17)

Part A: 73 rows. Automatic (a motionqa code is the CHECK, alone or with VISUAL/SCRIPT): 23 rows: WALK_IN_PLACE, FOOT_SLIDE,
SLIDE_NO_STEPS, FLOATING, SEAT_MISSING ×2, SEAT_TORSO ×2, PROP_DETACHED ×3, POP, LOOKALIKE, HANDS_LOW, ELBOW, ARM_DIR ×2,
EYELINE ×2, DEPTH_SCALE, DOUBLE_DRAW, HEAD_DETACH, WORLD_LOCK; 6 of them need a cfg registration. VISUAL 38, SCRIPT 3,
TODO 9 (PROP_SCALE, PROP_UNSUPPORTED ×2, WHEEL_ROLL, BG_EMPTY, SIT_FRONT_OF_TABLE, STAND_IN_FURNITURE, COUNT_CHANGE,
ATTACH_DRIFT; until built, OE-021 and OE-061 are also checked by eye). Part B: 12 rows, 11 SCRIPT, 1 TODO.
New motionqa codes from this registry (2026-12-17): ELBOW, ARM_DIR, DOUBLE_DRAW, DEPTH_SCALE, EYELINE, SEAT_TORSO,
HEAD_DETACH, WORLD_LOCK. Test: `python3 longform25/ifn/test_motionqa.py` (17 synthetic cases).

**How to add a new owner error:** add a row (next free id), give it a class and a CHECK. If the check could be numeric,
write `TODO:<CODE> (rule)`; when it is built, add a case to `test_motionqa.py` and change the CHECK to the code.

Since 2026-12-22: checks of `pipeline/filmkit/checks.py` (section C), tests now 51 cases. The short list for eyes with example
frames is `longform25/pipeline/VISUAL_QA.md`; the owner's older list follows here.

## VISUAL checklist (prompt for the QA subagent; motionqa must already be clean)

Read each sheet/strip at ≥ 960 px. Report `shot time — problem — OE id`. Look for:
1. Realism: every vehicle, animal, baby, machine and big set piece looks like the real thing; props named in the
   narration have full detail; hair reads as hair; brows symmetric (OE-001 2 7 12 19 20 50 59 62).
2. Backgrounds: no empty grey/green wall or floor; foreground, middle and background layers; big beats (water, crowds,
   cities) layered; only far walls blurred; the key object is sharp (OE-021 43 45 65).
3. Draw order and overlap: nothing in front that should be behind; no person or car through furniture, cars or walls;
   no door through a window; screen effects inside their screen; people inside vehicles clipped to the window;
   rope/lines drawn on their object (OE-009 13 33 54 64 69 70 72).
4. Contact: car doors on hinges, handles on mugs, stands under things, table legs under the top, one quilt per bed,
   glasses/beard/headphones on the face at eye level and moving with it, tails on the body (OE-014 15 16 42 61 19).
5. Seats and beds: sitter's hips on a seat, behind the table (not on it), feet on the floor, facing what they use;
   babies sit where they should; lying = head on the pillow, quilt from feet to neck (OE-025 27 28 44).
6. Hands: a held thing is in both hands; rifles level at the shoulder or across the chest; a rescue/pull has
   hands ON the other body; exercises physically right (OE-005 37 47 55).
7. Facing and motion logic: hoops/desks/vehicles face the right way; projectiles start at the tip and go to the target;
   wheels roll forward; runs have a real run cycle; birds flap; vehicles and crowds move like themselves; a removed
   helmet takes the hat with it (OE-006 18 22 30 34 48 51 68).
8. Scale: vehicles, wheels, buildings at real scale next to people (1 m = 240 px at s = 1) (OE-003).
9. Text: only inside the world (bubbles, screens, paper, signs), never floating in screen space (OE-063).
10. Camera: never inside a head or a solid (OE-031).
11. Cast: mixed skin tones; the robot/creature matches the owner's design note (OE-007 73).

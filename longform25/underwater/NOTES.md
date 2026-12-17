# underwater — "What If You Could Only Breathe Underwater?" — script notes (DRAFT v1, 2026-12-17)

**Count:** 112 lines, ~1,300 words (check_script estimate ≈ 9:08 incl. pauses; same model as hidden 1,318 w → 9:18).
Longest line ≤ 22 words. Dialogue ≈ 17 % of words (third-person film-scene format, like heavyhouse/hidden).
Topic evidence: research/topics_next.md §2 (One Small If 703k / 46.9x, 228k in 3 days on a 391-sub channel, older 880k).
Status: DRAFT, not yet reviewed by Claude main session / owner. No VO, no build.

## Structure (word-% → time)
| ch | beat | starts |
|---|---|---|
| c01 | HOOK: Ben asleep in a full tub, eyes open, bubbles; Mom knocks like it's normal; 4 questions; premise `c01_n0` (0:14); ending promise `c01_n5` | 0 % |
| c02 | "Three months earlier" — HOUSE: birthday candles, air stops, sink, fishbowl helmet, tub bedroom; Dad's tune planted; knock code; heart object Captain Quack (`c02_n10`); Omar refuses (`c02_o1`) | 7 % / 0:38 |
| c03 | SCHOOL: homework on the pool floor; Maya (nervous helmet bubbles); helmet cracks in math, Omar + class fish tank | 23 % / 2:08 |
| c04 | CITY: storm, flooded underpass, bus rescue; Maya's video → Fish Boy; fishbowl trend; TURN: copycat Tyler nearly drowns (stranger harm) | 33 % / 3:01 |
| c05 | COUNTRY: Ocean Lab helicopter; the call in the drain; Ben lies to Omar (friend wave); "Maybe I belong out there" to Rosie, duck abandoned (family wave); escape down the river, national search | 48 % / 4:24 |
| c06 | LOW POINT: alone on the sea floor on Rosie's 8th birthday; Dad on the beach tells Grandpa Joe's story | 61 % / 5:36 |
| c07 | CLIMAX (WORLD): Deep Star stuck, 12 inside, 90 M live; Grandpa Joe on the sea floor; net torn, sub won't rise; the duck sinks on Rosie's rope; three tugs; Rosie + crew pull; "I'm going home." | 71 % / 6:30 |
| c08 | "Now…" resolution; Maya's photo; MIRROR: Mom knocks, Ben knocks back three times; final question | 91 % / 8:17 |

Escalation: house (0:38) → school (2:08) → city (3:01) → country (4:24) → world/live (6:30) — a new scale every 60–90 s.
Decisive line: `c07_b1` BEN "I'm going home." (86 %, 3 words, gives up the sea + Grandpa).
Sibling completes the act: `c07_r1`–`c07_r2` Rosie's duck rope + "Everybody pull!", `c07_n11` the crew winches the sub up.
Heart object: Captain Quack `c02_n10`/`c02_r2` → `c05_n7` left on the tub edge → `c06_n2` Rosie at the window → `c07_n4`/`c07_n9` → `c07_n14` → `c08` floats in the tub.
Three-knock code: `c02_m1`/`c02_n9` → `c07_m1` → `c07_n10` (three tugs) → `c08_n8` (mirror).
Mirror: `c01` Mom knocks, Ben only blows bubbles → `c08_n7`–`c08_n8` Mom knocks, Ben knocks back three times.
Callbacks: Omar's twelve bottles, Maya's bubbles, Dad's tune (now with words), Tyler, fishbowls → flower pots, "Dad panics".

## Hook questions — where each is answered
| Q | asked | answered | % of film |
|---|---|---|---|
| Q1 Why is half the city wearing fishbowls? | `c01_n1` | `c04_n7` (Fish Boy trend after the bus video) | 41 % |
| Q3 What really happened to Grandpa Joe? | `c01_n3` | `c06_d2` → `c06_d4` (he had it too; walked into the waves) | 66–67 % |
| Q4 Who keeps calling Ben's name from the sea? | `c01_n4` | `c07_g1` (Grandpa Joe, alive, humming the tune) | 78 % |
| Q2 Why is his sister tying a duck to a rope? | `c01_n2` | `c07_r1` (so Ben can always find his way back) | 83 % |
| Promise: Ben has to choose, the sea or his family | `c01_n5` | `c07_b1` | 86 % |

Loop chain: Q1 closes as the copycat danger opens · the lab/escape opens the "call" · Q3 closes as Ben asks "Then who's
calling me?" (Q4) · Q4 closes as Grandpa asks him to stay (the choice) · Q2 closes as the rope saves the sub · promise closes.

## Build notes (2D engine)
- Water = blue/green colour overlay + bubble particles + slight wobble; the helmet = a circle with a water tint and a tiny
  pump box; "nervous bubbles" = particle burst inside the circle. Sound of the call = expanding rings.
- No sea creatures act: one goldfish in the class tank, distant fish silhouettes only. Grandpa Joe = a normal cast rig
  (white beard, fisherman's sweater) with a water overlay; the sub = a flat silhouette with two headlights + a net shape.
- Flash-forwards in c01 (fishbowl street, duck on the rope, Grandpa's photo, glow on the sea floor) reuse the later shots.
- Ben's helmet is OFF underwater (bus, river, sea) and ON everywhere on land — continuity check per shot.
- Counters on screen: video views (1M → 20M), NEWS map dots, "LIVE 90,000,000", the sub's air clock.
- Maya stays innocent: films, waves, a photo on her wall; Ben's helmet bubbles. No romance scenes.
- Hero lines ≤ 5 words until the climax.
- New side characters: DR. KANE (pressure, not a villain; ends up calling Ben for rescues), TYLER (copycat), GRANDPA JOE.

## Open points for review
- Ages: Ben 12 / Rosie 7 (recipe says hero 10–13); heavyhouse used 17/14 — confirm.
- Estimate 9:08 is a bit over the 8:00–8:30 target; trim c02 (16 %) or c07 if the owner wants ≤ 8:30.
- Claude 2026-12-17: ages set to house cast (Ben/Omar/Maya 17, Rosie 14; onset on the 17th birthday).

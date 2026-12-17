# learnall — "What If You Could Learn Anything Instantly?" — script notes (DRAFT v1, 2026-12-17)

**Count:** 108 lines, 1,285 words, est. 8:58 (check_script.py). Longest line: 22 words. Dialogue 15 % of words.
Gate: `python3 longform25/story/check_script.py longform25/learnall` → **0 FAIL, 5 WARN** (all "fact-card?" WARNs:
the skill-bar percentages — story objects, not trivia).
Status: DRAFT, awaiting owner review. Nothing built. Research: `research/topics_next.md` §3.

## Structure (word-% → time)
| ch | beat | starts |
|---|---|---|
| c01 | HOOK: blindfolded concerto, bar "PIANO 100%", Mrs. Kim's glasses slide; 5 questions; premise `c01_n4` (0:15); promise `c01_n7` | 0 % |
| c02 | "Two weeks earlier" — HOUSE: failed lesson, Dad's unfinished page planted (`c02_n3`), Dad's Sunday call ignored, cookbook = first bar, plumbing, 12 bars + the grey one; Omar refuses (`c02_o1`) | 7 % / 0:39 |
| c03 | SCHOOL: every textbook, maths teacher, half-court, chess; 50 bars; Maya's slow guitar ("slower, but it's mine"); "Then it gets bigger." → closes the c01 recital loop | 22 % / 2:04 |
| c04 | CITY / TURN: Young Pianist Prize — Ben copies Lily, she loses the scholarship (stranger harm); Omar's soccer spot (friend wave) | 36 % / 3:13 |
| c05 | River: the boy who couldn't swim saves a girl (30 M views) → WORLD: hospitals, airlines, 900 bars; Planet Genius invite; Ben deletes Dad's text | 47 % / 4:14 |
| c06 | Family wave: Rosie's bike ("I want it with you"); Dad's page gives no bar; Mom tells the recital story; empty bar gets its name DAD (low point) | 58 % / 5:15 |
| c07 | CLIMAX: Planet Genius, 2 billion live; Dad in row 3 (Rosie emailed him); blindfold down, Dad's song with wrong notes; page ends; Rosie drags Dad on stage; four hands; DAD 1 % | 73 % / 6:32 |
| c08 | "Now…" resolution: Lily, Omar, Rosie's bike, Maya's guitar, Sunday calls; MIRROR: no blindfold, wrong notes, DAD 3 %, everybody claps; final question | 89 % / 8:01 |

Decisive line: `c07_b2` BEN "Dad? I can't finish it." (83 %, gives up the perfect show / admits he can't). Sibling completes the act:
`c07_n9` Rosie drags Dad onto the stage (she also rescued the page from the bin, `c07_n5`, and emailed Dad, `c07_r1`).
Heart object: Dad's page "PART 2 WHEN YOU'RE READY" `c02_n3`/`c02_n4` → `c06_n2` (no chime) → `c06_b2` bin → `c07_n5` → `c08_n5` framed + PART 3.
Mirror: `c01` blindfold, perfect, "PIANO 100%" → `c08_n6`–`c08_n7` no blindfold, wrong notes, "DAD 3%", everybody claps.
Callbacks: empty third-row seat (c01 → c03_n10 → c07_n3), Omar "bad at stuff / funny", Maya "it's mine / yours", Ben's red ears,
Rosie's bike, Dad's unfinished swim lessons ↔ unfinished song, "four seconds", Omar's saved seat → Omar clapping hardest.

## Hook questions — where each is answered
| Q | asked | answered | % of film |
|---|---|---|---|
| Q4 Who is the girl crying next to a trophy that should be hers? | `c01_n6` | `c04_n5` (Lily, after Ben copied her piece) | 41 % |
| Q2 What happened to the boy who couldn't swim? | `c01_n3` | `c05_n2` → `c05_n5` (it was Ben; he saves the girl) | 48–51 % |
| Q3 Why won't he answer his dad? | `c01_n5` | `c06_n4` + `c06_n5` (froze at the recital, thought Dad left because of him) | 65–66 % |
| Q1 Why is one bar always empty? | `c01_n2` | `c06_n6` + `c06_n7` (its name is DAD; only the slow way fills it) | 69 % |
| Promise: 2 billion watch Ben play the one song he can't learn | `c01_n7` | `c07_n6` | 80 % |

Loop chain: c01 recital loop closes in `c03_n9` as the city opens · Q4 closes as the Omar wave opens · Q2 closes as the world/TV
opens · Q3 closes as the empty bar's name opens · Q1 closes as Planet Genius / Dad in row 3 opens.

## Build notes
- Skill-bar UI = house signature for this film: glowing bars stacked over Ben's head (red/blue/gold), label + %, soft chime on fill,
  small total counter: 1 → 12 → 50 → 900. The grey empty bar is ALWAYS at the end of the stack, no label until `c06_n6`.
- Bar readings in order: PIANO 100 % (c01) · COOKING · PLUMBING · 12 · 50 · PIANO (Lily) · SOCCER · SWIM · 900 · DAD 0 → 1 % → 3 %.
- Flash-forwards in c01 (river ring, phone DECLINE, Lily + trophy, TV stage) must reuse the later painters exactly.
- Sets: living room + Dad's upright piano, kitchen, classroom, gym, music room, school hallway, soccer field, city concert hall
  (stage + backstage hallway), river pier + lifeguard sign, pool (flashback), park path, TV studio "PLANET GENIUS", Dad's city flat.
- New side characters: MRS. KIM, LILY (red bow), COACH, HOST (silver suit), NEWS, little girl in yellow raincoat, her mom.
- Maya stays innocent (curious, filming, guitar lessons, Ben's red ears). Dad never a villain: divorce, not abandonment.
- Hero lines ≤5 words until the climax (`c07_b1` "I don't know this one." is the first 5-word turn).
- Kid-safety: river rescue shows the girl fine at once; surgeon = training dummy only.

## Open points for the owner
- Length est. 8:58 (heavyhouse est. similar) — trim c02/c06 by ~80 words if 8:00 is wanted.
- Ages 12 / 9 (skill rule 10–13); heavyhouse used 17 — change if the cast should stay teenage.
- Claude 2026-12-17: ages set to house cast (Ben/Omar/Maya 17, Rosie 14), not the skill's 10-13.

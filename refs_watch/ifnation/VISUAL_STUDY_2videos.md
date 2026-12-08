# IFNation visual study: 2 videos

- **A**: `0rHYKfTOsbQ` "What If You Were Reborn as Your Rival's Baby?" (18:30, 854x480, 30 fps)
- **B**: `l0Gt0eASF6s` "What If You Got Stuck in the Year Your Parents Met?" (19:11)

Method: ffmpeg scene cuts (threshold 0.3). Contact sheets every 3 s, about 370 frames per video, all viewed. 60 evenly spaced shot midpoints per video, each classified by hand. numpy at 15 fps / 160x90 grey for frame differences, phase-correlation pans and zoom fitting. A white-box detector for speech bubbles, then manual counting from the sheets (the detector missed most bubbles, so the counts below are manual). Transcripts were not present, so dialogue comes from the frames and the Gemini notes.
Labels: **[M]** = measured, **[S]** = seen on frames, **[I]** = inferred.

---

## 1. Shot statistics [M]

| | A (Rival's Baby) | B (Parents Met) |
|---|---|---|
| Shots | 322 | 314 |
| Mean / median length | 3.45 s / 3.17 s | 3.66 s / 3.18 s |
| 10th / 90th percentile | 1.9 s / 5.2 s | 1.8 s / 5.3 s |
| Share 2–4 s | 61 % | 57 % |
| Share 4–8 s | 25 % | 25 % |
| Shots ≥ 8 s | 5 | 10 |
| Shots < 1 s | 3 | 1 |
| Cuts/min by quarter (Q1→Q4) | 19.5 / 17.1 / 16.6 / 16.2 | 19.4 / 16.9 / 14.0 / 15.0 |

**Cuts per minute, minute by minute [M]**
- A: 20 18 22 18 20 19 **12** 18 19 **13 14** 20 18 18 16 19 17 14 (6, outro)
- B: 21 18 18 21 18 19 19 15 17 15 16 16 17 **6** 16 18 12 12 16 (3)

**How pacing changes**
- The hook runs at about 20 cuts/min, then pacing relaxes by about 15–25 %.
- Dips mark emotional scenes. A dips at 6:00–7:00 (the "ghost kid" exposure) and at 9:00–11:00 (Marge confronts Glenn). B dips to 6 cuts at 13:00 (the treehouse talk with dad).
- B's longest "shot" (41.8 s at 12:59) is a detection miss. The dark, low-contrast treehouse scene has about 10 real framings in 42 s on the sheets, so emotional shots run about 4–5 s, not 3 [S].
- Both videos speed up again for the climax: A 15–16 min at 16–19 cuts/min, B 15:00 at 18.

**Camera motion per shot [M]** (compared first and last frame of each shot)

| | A | B |
|---|---|---|
| Push-in (zoom in) | 32 % | 40 % |
| Pan or drift | 52 % | 46 % |
| Static | 14 % | 14 % |
| Zoom out | 1 % | 0 % |

- Median push-in rate is about **3.2 %/s** in both.
- Median pan speed is about **18–20 px/s at 854 px width** (about 2.2 % of frame width per second, or 43 px/s at 1080p).
- 89–92 % of all frames differ from the previous one. Only 5–8 % of frames in a shot are exact holds, and 0 of 633 shots are mostly held.
- **The image is never still.** A slow push or drift runs under every shot, plus snow particles in winter scenes.

**Character acting [S]** (6 fps sheet, A 9:08–9:12)
- In dialogue the body pose is **held**: arms stay up or pointing for 1–3 s.
- Life comes from blinks, pupil shifts, a small mouth flap and the camera drift.
- New body poses arrive about every 1–2 s, often at a cut, not as in-shot animation.

## 2. Shot types (60 sampled shots each) [S]

| Type | A | B |
|---|---|---|
| Wide / establishing (exterior, crowd, whole room) | 19 (32 %) | 10 (17 %) |
| Medium (full or ¾ body, 1–3 characters) | 26 (43 %) | 24 (40 %) |
| Close-up (head and shoulders, big face or crowd faces) | 6 (10 %) | 8 (13 %) |
| Insert / graphic (hands, paper, screen, calendar, counter) | 4 (7 %) | 9 (15 %) |
| Over-the-shoulder with blurred foreground head | 4 (7 %) | 9 (15 %) |
| Overhead / aerial | 1 (2 %) | 0 |
| POV (only hands visible) | 0 in sample; exists (A 1:51, 4:12; B 1:27, 1:39, 11:03) | same |

**Notes**
- A is a street and house story, so it uses more wides. B is about information (calendars, papers, phones), so it uses more inserts and over-the-shoulder shots.
- **Over-the-shoulder shots use a huge out-of-focus black head** in a corner, cut off by the frame edge, taking 20–35 % of the frame (A 2:12, 7:27, 9:18; B 0:30, 1:15, 3:27, 10:33, 13:12).
- POV inserts show **the protagonist's yellow sleeve and black ball hand** entering from the bottom right, for example holding a pencil on graph paper (A 11:24, 13:42; B 10:57–11:09) or a phone (B 1:27).
- **Dutch tilts of 10–20°** appear on the climax wides (A 15:12–15:21, 15:42, 18:09–18:15).

## 3. Ageing and time jumps (A) [S]

**The protagonist**
- The same design is used at every age: bald glossy black sphere head, white oval eyes, yellow outfit.
- Only the **body proportions and the outfit type** change. Head size stays almost constant while the body grows, so the head-to-body ratio drops.

| Age | Timestamp | Look |
|---|---|---|
| Newborn | 0:21–0:57 | Yellow swaddle/onesie blob, no visible legs, about 1/4 of adult height. Held in Glenn's arms. |
| Baby | 1:00–1:33 | Sits upright in the crib, arms out, on a starry fantasy background (0:42, 1:00) |
| Toddler | 2:00–3:12 | In a high chair or stroller with an umbrella. Short legs. About 1/3 of adult height. |
| Age 3 | 3:15–3:24 | Sits on the rug beside a seated Glenn (checkers). Head at Glenn's chest. |
| Age 7–9 | 4:00–6:50 | Full stick body with yellow **hoodie**, about 55 % of adult height. Reaches Glenn's waist or chest. |
| Age 10–12 | 7:00–18:00 | Slightly taller (about 60–70 %) with the same hoodie. A distinguishing marker is absent: no hair, no age props. |

**Other ageing**
- A little brother (Ike) appears in a teal hoodie at about 11:36 [I: from the Gemini notes].
- Adults never visibly age, except Marge with a cane and a broken hip at 13:24.

**How time jumps are shown (A): no title cards, no year captions**
- **Season swaps of the same set**: summer porch 1:18, Halloween pumpkin porch 12:33, snow porch 2:39 and 4:00. Same houses, same camera angle.
- **Christmas as a yearly chapter marker**: the same two-house night wide recurs at 0:00, 2:33, 4:00, 5:42 and 14:00, each time with more lights.
- **Growing numbers**: light counters (518,308 → 600,000 at 11:18–11:21), judge cards.
- The child simply **appears bigger** in the next shot, and the narration states the age [I].

**How time jumps are shown (B): a wall calendar insert**
- Jan 2007 at 0:21, May 2007 at 4:54, the end of a month crossed out with red X's at 6:03, Aug 2007 crossed out at 7:42, Sept 2007 at 7:45, Oct 2007 at 9:57–10:00, Dec 2007 at about 8:18 and 8:29.
- Design: the month in bold dark sans and the year small in red, over a grid. Each one gets a 3–4 s slow push.
- A big hand-circled red "39" day counter at 10:48.
- In the climax, digital clocks take over: amber LED 11:55 (14:33–15:24), then 11:59 (16:21–16:30), then a red alarm clock 12:00 → 12:01 (17:45–17:48).

## 4. In-world graphics [S]

All graphics are flat vector shapes with soft shadows, sitting inside the scene: on paper, a TV, a phone or a wall, never as a floating overlay. The only overlay is the subscribe button. Text is a heavy rounded or condensed sans, almost always ALL CAPS on headlines. Animation is a slow push-in, ticking numbers or a hand writing.

**Overlay**
- **Subscribe overlay**: IFNation avatar, like button, red SUBSCRIBE button, a cursor clicks it, it turns grey "SUBSCRIBED", the bell rings and a "Post notifications ON" toast appears.
- It runs at **2:15–2:21 in both videos** [M] and again at the end (A 18:21, B 19:03).

**News and TV**
- **Lower third**: red circle "rec" icon, then a white bar with bold navy caps ("CHRISTMAS DAD", A 5:27, 6:06; "THE KID WHO KNOWS", B 5:30, 5:57, 12:00) and a blue underline. A 🔴LIVE badge sits top left (B).
- Variant: a purple bar with a star icon (B 6:21).
- **TV set frame** (dark rounded bezel) around live footage:
  - football score 17 | 22, 4TH 11:44, with LIVE badge (B 3:00)
  - US map (B 7:12)
  - wall of 12 TVs (B 6:12–6:15)
  - broadcast seen on a TV in the background (B 12:06)

**Video and social screens**
- Player with "9,306 views" and a progress bar (A 6:39).
- Side-by-side clips with "0:42" timecodes (A 6:54).
- Dark comment panel, "2,000,000 views", "GHOST KID" usernames (A 6:57).
- Phone comments (A 10:27).

**Phones**
- Smartphone in hand with a glowing city wallpaper (B 1:27).
- Charging phone on a table (B 1:36).
- Flip phone with a text-chat screen, grey and green bubbles (B 11:24, 11:33).
- iPhone with a red "$499" tag, against a blurred crowd (B 5:39).

**Newspapers** (headline in bold caps, a halftone photo of the hero, grey text lines)
- "LIKE FATHER, LIKE SON" (A 5:06)
- "THE KID WHO KNOWS" (B 4:57)
- "CHECKERS SOLVED" (B 6:36–6:45)
- Sepia "KID WHO KNOWS VANISHES ON LIVE TV" (B 18:00–18:09)

**Paper and plans**
- Graph-paper light plans drawn by the yellow hand with a pencil, with arrows and dot-lights (A 11:24, 13:21, 13:42, 14:21).
- Tally score sheet (A 11:45).
- Spiral notebook "THE PLAN" with drawings (watermelon, phone, music notes, crossed-out circle) (B 10:57–11:09, 12:54, 14:00).
- Pencil sketch of a face being erased (B 12:48).
- Reincarnation case folder with photos (A 8:54–8:57).

**Big counters and stat cards**
- White bold numbers above an object: "518,308", "599,880", "600,000" over the lit house (A 11:18–11:21, ticking); "8,000,000" over a book stack (B 6:06).
- Stat card: a red-outlined rounded square with "160" and a calendar icon (A 12:54).

**Signs and props**
- Judge cards 5/6/7 and "10" (A 1:57, 4:36, 15:00).
- Hand-painted "GO JUNOIR" sign (A 4:51), spelling card "CHRYSANTHEMUM" (A 4:54), donation thermometer "$80,000" (A 6:03), FOR SALE sign (A 13:15).
- Box "MA'S ROOF" (A 13:36), card "FOR MITCH" on flowers (A 7:09), "LOSER" bib (A 2:18), "Light-off Champion" sweatshirt (A 12:36), "WORLD'S PROUDEST GRANDPA" shirt (B 7:36, 14:48).
- "$1 ?" lemonade sign (B 4:21), "+$1" burger menu card (B 10:06), REMATCH note (B 18:48), car radio "88.7" (A 5:48).

**Light text and neon**
- Roof lights spelling "MERRY CHRISTMAS, MA" (A 0:12, 8:36, 15:09) and red "LOSER" (A 18:18).
- Cyan italic neon "STARLIGHT" rink sign with a red star (B 3:39 and throughout the climax).

**Maps and shelves**
- Satellite night map of US lights (A 6:12).
- Aerial view of the street (A 6:18).
- Trophy shelf with 11 cups (A 0:06).

## 5. Speech bubbles [S/M]

- **Frequency**: 19 bubbles visible on the 3-s sheets in A and 18 in B. Since a bubble lasts about 2.5–4 s, that means **about 1 bubble per minute** (about 20 per video). Most dialogue is carried by the narrator.
- **Design**: white rounded rectangle, thin black outline, a pointed tail toward the speaker's mouth. Bold black sans, centred, 1–2 lines. Width is about 20–30 % of the frame.
- **Position**: beside the speaker's head, usually above and to the side, in the top third of the frame (A 3:30, 9:09; B 0:09, 8:24, 14:21).
- **Typing behaviour** [M on A 0:29–0:33 and A 9:08–9:12, 5–6 fps]:
  - The box **fades in at full size** in about 0.2 s, empty.
  - Text appears **word by word**, about 0.3–0.5 s per word, in sync with speech: "Hey," → "Hey, Glenn" → "Hey, Glenn Junior." → "…I'm" → "…I'm your daddy."
  - The bubble stays about 0.6–1 s after the last word, then it and the shot cut away together.
  - Bubbles are cut off by the edge of the frame when the camera drifts (A 10:09, 18:09; B 4:15).
- Contents are short lines of 1–9 words ("Loser.", "Moose.", "He's nine.", "Marge. He's my kid.", "Every text. Every single", "I don't know.").

## 6. Sets [S]

### A: Rival's Baby, about 24 sets

| Set | Approx. appearances | Variants and notes |
|---|---|---|
| Maple St / two-house exteriors (your old house and Glenn's) | 25+ sequences | Snow night (most), summer day, Halloween dusk, Christmas lights growing each year, aerial, Dutch-tilt climax |
| Glenn's front porch | 6 | Summer, autumn pumpkin, snow |
| Backyard fence + dog Moose | 4 | 2:51, 9:12, 12:18, 17:30 (snow) |
| Glenn's kitchen (green cabinets, child drawing on the fridge) | 5 | 1:45, 5:09, 10:45, 17:33 (night window) |
| Upstairs hallway at night (goose-song walk) | 2 | 1:06–1:15, callback 11:57–12:09 |
| Nursery / kid bedroom | 6 | Day blue, night blue; bed with lamp glow 16:54–17:21 |
| Living room (TV, couch, rug for checkers) | 5 | 1:36, 3:15, 11:36, 16:42, 17:48 |
| Garage workshop (bike, wire spools, pegboard) | 3 | 4:12, 11:15, 16:45 |
| Marge's kitchen (blue patterned wallpaper) | 2 sequences | 8:00–9:09 |
| Glenn's dark hall / door | 1 | 9:18–9:42 |

One-offs: hospital room, chili cook-off street with numbered pots, block-party crowd, school hallway with lockers (×3), car interior (×2), school exterior, spelling-bee gym, fair tent, news studio, Cleveland man's dark room, satellite map, roof.

### B: Parents Met, about 28 sets

| Set | Approx. appearances | Variants and notes |
|---|---|---|
| Grandma's kitchen (cream wallpaper with blue sprigs, green counter, fruit plate) | 12+ sequences | Day, night window |
| Starlight roller rink | 8 sequences | Empty, half full, packed climax with spotlights |
| Mom's teen bedroom (purple) | 6 | 2007 version; 2027 version at the end with the same layout |
| School hallway with lockers | 6 | |
| Basement / guest room | 4 | |

Other sets: classroom with chalkboard, assembly hall, living-room couch (football), lemonade front yard, store aisles (×2), New York street queue at night, TV studio (×3), Thanksgiving dining room, dad's bedroom (×2), staircase (×3), treehouse at night, red-Mustang street (×2), cafeteria (×2), beach, taxi street, bathroom.

**Detail level [S]**
- Interiors carry about **10–20 props**: cabinets, a fridge with magnets and child drawings, a wall clock, pendant lamp, kettle, framed pictures, window with a view, rug, chairs, plates of fruit, light switch, wallpaper pattern.
- Exteriors use simple box houses with lit windows, string lights, trees, mailbox, fences and cars.
- Shading is a soft gradient with a vignette and a light haze or grain. Background depth of field is mild in wides and strong in close-ups and over-the-shoulder shots.
- **Reuse is heavy and deliberate**: one master set is re-shot from 3–6 angles (kitchen: wide, table two-shot, close-up across the table, over-the-shoulder).

## 7. Character design [S]

**Universal body**
- **Glossy black sphere head** with a white specular highlight. All 600+ characters on screen use this same black head; no brown heads were seen.
- Two large white oval eyes with black pupils. A small red mouth appears only when speaking or smiling.
- Thin dark stick limbs, round ball hands, hoodie or jacket torso, short trousers and shoes.
- **Identity comes from hair or hat silhouette plus clothing colour.**

**A: Rival's Baby**

| Character | Look |
|---|---|
| **You / Glenn Jr.** | Yellow onesie, later a yellow hoodie. Bald, no hat. |
| **Glenn** | Rust-brown hoodie (navy at night, green "Light-off Champion" sweatshirt at 12:36). Brown scalloped curly-hair rim. |
| **Trish** | Teal-green hoodie, long brown hair framing the face |
| **Marge** | Light-blue jacket with white stripe. Grey knit beanie with pompom; later a cane. |
| **Moose** | Brown and white cartoon dog, the only non-black face |
| **Ike** | Teal hoodie, smaller kid |
| **Cleveland man** | Grey beanie, **green irises** (the only coloured eyes) |
| Extras | Beanies or caps in red, blue or teal |

**B: Parents Met**

| Character | Look |
|---|---|
| **You** | Yellow hoodie, bald, the **same design as A**, so this is the channel's recurring "you" |
| **Teen mom** | Pink hoodie. Rust headscarf-like hair swoop. **Orange freckle dots**; braces (mouth). |
| **Grandpa** | Brown cardigan. White hair tufts on both sides of a bald crown. |
| **Grandma** | Purple cardigan, grey curly hair |
| **Aunt Marne** | Green hoodie, two brown hair buns |
| **Young dad** | Teal hoodie, tan cap-hair; white rink-worker hat at the counter |
| **Blake** | Red letterman jacket with white sleeves |
| **Cop** | Navy cap and uniform |
| **Host** | Grey suit |

**How the protagonist stays recognisable**
- The only saturated yellow on screen; no one else wears it.
- The only bald head.
- Usually framed near centre or in the lower third.
- The yellow sleeve in POV inserts ties the hands to "you".

## 8. Emotional scenes [S]

**Examples**
- A 9:18–9:42: Glenn's dark hall, desaturated violet-grey. Glenn seen from behind or as a blurred foreground. Glenn's line "Marge. He's my kid." is in a small bubble at 9:39.
- A 10:30–10:42: night bedroom in blue. Glenn as a backlit silhouette in the doorway, the kid lying small in bed.
- A 16:48–17:21: dark room with a door-crack glow, then bedroom night blue. Glenn sits by the bed, with a warm lamp bloom and a checkerboard between them.
- B 12:57–13:40: the kid crying on the bed, then the treehouse at night. Warm lantern light, brown palette, over-the-shoulder shots with blurred heads. A dad close-up with tears at 13:33, then an arm around the shoulder at 13:36.

**Rules seen**
- **Night or dim light with one warm practical source** (lamp, lantern, door crack). Saturation drops about 30–50 % against day scenes [I, visual].
- Shots lengthen to **4–8 s** and the cut rate drops to 6–14/min [M].
- Slow push-ins; framing moves from medium to close-up across the scene.
- Characters sit side by side or across a bed or table at the same eye level. Over-the-shoulder shots with a huge blurred foreground head add intimacy.
- **Tears are light-blue droplets and streaks** under the white eyes (A 0:39, 4:57, 5:03, 16:18; B 12:57, 13:33, 18:15). Eyes become thin arcs when someone smiles in relief.
- Silence or only 1–2 bubbles. Touch is the payoff: a hug, a hand on the shoulder, a handshake (A 16:30).

## 9. Climax staging [S]

**A (14:00–16:40): Christmas Eve, a "1,000,000 lights" broadcast**
- **Crowd**: a sea of hundreds of tiny black heads filling the lower 40–60 % of wides (13:54, 14:57, 16:15). Mid-rows of 8–12 characters in hats wave arms (15:06, 15:30).
- Close-up crowd shots with very blurred foreground heads (15:21).
- **Lights**: thousands of multicolour bulbs with bloom. The house switch-on flares the screen. Snow particles and lens haze.
- **Camera**: alternates crowd wide → hero on the roof (tiny yellow against the sky) → Glenn holding the ladder (low angle, 15:36) → judge "10" → Dutch-tilted house wides (15:12–15:21).
- **Media**: tripod news cameras, a screen showing "1,000,000", the hero on a jumbotron (16:15–16:18).

**B (14:33–17:30): roller rink live on New Year's Eve**
- **Crowd**: packed bleachers in curved stacked rows of heads; signs ("THE KID WHO KNOWS", a star) and the Grandpa shirt as anchors in the crowd.
- **Countdown**: amber LED clock 11:55 → 11:59.
- **Light**: cone spotlights make **white floor ellipses** around the hero (15:30, 15:51, 16:00). Darkened arena with neon STARLIGHT.
- **Staging**: the host with a mic beside the kid with a mic. A TV camera on a tripod in the foreground (14:39). An insert of the broadcast on a home TV (15:33) and a grid of lit windows of people watching (15:36).
- **Payoff**: a skating collision, a blue slushie splash (17:15–17:21), then a white flash fade to present day (17:36).

## 10. Things the script alone would not tell us

1. The camera never stops: 86 % of shots push or drift, at about 3 %/s zoom or 2 % of frame width per second pan [M].
2. **Big blurred foreground heads** are the signature depth trick (7–15 % of shots).
3. **A recurring yellow-hoodie "you" across the whole channel**: bald, no hair, the only yellow.
4. **Season and decoration swaps of the same set** mark years; calendars mark months; LED clocks build the countdown.
5. Every on-screen number or headline lives inside a physical object: paper, TV, phone, roof lights.
6. The subscribe animation is at 2:15 in both videos.
7. Dutch tilts appear only in the climax, and tears are always light-blue drops.
8. Prop gags carry text: "LOSER" bib, "GO JUNOIR" misspelling, the Grandpa shirt.
9. One master set is shot from 3–6 angles instead of building new sets.

---

## Rules for our engine and storyboards

1. **Pacing**: target 3.2 s median shot (range 1.8–5.3 s). About 20 cuts/min in the first 3 min, about 16 afterwards. Emotional scenes at 6–12 cuts/min with 4–8 s shots. The climax goes back up to about 18.
2. **Always-on camera**: every shot gets either a push-in (1.00 → 1.03–1.10 over the shot, about 3 %/s, ease-in-out) or a lateral drift (about 2 % of frame width per second). About 35 % push-ins, 50 % drifts, ≤ 15 % locked. Never zoom out except for a reveal.
3. **Shot menu per scene**:

   | Shot type | Share |
   |---|---|
   | Wide | 25 % |
   | Medium | 40 % |
   | Close-up | 12 % |
   | Insert (paper, screen, hand with yellow sleeve) | 10–15 % |
   | Over-the-shoulder with a blurred foreground head (≥ 25 % of frame, Gaussian blur) | 10 % |
   | Aerial or Dutch-tilt (big moments only) | ≤ 3 % |

4. **Acting**: hold body poses 1–3 s and change pose on cuts. Keep blinks (every 2–4 s), pupil darts and a mouth flap while talking. The camera move supplies the motion.
5. **Speech bubbles**: about 1 per minute, 1–9 words. White rounded box with a thin black outline and a tail to the mouth, placed above or beside the head in the top third. The box fades in at full size, then text appears word by word at 0.3–0.5 s per word, held 0.8 s after the last word. The narrator carries everything else.
6. **Time jumps**: no title cards. Use (a) a wall-calendar insert with a red year and red X's, (b) the same set in a different season or with different decorations, shot from the same angle, (c) a yearly recurring event wide that escalates each time, (d) a bigger body on the same character.
7. **Ageing**: keep the head size constant and scale the body: about 0.25 of adult height as a baby blob, 0.35 as a toddler, 0.55 at age 7–9, 0.7 at age 12. Keep the outfit colour and silhouette (onesie → hoodie, same colour).
8. **Cast readability**: one unique saturated colour for the hero; no one else may wear it. Every recurring character gets a unique hair or hat silhouette plus a unique clothing colour. Give extras beanies or caps in 4–5 colours. Keep a name card on the first close-up (our existing rule).
9. **In-world graphics library**: build a news lower third (rec dot, white bar, bold caps, blue underline, LIVE badge), a TV bezel, phone and flip-phone screens with text chat, a video player with a view count, a newspaper (caps headline and halftone hero photo), graph paper with a pencil hand, a spiral notebook, a wall calendar, LED countdown clocks, a big ticking counter over an object, stat cards (red-outlined square with a number and icon), and roof or neon light text. Each graphic sits inside the scene and gets a slow push.
10. **Sets**: build 4–6 master sets per film, each with 10–20 props, plus wallpaper pattern, window view, vignette and haze. Shoot each one from 3–6 angles and give it day/night/season variants. One-offs only for montage beats.
11. **Emotional scene recipe**: night, one warm light source, saturation down about 40 %, characters at the same eye level, over-the-shoulder shots with blurred heads, slow push to a close-up, light-blue tear drops, 0–2 bubbles, ending on touch (hug or hand on shoulder).
12. **Climax recipe**: a crowd layer of hundreds of tiny heads in the lower half of wides, plus 8–12-person waving mid-rows, plus sign anchors. Add a countdown or score graphic, spotlight cones with floor ellipses, bloom on lights, news cameras on tripods, a broadcast-on-TV insert and 1–3 Dutch-tilt wides. Cut back to about 18/min.
13. **Channel beats**: place a like/subscribe overlay at about 2:15, after the hook, and at the end.

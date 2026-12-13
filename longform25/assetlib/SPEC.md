# Asset library (owner 2026-12-13: "200 ədəd hazırla, keyfiyyət əsasdır")
Goal: every film composes from APPROVED assets; nothing is drawn ad hoc in a film folder again. Each asset is approved once
by the owner on a large review sheet (≥ 640 px per item), then frozen (bug fixes only, version bump + re-approval).

## Rules for every asset
- Style = IFNation-like flat vector: clean shapes, 2-tone cel shading + soft gradient, thin outline in a darker tone of its own
  colour, no black outlines, no noise. Real-world proportions; each asset declares its real size in metres (`size_m`) so films
  scale it against people (kid 12 y = 1.45 m, adult 1.75 m).
- API: `draw(c, x, ground_y, px_per_m, facing=±1, state={...})` in cairo, anchored at the floor contact point; `meta` dict with
  size_m, contact points (seat height, table top, hand grip, door), animatable parts (wheels angle, door open 0..1, lights on).
- NO shadow ellipse under vehicles/large props (owner). People keep their contact shadow. Small floor props: optional faint AO.
- Complete objects only: two goalposts, four table legs (visible ones), all wheels, handles, hinges. Views: side (required),
  3/4 front where listed.
- Review sheet per batch: each item big, on neutral floor, with a kid + adult silhouette for scale, both facings.

## Categories (≈ 200)
1. Vehicles (24): box truck (delivery/news/ladder-fire/ambulance variants), pickup, sedan ×3 colours, SUV, hatchback, sports car,
   limo, taxi, police car, school bus, city bus, van, motorbike, bicycle (kid/adult), scooter, skateboard, go-kart, tractor,
   helicopter, small plane (side), sailboat, rowboat.
2. Street & city (26): lamp post, traffic light, crosswalk, fire hydrant, bench, bin, mailbox, bus stop, phone booth, news stand,
   kiosk, ATM, vending machine, parking meter, manhole, street sign, billboard, shop fronts ×6 (bakery, flowers, market, cafe,
   pharmacy, toy shop), gas pump + canopy, construction cone/barrier, police tape, crowd barrier.
3. Home (40): sofa, armchair, coffee table, TV + stand, bookshelf, floor lamp, table lamp (soft glow, never a cone), dining table,
   chairs ×2, kitchen counter run, fridge, stove, sink, microwave, toaster, kettle, bed (single/double) with quilt that people lie
   UNDER, crib, wardrobe, desk + chair, nightstand, alarm clock, rug, curtains, window (day/night), door (open 0..1), stairs,
   bathtub, toilet, bathroom sink + mirror, washing machine, garage workbench, pegboard tools, shelves + paint cans, bucket,
   stool, cardboard box, vase, potted plants ×3, picture frames, wall calendar.
4. School & sports (28): classroom desk + chair, teacher desk, chalkboard, lockers, cafeteria table + bench, serving counter,
   tray, school bell, globe, books stack, backpack, soccer goal (2 posts + crossbar + net, perspective views), soccer ball,
   basketball hoop, basketball, bleachers, scoreboard, trophy, medal/ribbon, science-fair board, gym mats, rope, whistle,
   stopwatch, cones, jersey rack, water bottle, bench.
5. Shops & work (22): supermarket shelf, checkout + till, shopping cart, lottery terminal + ticket, bank counter, office desk +
   monitor, office chair, stock-exchange screen wall, trader desk, lab bench + coat, hospital bed, IV stand, monitor, doctor desk,
   reception desk, cash register, safe, server rack, TV studio camera, stage light rig, ladder, microphone stand.
6. Hand props (34): phone (flat/out), coin (heads/tails), banknote, wallet, ice cream, cupcake + candle, birthday cake, pancake
   stack, toast, cup, plate, notebook (open/closed), pencil, paper sheet, envelope/letter, newspaper, book, key + fob, ticket,
   magnifying glass, camera, umbrella, flashlight, toolbox, hammer, teddy bear, ball, balloon, gift box, sign board, megaphone,
   remote, glasses, cast + sling.
7. Nature & fair (16): trees ×3, bush, flowers, grass patch, pond, rocks, clouds, Ferris wheel (A-frame, equal cabins, cabin
   detail, broken state), carousel, fair tents, food stall, string lights, fence, picnic table.
8. Animals (10): dog, cat (sitting/walking), pigeon (flying/standing), duck, bird, horse, cow, fish, hamster, squirrel —
   real anatomy (tail from the rear, four legs, right joints).
## Backgrounds (separate track)
Master sets generated with an image model (Codex `image_generation`) from a fixed style prompt + our reference frame, then
cleaned (perspective, floor line, no text errors), with a MARKS file (floor_y, seats, tables, doors). Test first on kitchen,
classroom, main street; compare side by side with the code-drawn set before adopting.

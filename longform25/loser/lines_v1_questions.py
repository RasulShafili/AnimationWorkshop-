"""What If You Got 10x Stronger Every Time You Lost? — IFNation house format. Script v1, Claude 2026-12-20.
Our own story (Miko's martial-arts film = topic lane only: no dojo list, no characters/scenes copied).
NARRATION: THIRD PERSON ("Ben"), narrator N. Target ~1,400 words (~9:45). Owner: "surprise me with scenes".
HOOK (rule v2): SEEN first — Lily's 7th birthday in a backyard; Ben (17) loses an arm-wrestle to Lily (7), his face lands
in the cake. CUT: next morning, Ben holds a yellow school bus over his head with ONE hand, eating leftover cake with the
other; the kids inside wave. Questions: Q1 why the weakest boy lifts a bus (c02), Q2 why he loses on purpose (c03),
Q3 why the tiniest grandma in town is the only person he's afraid of (c04), Q4 what happened when he finally won (c07).
Promise: "forty million people will watch Ben win one fight. And lose everything."
RULE OF THE WORLD (never explained): every time Ben LOSES anything (a game, a race, a bet), he gets ten times stronger.
One WIN resets him to normal. Shown in-world only: a soft "thump" like a giant heartbeat, nearby things rattle, and
ROSIE'S big orange CALCULATOR WATCH that she uses as the counter (x10, x100 ... x10,000,000). NO bars over heads.
STRENGTH LADDER: x10 toothpaste through the wall · x100 fridge door · x1,000 Dad's car · x10,000 the bus ·
x100,000 frisbee into orbit · x1,000,000 · x10,000,000 (climax). Escalate the world: house → street → school → town →
sky → stadium.
BODY FORMS (owner): every person looks different — see loser/NOTES.md cast list (Tank round_big, Sticks lanky, Kip tiny
+ Kap huge twins, Granny Pim tiny hunched, Krusher huge, Dad belly, Lily tiny 7).
HEART OBJECT: Mom's small GLASS BIRD (Grandpa made it): "You're gentle. That's your strength." Plant c02 → c06 it cracks in
Ben's hand at Rosie's birthday → c08 glued back together, Ben holds it without breaking it.
SURPRISE SET PIECES: toothpaste through the wall into the neighbour's pool · the dog waits all night for a frisbee that
comes back from orbit · Granny Pim skips a stone that goes round the Earth and taps Ben's head 40 s later · Granny knits
with steel bars · the soap-bubble training at sunset · the falling scoreboard cube caught as gently as a bubble.
MIRROR: c01 Ben loses to Lily by accident, cake in his face, nobody claps → c08 rematch, Ben loses honestly, laughs,
everybody claps; a tiny thump — Rosie's watch: x10.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK 0:00-0:32 — Lily's 7th birthday, backyard, balloons; Ben vs tiny Lily, arm-wrestle on the picnic table.
# Lily slams his hand down; Ben's face lands in the cake. Kids laugh. CUT TO next morning: school bus stop — Ben holds the
# yellow bus over his head with one hand, eats a slice of the leftover cake with the other; kids inside wave from windows.
("c01", "c01_l1", "LILY", "I win! Again!"),
("c01", "c01_n1", "N", "Yesterday, a seven-year-old beat Ben at arm wrestling. So why is he holding a school bus today?"),
# Ben, in a boxing ring, lies flat on purpose; he winks at Rosie in the crowd
("c01", "c01_n2", "N", "Why does he lose on purpose?"),
# a tiny old woman with a cane walks past; Ben hides behind a lamppost, shaking
("c01", "c01_n3", "N", "Why is the smallest grandma in town the only person he is afraid of?"),
# ring lights, a black-gold robe, a crowd counter; Ben's hand raised — and Rosie's watch flips to 1
("c01", "c01_n4", "N", "Here's the thing. Every time Ben loses, he gets ten times stronger."),
("c01", "c01_n5", "N", "And what happened the day he finally won?"),
("c01", "c01_n6", "N", "By the end, forty million people will watch Ben win one fight. And lose everything."),

# c02 THREE WEEKS EARLIER — the weakest kid, the glass bird, the first loss 0:32-1:50
# school hallway: Ben pushed into a locker by nothing — the locker door swings and he falls in by himself
("c02", "c02_n1", "N", "Three weeks earlier. Ben is seventeen, and he has never won anything."),
("c02", "c02_n2", "N", "Not a race. Not a game. Not even rock, paper, scissors against himself."),
("c02", "c02_o1", "OMAR", "How did you lose to yourself?"),
("c02", "c02_b1", "BEN", "I picked wrong."),
# kitchen: Mom hands Ben a small glass bird; light through it on the table
("c02", "c02_n3", "N", "Mom keeps one glass bird on the windowsill. Grandpa made it. Nobody is allowed to touch it."),
("c02", "c02_m1", "MOM", "You can hold it. You're gentle. That's your strength."),
("c02", "c02_n4", "N", "Ben holds it like it's made of air. He puts it back very, very slowly."),
# breakfast: Rosie (14) vs Ben, rock-paper-scissors for the last waffle; she wins; THUMP — the cups rattle
("c02", "c02_n5", "N", "Then Rosie beats him at rock, paper, scissors for the last waffle. Something in his chest goes thump."),
# bathroom, next morning: Ben squeezes the toothpaste; it shoots through the wall; a hole; next door, a splash in a pool
("c02", "c02_n6", "N", "The next morning, he squeezes the toothpaste. It goes through the wall."),
("c02", "c02_n7", "N", "And into the neighbour's pool."),
("c02", "c02_r1", "ROSIE", "Mom! He shot the Hendersons!"),
# kitchen: the fridge door comes off in his hand; Ben holds it, frozen; Rosie stares, then slowly lifts her wrist —
# her big orange calculator watch
("c02", "c02_n8", "N", "He opens the fridge. The door stays in his hand. Rosie looks at him. Then at her calculator watch."),
("c02", "c02_r2", "ROSIE", "Lose something else. I want to check a theory."),
# Rosie wins a thumb war; THUMP; Ben lifts Dad's car with one hand to find the keys underneath; Dad holds his coffee still
("c02", "c02_n9", "N", "She beats him at a thumb war. Thump. Ten minutes later, Ben lifts Dad's car to look for the keys."),
("c02", "c02_d1", "DAD", "Put it down. Gently. Gently!"),
("c02", "c02_n10", "N", "Rosie does the math on her watch. Every time Ben loses, he gets ten times stronger."),
("c02", "c02_r3", "ROSIE", "You're the worst at everything. Which makes you the best."),

# c03 AT FIRST IT'S AMAZING — losing on purpose, the rivals 1:50-3:20
# Ben at the bus stop, bus waiting — he loses a staring contest with the neighbour's cat: thump; he carries the bus 100 m
# so the kids aren't late (= the hook, from a new angle)
("c03", "c03_n1", "N", "At first, it's amazing. Ben loses a staring contest to a cat. Thump. He carries the school bus to school."),
("c03", "c03_n2", "N", "A school bus weighs about eleven tonnes. Ben carries it like a pizza box."),
# park: Ben throws a frisbee for the neighbour's dog; it goes straight up, out of sight; the dog waits, tail wagging;
# night falls, the dog still waits; sunrise: the frisbee drops from the sky into the dog's mouth
("c03", "c03_n3", "N", "He throws a frisbee for the neighbour's dog. It goes up. And up. The dog waits all night."),
("c03", "c03_n4", "N", "In the morning, the frisbee comes back. The dog has never been happier."),
# hallway: Maya (camera) vs Ben, who can hold a sneeze longer; Ben sneezes first — THUMP; outside, the next sneeze blows
# every leaf off the big oak tree at once; a gardener stands in a pile of leaves
("c03", "c03_n4b", "N", "He loses a hold-your-sneeze contest to Maya. Thump. His next sneeze blows every leaf off the oak tree outside."),
("c03", "c03_y1", "MAYA", "Do it again. I wasn't recording."),
# school cafeteria: TANK (round, sumo-like, topknot) slams a tray: hot-dog eating contest; Ben stops after one bite
("c03", "c03_n5", "N", "Then Ben starts losing on purpose. He loses a hot-dog contest to Tank, who once ate a whole birthday cake for breakfast."),
("c03", "c03_n6", "N", "Ben eats one bite and raises a napkin."),
("c03", "c03_b1", "BEN", "I surrender. So full."),
# gym: limbo vs STICKS (lanky karate teen); Sticks slides under the bar at knee height; Ben walks into the bar on purpose
("c03", "c03_n7", "N", "He loses at limbo to Sticks, the tallest boy in school, who folds like a beach chair."),
# boxing club: the twins — tiny KIP and huge KAP; Ben steps up to KIP; Kip taps his nose; Ben falls like a tree
("c03", "c03_n8", "N", "He loses a boxing round to Kip, the smaller twin. Kip taps his nose. Ben falls over like a tree."),
("c03", "c03_n9", "N", "The whole gym laughs. Ben grins on the floor. Rosie's watch says: one million."),
# hallway: Maya films; kids call "Loser Ben!"; Ben smiles anyway
("c03", "c03_n10", "N", "The school gives him a new name. Loser Ben. He loves it."),
("c03", "c03_n11", "N", "Then it gets bigger."),

# c04 GRANNY PIM + THE TURN 3:20-4:30
# park, by the lake: a tiny hunched grandma in a cardigan knits with two STEEL BARS; GRANNY PIM; Ben jogs past
("c04", "c04_n1", "N", "In the park, a tiny grandma sits by the lake. She is knitting. With two steel bars."),
("c04", "c04_p1", "GRANNY PIM", "You lose like a winner, boy."),
("c04", "c04_b1", "BEN", "Sorry, what?"),
# she picks up a pebble, skips it across the lake — it never stops, skips into the horizon; Ben laughs; 40 seconds later
# the pebble taps the BACK of his head from the other direction
("c04", "c04_n2", "N", "She skips one stone across the lake. It doesn't stop. It skips over the horizon."),
("c04", "c04_n3", "N", "Forty seconds later, it taps Ben on the back of the head. From the other side of the world."),
("c04", "c04_n3b", "N", "Ben checks his head. Then the sky. Then the grandma. She is still knitting."),
("c04", "c04_p2", "GRANNY PIM", "Sixty years of losing bingo. You learn things."),
("c04", "c04_n4", "N", "Granny Pim has the same secret. She is the strongest person alive. She has lost three thousand games of bingo."),
("c04", "c04_p3", "GRANNY PIM", "Strength is easy. Soft is hard. Come back when you want to learn soft."),
("c04", "c04_b2", "BEN", "Soft is for losers."),
("c04", "c04_n5", "N", "Granny Pim laughs so hard, the bench cracks."),
("c04", "c04_n5b", "N", "Her cat watches from the bench. It has never lost a fight either."),
# main street, a wedding outside the bakery; a dog runs at the cake table; Ben stamps to stop it — the street ripples
# like a rug, the five-level wedding cake jumps and lands on the groom; the bride (stranger) frozen, then crying
("c04", "c04_n6", "N", "That afternoon, a dog runs at a wedding cake outside the bakery. Ben stamps his foot to scare it."),
("c04", "c04_n7", "N", "The whole street jumps like a rug. The cake jumps too. It lands on the groom."),
("c04", "c04_n8", "N", "The bride doesn't scream. She just looks at Ben. That is worse."),
("c04", "c04_n9", "N", "Ben didn't mean it. But for the first time, his strength hurt somebody who never even played."),

# c05 COST WAVE 1 — Omar's final 4:30-5:40
# stadium, night lights: Omar's soccer final, penalty shoot-out; Ben is on the team (sub); score tied; last kick = Ben
("c05", "c05_n1", "N", "Saturday is the city final. Omar is captain. Ben is the last player on the bench."),
# the other team: KAP, the huge twin, slams a penalty so hard the net shakes
("c05", "c05_n1b", "N", "The other team has Kap, the bigger twin. He kicks a ball like it owes him money."),
("c05", "c05_n2", "N", "It goes to penalties. Every kick goes in. And then the last kick is Ben's."),
("c05", "c05_o1", "OMAR", "Just aim. You've got this."),
# Ben looks at the goal; then at Rosie's watch in the crowd; he kicks the ball gently into the keeper's arms; THUMP
("c05", "c05_n3", "N", "Ben looks at the goal. Then he looks at Rosie's watch. Ten million is one loss away."),
("c05", "c05_n4", "N", "He kicks it softly. Straight into the keeper's arms."),
# the other team celebrates; Omar on his knees; then Omar sees Ben's face: a tiny smile
("c05", "c05_n5", "N", "The other team goes wild. Omar drops to his knees. Then he sees Ben's face."),
("c05", "c05_o2", "OMAR", "You smiled. You missed it, and you smiled."),
("c05", "c05_b1", "BEN", "It's not like that."),
("c05", "c05_o3", "OMAR", "Then what is it like?"),
("c05", "c05_n5b", "N", "Ben wants to say: ten million. He says nothing."),
# Omar walks off with his captain's armband in his hand; floodlights go off one by one
("c05", "c05_n6", "N", "Ben can't tell him. So Omar walks home alone, carrying the captain's armband like it weighs a tonne."),

# c06 COST WAVE 2 + LOW POINT + THE SOFT LESSON 5:40-7:05
# home: Ben can't touch anything — door handles in his pocket, the stair rail bent, a spoon folded; Mom hugs him, he holds
# his arms out stiff like a scarecrow
("c06", "c06_n1", "N", "Now Ben is too strong for his own house. Door handles come off. Spoons fold. Hugs are dangerous."),
("c06", "c06_n2", "N", "When Mom hugs him, he stands like a scarecrow. Arms out. Not breathing."),
# kitchen, mornings: Dad hands Ben one egg; it explodes; egg on the ceiling; Dad, egg on his glasses, hands him another
("c06", "c06_n2b", "N", "Dad tries to help. Every morning, he hands Ben one egg. Every morning, breakfast ends up on the ceiling."),
("c06", "c06_d1", "DAD", "Tomorrow. We try again."),
# Rosie's 15th birthday, kitchen; Rosie hands him the glass bird to put on the cake table; his fingers close a tiny bit —
# CRACK; a crack runs through one glass wing
("c06", "c06_n3", "N", "At Rosie's birthday, she hands him Mom's glass bird. Just for one second."),
("c06", "c06_n4", "N", "Crack. A thin line runs through one glass wing."),
("c06", "c06_r1", "ROSIE", "You don't even hug me anymore."),
("c06", "c06_b1", "BEN", "I can't. I'll break you."),
# LOW POINT: night, the backyard; Ben sleeps in a tent made of steel beams because the bed broke; looks at the lit
# kitchen window where his family eats; he holds a feather in his palm and doesn't dare close his hand
("c06", "c06_n5", "N", "That night, Ben sleeps in the backyard, in a tent made of steel beams. His bed broke."),
("c06", "c06_n6", "N", "He holds a feather in his open hand. He doesn't dare close his fingers."),
# park at sunset: Ben finds Granny Pim with a bubble wand; hundreds of soap bubbles in the golden light
("c06", "c06_n7", "N", "In the morning, he goes back to the lake. Granny Pim is blowing soap bubbles."),
("c06", "c06_p1", "GRANNY PIM", "Catch one. Don't pop it."),
("c06", "c06_n8", "N", "A soap bubble's wall is hundreds of times thinner than a hair. Ben pops the first one before it touches him."),
("c06", "c06_n9", "N", "And the next ninety-nine. All day. Until the sun goes down."),
# golden sunset: one bubble lands on Ben's fingertip and stays; Granny Pim nods
("c06", "c06_n10", "N", "Bubble one hundred lands on his fingertip. And stays."),
("c06", "c06_p2", "GRANNY PIM", "There. Now you're strong."),

# c07 CLIMAX — Krusher, the falling cube, the first win 7:05-8:55
# TV: news desk; promo of KRUSHER (huge, black-gold robe); "KRUSHER vs LOSER BEN — LIVE" ; viewer counter 40,000,000
("c07", "c07_nw1", "NEWS", "Tonight, live. The world champion against the internet's favourite loser."),
("c07", "c07_n1", "N", "Krusher has won ninety-nine fights. He wants Ben for number one hundred, live, in front of the whole world."),
# Krusher's entrance: smoke, lights; he walks out carrying his own car over his shoulder like a gym bag
("c07", "c07_n1b", "N", "Krusher walks in carrying his own car like a gym bag. The crowd loses its mind."),
("c07", "c07_n2", "N", "Ben only says yes for one reason. If he loses tonight, he'll be ten million times stronger."),
# stadium ring, lights; Rosie front row with her watch; Mom, Dad; Granny Pim knitting in row 2; Omar NOT there (empty seat)
# Krusher swings; Ben gets ready to fall
("c07", "c07_n3", "N", "The bell rings. Krusher swings. Ben gets ready to fall."),
# CRACK above: the giant LED scoreboard cube tears loose from one cable; it swings, then drops toward the front row — Rosie
("c07", "c07_n4", "N", "Then something snaps above the ring. The giant scoreboard tears loose. And it falls toward the front row."),
("c07", "c07_n5", "N", "Toward Rosie."),
("c07", "c07_b2", "BEN", "Rosie!"),
# Ben jumps — the ring floor cracks; he is under the cube with both hands up; slow motion
("c07", "c07_n6", "N", "Ben jumps. If he catches it hard, it explodes into a thousand pieces over the crowd."),
# INSERT: the bubble on his fingertip (flashback, gold)
("c07", "c07_n7", "N", "So he catches it like a soap bubble."),
# Ben holds the cube above the crowd, arms shaking, the cube not even cracked; the crowd under it can't get out — stuck
("c07", "c07_n8", "N", "The cube stops. Not one crack. But there are still forty people under it, and Ben can't let go."),
# from the entrance: Omar runs down the stairs, lifting kids out, pulling the seats clear, Rosie last
("c07", "c07_n9", "N", "Then someone runs down the stairs. Omar. He pulls them out, one by one. Rosie last."),
("c07", "c07_o1", "OMAR", "Clear! Put it down, captain."),
# Ben sets the cube down as softly as a feather; silence; then the stadium roars
("c07", "c07_n10", "N", "Ben puts it down like a feather. The stadium is silent. Then forty million people scream."),
# back in the ring: Krusher, sweating, grins
("c07", "c07_k1", "KRUSHER", "Go on, kid. Lose to me. Keep your power."),
# Ben looks at Rosie; at Omar; at his hands
("c07", "c07_n11", "N", "Ben looks at his sister. At his best friend. At his own two hands."),
("c07", "c07_b3", "BEN", "Not this time."),
# one finger taps Krusher's chest — gently; Krusher slides softly across the ring, sits down on his own stool, blinking
("c07", "c07_n12", "N", "He taps Krusher on the chest with one finger. Softly. Krusher slides across the ring and sits down on his own stool."),
# CLOSE: Rosie's watch — 10,000,000 → 1; Ben's knees wobble; he laughs
("c07", "c07_n13", "N", "Ben wins. The first win of his life. And on Rosie's watch, ten million turns into one."),
("c07", "c07_n14", "N", "He's just Ben again. He has never felt stronger."),

# c08 RESOLUTION + MIRROR 8:55-9:45
# kitchen: Ben and Mom glue the glass bird, the crack shows like a gold line; Ben holds it in his palm, steady
("c08", "c08_n1", "N", "Now, Ben and Mom glue the glass bird back together. You can still see the crack. Mom says that's the best part."),
# hug: Rosie runs at Ben; a real hug, arms around her, lifts her off the floor normally
("c08", "c08_n2", "N", "He hugs Rosie properly. She complains the whole time. She doesn't let go."),
# soccer field: Omar's team rematch; Ben on the bench as water boy; Omar scores; points at Ben
("c08", "c08_n3", "N", "Omar's team gets a rematch. Ben carries the water bottles. Omar scores and points at the bench."),
# park: Granny Pim loses at bingo again, on purpose, and winks
("c08", "c08_n4", "N", "Granny Pim still loses at bingo every Tuesday. On purpose."),
# MIRROR: same backyard, same picnic table, Lily's rematch; Ben loses honestly, laughs, face in a cupcake; everyone claps
("c08", "c08_l1", "LILY", "Rematch! Loser buys cake!"),
("c08", "c08_n5", "N", "And when Lily wants a rematch, Ben loses. Honestly. Face first into a cupcake. This time, everybody claps."),
# tiny THUMP; the cups rattle; Rosie looks at her watch: x10; Ben and Rosie look at each other, grinning
("c08", "c08_n6", "N", "Then, very quietly, something in his chest goes thump. Rosie checks her watch. Times ten."),
("c08", "c08_n7", "N", "So would you lose a thousand times to become the strongest person alive?"),
]

"""What If You Got 10x Stronger Every Time You Lost? — IFNation house look, MIKO-STYLE narration. Script v2, Claude 2026-12-20.
(v1 with spoken hook questions = lines_v1_questions.py — owner: questions feel like spoilers → Miko style.)
NARRATION: SECOND PERSON ("you" = Ben, blue hoodie), present tense, warm and slow, small concrete details, a soft joke in
most paragraphs. Side characters call him Ben / "Loser Ben". Target ~1,350 words.
HOOK (Miko style, no spoken questions): COLD OPEN inside the climax — stadium, lights, Krusher's punch coming, 40 million
watching, everyone flinches except you. One PROPHECY line (premise + ending, without the how), then "three weeks
earlier". The climax c07 returns to the exact cold-open frame ("And that's how you got here.").
Each chapter ends on a small cliffhanger line (open loop into the next chapter).
RULE OF THE WORLD (never explained): every loss → ten times stronger; one win → back to normal. Shown only in-world: a
soft "thump" like a giant heartbeat, things rattle, ROSIE'S big orange CALCULATOR WATCH is the counter. NO bars over heads.
STRENGTH LADDER: x10 toothpaste through the wall · x100 fridge door · x1,000 Dad's car · x10,000 the bus · x100,000
frisbee to orbit · x1,000,000 sneeze strips the oak · x10,000,000 (climax). World: house → street → school → town → sky → stadium.
BODY FORMS (owner): everyone different — Tank round_big, Sticks lanky, Kip tiny + Kap huge twins, Granny Pim tiny hunched,
Krusher huge, Dad belly, Lily tiny 7, crowd in 6 builds. HEART OBJECT: Mom's small GLASS BIRD ("You're gentle. That's
your strength.") plant c02 → cracks c06 → glued c08, held safely.
SURPRISE SET PIECES: toothpaste into the neighbour's pool · the dog waits all night for a frisbee from orbit · one sneeze
strips the oak · Granny Pim knits with steel bars, her skipped stone goes round the Earth and taps you 40 s later · the
street ripples like a rug, the wedding cake lands on the groom · eggs on the ceiling · Krusher carries his car like a gym
bag · soap-bubble training at sunset · the falling scoreboard caught like a bubble.
MIRROR: c02 Lily's party, you lose by accident, cake in your face, everyone laughs → c08 rematch, you lose honestly,
cupcake, everyone claps; tiny thump — Rosie's watch: x10.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN 0:00-0:30 — stadium, night, LIVE; KRUSHER (huge, black-gold robe) mid-swing at you in the ring;
# slow motion; the front rows flinch, eyes shut; you don't move. Lights, cameras, a counter: 40,000,000 WATCHING.
("c01", "c01_n1", "N", "That punch could knock over a truck. Forty million people are watching it come. Every one of them flinches."),
("c01", "c01_n2", "N", "Except you."),
# CLOSE: your face, calm, almost bored; in the front row Rosie (pink hoodie) checks a big orange calculator watch
("c01", "c01_n3", "N", "You're seventeen. You have never won anything in your life. Not one game. Not one race. Not once."),
("c01", "c01_n4", "N", "And every time you lose, you get ten times stronger."),
# the punch lands on your cheek — nothing happens; your hair moves a little; Krusher's eyes go wide
("c01", "c01_n5", "N", "Tonight, for the first time, you might have to win. And winning will cost you everything."),
# whoosh — rewind; the stadium blurs back into a sunny backyard with balloons
("c01", "c01_n6", "N", "Three weeks earlier, you lose to a seven-year-old."),

# c02 THE WORST AT EVERYTHING — Lily's party, the glass bird, the first thump 0:30-1:55
# backyard birthday: picnic table, balloons; LILY (7, tiny, pigtails) vs you, arm wrestle; she slams your hand down;
# your face lands in the birthday cake; the kids laugh
("c02", "c02_l1", "LILY", "I win! Again!"),
("c02", "c02_n1", "N", "Lily is turning seven. She has beaten you four times today. The last time, your face lands in her cake."),
# quick warm montage of losses: little you at five losing the egg-and-spoon race (the egg overtakes you), you at ten
# losing at musical chairs to a dog
("c02", "c02_n2", "N", "It's always been like this. At five, you lost the egg-and-spoon race. To the egg."),
("c02", "c02_n3", "N", "At ten, you lost musical chairs to a dog. The dog didn't even want the chair."),
("c02", "c02_o1", "OMAR", "You're not unlucky. You're a professional."),
("c02", "c02_n4", "N", "That's Omar. Best friend since nursery. He has watched you lose at everything, and he has never once left early."),
# kitchen, golden light through a small glass bird on the windowsill; Mom lets you hold it
("c02", "c02_n5", "N", "Mom keeps a tiny glass bird on the kitchen windowsill. Grandpa made it. Nobody is allowed to touch it."),
("c02", "c02_m1", "MOM", "You can hold it. You're gentle. That's your strength."),
("c02", "c02_n6", "N", "You hold it like it's made of air. You put it back so slowly that the kettle boils twice."),
# breakfast: Rosie (14) vs you, rock-paper-scissors for the last waffle; she wins; a deep THUMP; the cups rattle
("c02", "c02_n7", "N", "Then your sister Rosie beats you at rock, paper, scissors for the last waffle. Something in your chest goes thump."),
# bathroom, next morning: you squeeze the toothpaste; it shoots through the tiles; a hole; next door, a splash in a pool
("c02", "c02_n8", "N", "The next morning, you squeeze the toothpaste. It goes through the wall."),
("c02", "c02_n9", "N", "And into the neighbour's pool."),
("c02", "c02_r1", "ROSIE", "Mom! He shot the Hendersons!"),
# the fridge door stays in your hand; Rosie slowly lifts her wrist — her big orange calculator watch
("c02", "c02_n10", "N", "You open the fridge. The door stays in your hand. Rosie looks at the door. Then at her calculator watch."),
("c02", "c02_r2", "ROSIE", "Lose something else. I want to check a theory."),
# thumb war, she wins; THUMP; you lift Dad's car with one hand to find his keys; Dad holds his coffee very still
("c02", "c02_n11", "N", "She beats you at a thumb war. Thump. Ten minutes later, you lift Dad's car to look for his keys."),
("c02", "c02_d1", "DAD", "Put it down. Gently. Gently!"),
("c02", "c02_n12", "N", "Rosie does the math. Every loss, ten times stronger. And you have a lot of losing left in you."),

# c03 LOSING ON PURPOSE — the bus, the frisbee, the rivals 1:55-3:20
# bus stop: you lose a staring contest to the neighbour's cat; thump; you carry the yellow school bus to school on one
# hand, kids waving from the windows
("c03", "c03_n1", "N", "At first, it's the best thing that has ever happened to you. You lose a staring contest to a cat. Thump."),
("c03", "c03_n2", "N", "A school bus weighs about eleven tonnes. That morning, you carry it to school like a pizza box."),
# park: frisbee straight up out of sight; the dog waits; night; dawn — the frisbee drops into the dog's mouth
("c03", "c03_n3", "N", "You throw a frisbee for the neighbour's dog. It goes up. And up. The dog waits all night."),
("c03", "c03_n4", "N", "At sunrise, the frisbee comes back down. The dog has never been prouder of anyone."),
# cafeteria: TANK (round, topknot, red tank top) — hot-dog contest; you take one bite and raise a napkin
("c03", "c03_n5", "N", "So you start losing on purpose. A hot-dog contest against Tank, who once ate a wedding cake as a snack."),
("c03", "c03_b1", "BEN", "One bite. I surrender."),
# gym: limbo vs STICKS (lanky, folds like a beach chair); you walk straight into the bar
("c03", "c03_n6", "N", "Limbo against Sticks, the tallest boy in school, who folds like a beach chair. You walk straight into the bar."),
# boxing club: tiny KIP taps your nose; you fall like a tree; his huge twin KAP catches you with one arm
("c03", "c03_n7", "N", "A boxing round against Kip, the smaller twin. He taps your nose. You fall like a tree. His giant brother catches you."),
# hallway: Maya (camera) — hold-your-sneeze contest; you sneeze first; thump; outside, one sneeze strips every leaf off the oak
("c03", "c03_n8", "N", "You lose a hold-your-sneeze contest to Maya. Thump. Your next sneeze blows every leaf off the oak tree outside."),
("c03", "c03_y1", "MAYA", "Again. I wasn't recording."),
# hallway, kids chanting LOSER BEN; you grin; Rosie's watch: 1,000,000
("c03", "c03_n9", "N", "The school gives you a new name. Loser Ben. You love it. Rosie's watch says one million."),
("c03", "c03_n10", "N", "And then, in the park, you meet the only person in town who isn't impressed."),

# c04 GRANNY PIM + THE TURN 3:20-4:35
# park bench by the lake: tiny hunched grandma, grey bun, cardigan — knitting with two STEEL BARS; her cat beside her
("c04", "c04_n1", "N", "She is very small. She is very old. And she is knitting a scarf with two steel bars."),
("c04", "c04_p1", "GRANNY PIM", "You lose like a winner, boy."),
("c04", "c04_b1", "BEN", "Sorry. What?"),
# she skips one pebble across the lake — it keeps skipping over the horizon; 40 s later it taps the back of your head
("c04", "c04_n2", "N", "She skips one stone across the lake. It doesn't stop. It skips right over the horizon."),
("c04", "c04_n3", "N", "Forty seconds later, something taps you on the back of the head. The same stone. From the other side of the world."),
("c04", "c04_p2", "GRANNY PIM", "Sixty years of losing at bingo. You pick things up."),
("c04", "c04_n4", "N", "Granny Pim has the same secret. She is the strongest person alive. Her cat hasn't lost a fight either."),
("c04", "c04_p3", "GRANNY PIM", "Strong is easy. Soft is hard. Come back when you want to learn soft."),
("c04", "c04_b2", "BEN", "Soft is for losers."),
("c04", "c04_n5", "N", "She laughs so hard, the bench cracks in half."),
# main street, a wedding outside the bakery: a dog runs at the five-level cake; you stamp to scare it — the street
# ripples like a rug, the cake jumps and lands on the groom; the bride (a stranger) just looks at you
("c04", "c04_n6", "N", "That afternoon, a dog runs at a wedding cake outside the bakery. You stamp your foot to scare it away."),
("c04", "c04_n7", "N", "The whole street jumps like a rug. The cake jumps too. It lands on the groom."),
("c04", "c04_n8", "N", "The bride doesn't scream. She just looks at you. That's worse."),
("c04", "c04_n9", "N", "For the first time, your strength hurt someone who wasn't even playing. It won't be the last."),

# c05 COST WAVE 1 — Omar's final 4:35-5:45
# stadium, night lights: the city final; Omar = captain; you on the bench; the other team has KAP (huge twin)
("c05", "c05_n1", "N", "Saturday is the city final. Omar is captain. You are the last name on the bench."),
("c05", "c05_n2", "N", "It goes to penalties. Every kick goes in. Then it's your turn, and the whole stadium goes quiet."),
("c05", "c05_o1", "OMAR", "Just aim. You've got this."),
# you look at the goal; then at Rosie's watch in the stands: 1,000,000 → one loss from 10,000,000
("c05", "c05_n3", "N", "You look at the goal. Then you look at Rosie's watch. Ten million is one loss away."),
("c05", "c05_n4", "N", "So you kick it softly. Straight into the keeper's arms."),
# the other team piles on; Omar on his knees; then he sees your face: a tiny smile
("c05", "c05_n5", "N", "The other team goes wild. Omar drops to his knees. And then he sees your face."),
("c05", "c05_o2", "OMAR", "You smiled. You missed, and you smiled."),
("c05", "c05_b1", "BEN", "It's not like that."),
("c05", "c05_o3", "OMAR", "Then what is it like?"),
("c05", "c05_n6", "N", "You want to say: ten million. You say nothing."),
# Omar walks off with the captain's armband in his hand; the floodlights go off one by one
("c05", "c05_n7", "N", "For the first time since nursery, Omar leaves early."),

# c06 COST WAVE 2 + LOW POINT + THE SOFT LESSON 5:45-7:10
# home: door handles in your pocket, the stair rail bent, a spoon folded; Mom hugs you — arms out like a scarecrow
("c06", "c06_n1", "N", "Now your own house is made of paper. Door handles come off. Spoons fold. Hugs are the scariest part of the day."),
("c06", "c06_n2", "N", "When Mom hugs you, you stand like a scarecrow. Arms out. Not breathing."),
# Dad hands you one egg every morning; it bursts; egg on the ceiling; Dad, egg on his glasses, hands you another
("c06", "c06_n3", "N", "Dad tries to help. Every morning, he hands you one egg. Every morning, breakfast ends up on the ceiling."),
("c06", "c06_d1", "DAD", "Tomorrow. We try again."),
# Rosie's 15th birthday: she hands you the glass bird for one second; CRACK — a thin line through one wing
("c06", "c06_n4", "N", "At Rosie's birthday, she hands you Mom's glass bird. Just for one second."),
("c06", "c06_n5", "N", "Crack. A thin line runs through one glass wing."),
("c06", "c06_r1", "ROSIE", "You don't even hug me anymore."),
("c06", "c06_b1", "BEN", "I can't. I'll break you."),
# LOW POINT: night, backyard; you sleep in a tent made of steel beams; through the window your family eats;
# a feather in your open palm — you don't dare close your hand
("c06", "c06_n6", "N", "That night, you sleep in the backyard, in a tent made of steel beams. Through the window, your family eats without you."),
("c06", "c06_n7", "N", "You hold a feather in your open hand. You don't dare close your fingers."),
# park, sunset: Granny Pim with a bubble wand, hundreds of soap bubbles in golden light
("c06", "c06_n8", "N", "In the morning, you go back to the lake. Granny Pim is blowing soap bubbles."),
("c06", "c06_p1", "GRANNY PIM", "Catch one. Don't pop it."),
("c06", "c06_n9", "N", "A soap bubble's wall is hundreds of times thinner than a hair. You pop the first one before it even touches you."),
("c06", "c06_n10", "N", "And the next ninety-nine. All day. Until the sun goes down."),
("c06", "c06_n11", "N", "Bubble one hundred lands on your fingertip. And stays."),
("c06", "c06_p2", "GRANNY PIM", "There. Now you're strong."),
# the TV in Granny's window: a promo — KRUSHER vs LOSER BEN, LIVE
("c06", "c06_n12", "N", "Behind her, a TV in a shop window flashes your face. And next to it, the biggest man you have ever seen."),

# c07 CLIMAX — back to the cold open, the falling cube, the first win 7:10-8:55
("c07", "c07_nw1", "NEWS", "Tonight, live. The world champion against the internet's favourite loser."),
("c07", "c07_n1", "N", "Krusher has won ninety-nine fights. You are number one hundred. He walks in carrying his own car like a gym bag."),
("c07", "c07_n2", "N", "You only said yes for one reason. Lose tonight, and you'll be ten million times stronger."),
# EXACT cold-open frame: Krusher's punch, the crowd flinches, you don't — the punch lands, nothing moves
("c07", "c07_n3", "N", "And that's how you got here. The punch lands. Your hair moves a little. That's all."),
("c07", "c07_n4", "N", "You get ready to fall. Then something snaps above the ring."),
# the giant LED scoreboard cube tears loose from its cables and drops toward the front row — Rosie
("c07", "c07_n5", "N", "The giant scoreboard tears loose. It falls toward the front row. Toward Rosie."),
("c07", "c07_b2", "BEN", "Rosie!"),
# you jump; the ring floor cracks; slow motion; INSERT gold flashback: the bubble on your fingertip
("c07", "c07_n6", "N", "You jump. Catch it hard, and it explodes over the crowd. So you catch it like a soap bubble."),
# you hold the cube above the crowd, arms shaking, not one crack; people under it are trapped
("c07", "c07_n7", "N", "It stops. Not one crack. But forty people are trapped under it, and you can't let go."),
# from the entrance: Omar runs down the stairs and pulls them out one by one, Rosie last
("c07", "c07_n8", "N", "Then someone runs down the stairs. Omar. He came after all. He pulls them out, one by one. Rosie last."),
("c07", "c07_o1", "OMAR", "Clear! Put it down, captain."),
# you set the cube down like a feather; silence; then the stadium roars
("c07", "c07_n9", "N", "You put it down like a feather. Silence. Then forty million people scream at once."),
("c07", "c07_k1", "KRUSHER", "Go on, kid. Lose to me. Keep your power."),
("c07", "c07_n10", "N", "You look at your sister. At your best friend. At your own two hands."),
("c07", "c07_b3", "BEN", "Not this time."),
# one finger taps Krusher's chest — gently; he slides across the ring and sits on his own stool, blinking
("c07", "c07_n11", "N", "You tap Krusher on the chest with one finger. Softly. He slides across the ring and sits down on his own stool."),
# CLOSE: Rosie's watch — 10,000,000 → 1; your knees wobble; you laugh
("c07", "c07_n12", "N", "You win. The first win of your life. On Rosie's watch, ten million turns into one."),
("c07", "c07_n13", "N", "You're just you again. You have never felt stronger."),

# c08 RESOLUTION + MIRROR 8:55-9:45
# kitchen: you and Mom glue the glass bird; the crack shows like a gold line; it sits safely in your palm
("c08", "c08_n1", "N", "Now, you and Mom glue the glass bird back together. You can still see the crack. Mom says that's the best part."),
# a real hug: Rosie runs at you, you lift her off the floor, normally
("c08", "c08_n2", "N", "You hug Rosie properly. She complains the whole time. She doesn't let go."),
# soccer field rematch: you carry the water bottles; Omar scores and points at the bench
("c08", "c08_n3", "N", "Omar's team gets a rematch. You carry the water bottles. Omar scores, and points at the bench."),
# park: Granny Pim loses at bingo again, on purpose, and winks
("c08", "c08_n4", "N", "Granny Pim still loses at bingo every Tuesday. On purpose. She winks at you every time."),
# MIRROR: same backyard, same picnic table — Lily's rematch; you lose honestly, face in a cupcake; everyone claps
("c08", "c08_l1", "LILY", "Rematch! Loser buys cake!"),
("c08", "c08_n5", "N", "And when Lily wants a rematch, you lose. Honestly. Face first into a cupcake. This time, everybody claps."),
# tiny THUMP; the cups rattle; Rosie checks her watch: x10; you and Rosie look at each other, grinning
("c08", "c08_n6", "N", "Then, very quietly, something in your chest goes thump. Rosie checks her watch. Times ten."),
("c08", "c08_n7", "N", "So would you lose a thousand times to become the strongest person alive?"),
]

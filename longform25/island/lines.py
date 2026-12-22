"""What If You Had Infinite IQ on a Deserted Island? — IFNation house look, Miko-style narration. Script v1, Claude 2026-12-21.
Topic from outlier scan research/outliers_2026-12-21.txt ("Infinite IQ in X" cluster, Deserted Island 2.3M = 55x median).
Own story, own cast, no scene copied.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, blue hoodie), present tense, warm, small concrete jokes.
HOOK v3: cold open inside the climax (volcano, one raft, ninety seconds) + ONE prophecy line + "Forty days earlier".
RETENTION (Studio 2026-12-21: hidden lost 70 % in the first 2 min): shipwreck by 1:10, island by 1:30, a new invention every 10–15 s in c03.
POWER: Ben has always had infinite IQ (never explained). Shown by: glowing blue thought lines / formulas around his head.
LADDER (world transforms): beach → camp → treehouse → windmill + electricity → zipline → BEN CITY (cinema, showers,
ice cream machine) → radio → dam → volcano. Each a big new image.
CAST (different builds, mixed skin): BEN 17 · OMAR best friend (round, glasses, snacks) · ROSIE sister 14 (pigtails) ·
TANK football captain (huge) · MIA quiet map-drawer (innocent crush: she is the only one not impressed) ·
MS. PARK teacher (broken ankle, sits on a crate) · KAI old castaway (22 years, white beard AND white hair, a carved chair).
HEART OBJECT: Rosie's PAPER BOAT (one every birthday) — plant c02, she leaves #15 at the low point c06, its fold saves
everyone in c07, Ben folds one himself in c08.
TURN 40 %: Ben's dam kills the garden of Kai, a stranger. COST: Omar (lie about the radio, "your idea is dumb") → Rosie
(forgot her birthday). LOW POINT 70 %: Ben City lit up and empty. CLIMAX: return to cold-open frame. Decisive line
"I stay. Take my seat." Friend + sister complete the act (Omar's slow boat + Rosie's fold).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN 0:00-0:30 — black smoke, red sky; volcano erupting behind a jungle; a beach; 31 kids + teacher on crate
# + old Kai; ONE bamboo raft at the waterline; a carved countdown on a board: 90; every face turns to you (blue formulas round your head)
("c01", "c01_n1", "N", "The volcano has been asleep for six hundred years. It wakes up at twelve minutes past four."),
("c01", "c01_n2", "N", "Thirty-one kids on a beach. One raft. Ninety seconds. And every one of them is looking at you."),
# CLOSE: your eyes; glowing blue arcs = every falling rock's path, calculated
("c01", "c01_n3", "N", "You already know where every burning rock will land. You worked it out twice, for fun."),
("c01", "c01_n4", "N", "Your IQ is infinite. In forty days, you'll build a whole city out of sticks and coconuts."),
("c01", "c01_n5", "N", "And on day forty, you will find the one problem you can't solve."),
# whoosh rewind: the red sky turns blue; a white ferry on a calm sea
("c01", "c01_n6", "N", "Forty days earlier, you're seasick."),

# c02 THE WRECK 0:30-1:35 — ferry deck, class trip banner; you read a thick ENGINE MANUAL; classmates take selfies
("c02", "c02_n1", "N", "Class trip. One ferry, thirty-one students, one teacher. And you, reading the engine manual for fun."),
("c02", "c02_b1", "BEN", "The left engine is lying."),
("c02", "c02_n2", "N", "Nobody listens. Nobody ever listens. In first grade, you corrected the maths teacher. She cried."),
# OMAR at the rail, pointing, a bag of crisps
("c02", "c02_o1", "OMAR", "Bro. Dolphins."),
("c02", "c02_n3", "N", "That's Omar. Best friend since nursery. He thinks you're a normal person. He's the only one."),
# ROSIE sits down next to you, folds a paper boat from a page of her notebook, puts it on your manual
("c02", "c02_n4", "N", "Your little sister Rosie is on the trip too. Every birthday, she folds you a paper boat. You've kept all fourteen."),
("c02", "c02_r1", "ROSIE", "Don't calculate it. Just keep it."),
# BANG — black smoke from the left engine; the sky goes green-grey; a wall of rain
("c02", "c02_n5", "N", "At twenty to four, the left engine stops lying. It explodes."),
# storm, ferry tilting, kids grabbing orange life jackets from a box; blue formulas flash: 30 jackets / 32 people
("c02", "c02_n6", "N", "The storm comes sideways. You count the life jackets in half a second. Thirty. There are thirty-two of you."),
("c02", "c02_n7", "N", "So you give yours to Omar. You don't even do the maths on that one."),
# morning: white beach, palm trees, wreck on the reef; kids lying on the sand; MS. PARK on a crate, ankle in a splint
("c02", "c02_n8", "N", "Morning. White sand. Thirty-one kids, one teacher with a broken ankle, and no way home."),
("c02", "c02_p1", "MS. PARK", "Nobody panic. Ben. You're in charge."),
("c02", "c02_n9", "N", "For the first time in your life, people are listening to you."),

# c03 BEN CITY 1:35-3:15 — fast escalation, a new big image every 10-15 s
# Omar's glasses focus sunlight on dry coconut hair — fire; Omar squints, blind
("c03", "c03_n1", "N", "At first, it's amazing. Before lunch, you make fire with Omar's glasses."),
("c03", "c03_o1", "OMAR", "I can't see the fire."),
("c03", "c03_n2", "N", "He can't see anything. But it's warm."),
# a plastic sheet over a pit, a stone in the middle, drops running into a coconut shell
("c03", "c03_n3", "N", "People can only last about three days without water. You have drinking water by sunset."),
("c03", "c03_n4", "N", "A sheet of plastic over a hole in the sand. The sun lifts the water out of the sea and leaves the salt behind."),
# treehouse in a giant tree; a crab clamps a string = doorbell, it rings a shell
("c03", "c03_n5", "N", "Day three: a treehouse with a doorbell. The doorbell is a crab."),
# windmill from a ferry seat and the wreck's propeller; light bulbs on a string; a parrot stares at a bulb
("c03", "c03_n6", "N", "By day seven, there's a windmill made from a ferry seat. Now the island has electricity, and one very confused parrot."),
# zipline from a hill to the beach; TANK (huge) flying down screaming
("c03", "c03_n7", "N", "Then a zipline from the hill to the beach. Tank, the football captain, goes first. He screams like a kettle."),
("c03", "c03_t1", "TANK", "Again!"),
# wide: bamboo houses, cinema screen made of a sail, hot showers, an ice cream machine; Omar pedals a bike that drives it
("c03", "c03_n8", "N", "Day nineteen: hot showers, a bamboo cinema and an ice cream machine. It runs on coconut milk and Omar, pedalling."),
# kids put a crown on your head: the ferry's steering wheel; a carved sign BEN CITY
("c03", "c03_n9", "N", "The kids call it Ben City. They make you a crown out of the ferry's steering wheel."),
# MIA (dark curly hair, sketchbook) on a rock drawing a map, not clapping
("c03", "c03_n10", "N", "Only Mia doesn't clap. Mia draws maps. She has never once been impressed by you."),
("c03", "c03_m1", "MIA", "It's very nice. Where's the way home?"),
("c03", "c03_n11", "N", "Nobody has asked that in nineteen days. Not even you."),
# night: from the treehouse you see a thin line of smoke on the far side of the island
("c03", "c03_n12", "N", "That night, you see smoke on the other side of the island. Somebody else lives here."),

# c04 KAI + THE TURN 3:15-4:30
# a hut in a green valley; tomato garden; KAI (white hair + white beard, patched shirt) on a beautiful carved chair
("c04", "c04_n1", "N", "His name is Kai. He has been here for twenty-two years. His beard has its own weather."),
("c04", "c04_k1", "KAI", "A city in three weeks? I built a chair."),
("c04", "c04_n2", "N", "It's a very good chair."),
("c04", "c04_n2b", "N", "On the back of it, Kai has scratched one line for every day. Eight thousand of them."),
("c04", "c04_k2", "KAI", "The island has one rule. Don't take more than it gives."),
("c04", "c04_b1", "BEN", "Rules are for slow people."),
# Ben City needs more water: you and the kids build a dam of logs and stones across the river; the lake rises
("c04", "c04_n3", "N", "Ben City needs more water. So you build a dam across the only river."),
# night: ice cream machine running; Kai's valley: the river bed goes dry, fish flapping, tomatoes wilting
("c04", "c04_n4", "N", "The ice cream machine runs all night. On Kai's side of the island, the river goes quiet."),
("c04", "c04_n5", "N", "In the morning, Kai's garden is dust. Twenty-two years of tomatoes."),
("c04", "c04_n6", "N", "Kai doesn't shout. He picks up one dry tomato and puts it in his pocket."),
("c04", "c04_n7", "N", "Your genius just hurt someone who never asked for it. And it's going to get worse."),

# c05 THE LIE + COST WAVE 1 (Omar) 4:30-5:50
# the radio: the ferry's engine block, a coconut full of copper wire, an aerial up the tallest palm
("c05", "c05_n1", "N", "Day twenty-six. You build a radio from the ferry's engine and a coconut full of copper wire."),
("c05", "c05_n2", "N", "A ship answers. Storm season has started. No boat can come for sixty days."),
# you look down at the beach: kids dancing in the cinema light
("c05", "c05_n3", "N", "You look down at the beach. Thirty-one kids are dancing. They think rescue is tomorrow."),
("c05", "c05_n4", "N", "So you lie. Into a loudspeaker made of a traffic cone."),
("c05", "c05_b1", "BEN", "Ship's coming. Ten days."),
# cheering; Omar does not cheer; he looks at you
("c05", "c05_n5", "N", "Omar knows your lying face. It's your normal face, but with blinking."),
("c05", "c05_o1", "OMAR", "Tell them the truth."),
("c05", "c05_b2", "BEN", "They can't handle it."),
("c05", "c05_o2", "OMAR", "You mean you can't."),
# Omar draws in the sand: one big boat, everyone building it together
("c05", "c05_n6", "N", "Omar has an idea. Everyone builds one big boat together. Slow. Simple. Safe."),
("c05", "c05_b3", "BEN", "Your idea is dumb."),
("c05", "c05_n7", "N", "You say it in front of everyone. Thirty kids laugh. Omar doesn't."),
# Omar walks into the jungle with his backpack; later, he sits next to Kai, both holding hammers
("c05", "c05_n8", "N", "That night, Omar leaves Ben City. He goes to live with Kai."),
# montage: roller coaster of bamboo, a hot tub in a giant clam, a viewing deck on the volcano; kids screaming happily
("c05", "c05_n9", "N", "To keep the lie alive, you build bigger. A bamboo roller coaster. A hot tub in a giant shell. A viewing deck on the volcano."),
("c05", "c05_n10", "N", "Nobody asks about the ship while they're screaming on a roller coaster. Ten days pass. No ship."),

# c06 COST WAVE 2 + LOW POINT 5:50-7:05
# day ten: kids on the beach all day looking at the horizon; Rosie stands the longest
("c06", "c06_n1", "N", "On day ten, everyone waits on the beach until dark. Rosie waits the longest."),
# day eleven: Tank holding your notebook, page: "60 DAYS"
("c06", "c06_n2", "N", "On day eleven, Tank finds your notebook. Two words on the last page. Sixty days."),
("c06", "c06_t1", "TANK", "You knew."),
# the kids carry their hammocks away; the steering-wheel crown left on a table
("c06", "c06_n3", "N", "Ben City is empty by the afternoon. They take the hammocks. They leave the crown."),
# Rosie last; she puts a paper boat on your table; a little cake made of mango with one candle, unlit
("c06", "c06_n4", "N", "Rosie is the last to go. She puts a paper boat on your table. Number fifteen. Today is her birthday. You forgot."),
("c06", "c06_r1", "ROSIE", "You can build anything. You couldn't build one minute for me."),
# LOW POINT: night, Ben City fully lit, cinema playing to empty benches, ice cream machine dripping; you alone
# MIA comes back alone, puts her map down: on it, Ben City is a tiny dot, the sea around it huge
("c06", "c06_n4b", "N", "Mia comes back once, just to leave you her map. On it, Ben City is very small. The sea around it is very big."),
("c06", "c06_n5", "N", "That night, Ben City is lit up like a birthday party. The cinema plays to nobody. You sit in the middle of it."),
# you unfold the paper boat to learn how it works; blue formulas fail and flicker
("c06", "c06_n6", "N", "You unfold Rosie's boat to see how it works. It takes you four minutes to fold it back. Rosie does it in thirty seconds."),
("c06", "c06_n7", "N", "At twelve minutes past four the next day, the ground starts to shake."),

# c07 CLIMAX 7:05-8:30 — back to the exact cold-open frame
("c07", "c07_n1", "N", "And that's how you got here. One volcano. One raft. Ninety seconds."),
# the raft at the waterline; blue formulas: raft = 30, people = 32 (with Kai, Ms. Park)
("c07", "c07_n2", "N", "You built the raft for thirty. With Kai and Ms. Park, there are thirty-two of you."),
("c07", "c07_n3", "N", "Every plan in your head ends the same way. Somebody stays."),
("c07", "c07_t1", "TANK", "So who stays, genius?"),
# you step back off the raft onto the sand
("c07", "c07_b1", "BEN", "I stay. Take my seat."),
("c07", "c07_n4", "N", "Nobody moves. Then Rosie climbs off the raft and stands next to you."),
("c07", "c07_r1", "ROSIE", "Then I stay too."),
# lava reaches the dam; the dam bursts; the river runs back towards Kai's valley and on to the sea
("c07", "c07_n5", "N", "Lava hits the dam you built. It breaks. The whole river comes back at once."),
# down the river, riding the flood: a huge clumsy wooden boat; Omar steering, Kai bailing with his carved chair
("c07", "c07_n6", "N", "And down the river comes a boat. Big. Slow. Ugly. Omar is steering. Kai is bailing water with his chair."),
("c07", "c07_o1", "OMAR", "It's dumb! Get in!"),
# the boat's front dips, water pouring in; your formulas show the fix: fold the front like a paper boat
("c07", "c07_n7", "N", "The front is sinking. You see why in half a second. And you see the fix. Rosie's fold."),
("c07", "c07_n8", "N", "You fold the bamboo front up like a paper boat. Thirty seconds. Rosie holds the other side."),
# two boats pull away from the beach as the mountain glows red; rocks hiss into the sea where you calculated
# the kids go down your zipline straight into the boat, Tank first
("c07", "c07_n8b", "N", "The kids ride your zipline straight down into Omar's boat. Tank goes first."),
("c07", "c07_t2", "TANK", "Again!"),
("c07", "c07_n9", "N", "Two boats leave the beach as the mountain turns red. Every rock lands exactly where you said. None of them on you."),
("c07", "c07_n10", "N", "Islands really can rise and fall that fast. Surtsey, near Iceland, grew out of the sea in 1963."),

# c08 RESOLUTION + MIRROR 8:30-9:20
# a big rescue ship; kids waving; Kai carrying his chair up the ladder
("c08", "c08_n1", "N", "Now. On day forty-one, a ship finds two boats. Thirty-two people. One chair."),
# TV studio: you on a sofa, GENIUS KID SAVES CLASS banner; Omar next to you eating the studio's biscuits
("c08", "c08_n2", "N", "Back home, they put you on TV. Genius kid saves his class. You say Omar's name eleven times."),
# school roof garden; Kai watering tomatoes; red tomatoes
# classroom: Ms. Park (cast off) writes on the board: BEN IS NOT IN CHARGE. BEN IS ON THE TEAM.
("c08", "c08_n2b", "N", "Ms. Park makes one new class rule. You are not in charge anymore. You're on the team. You've never liked a rule more."),
("c08", "c08_n3", "N", "Kai gets a garden on the school roof. The tomatoes come back."),
# school hallway: Mia's map framed on the wall, the way home in red; Mia smiles at you for the first time
("c08", "c08_n4", "N", "Mia's map hangs in the hallway. The way home is drawn in red. She is, very slightly, impressed."),
# MIRROR of c02: next class trip, ferry deck; the engine manual stays closed in your bag
("c08", "c08_n5", "N", "On the next class trip, the engine manual stays in your bag."),
("c08", "c08_o1", "OMAR", "Bro. Dolphins."),
("c08", "c08_n6", "N", "You look at the dolphins."),
# Rosie's 16th birthday: you give her a slightly crooked paper boat you folded yourself
("c08", "c08_n7", "N", "On Rosie's sixteenth birthday, you give her a paper boat. It's a little crooked. It took you four minutes. She keeps it."),
("c08", "c08_n8", "N", "So would you want an infinite IQ, if it meant forgetting how to listen?"),
]

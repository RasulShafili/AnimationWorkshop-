"""What If Your House Had 100x Gravity? — IFNation house format. Script v1, 2026-12-17.
Topic: research/topics_next.md §1 (Durag World 234x "Your CRUSH Moved Into Your 100x GRAVITY House?", Miko "Grew Up in
100x Gravity" 4.2M). Our angle: the HOUSE and the family secret, not muscle growth. Target ~8:00-8:30 (~1,300 words).
NARRATION: THIRD PERSON ("Ben"), narrator N.
HOOK RULES (owner 2026-12-16): mystery SEEN first (apple sinks into the tiles, Mom doesn't blink), premise by 0:20,
4 spoken questions, ending promised ("the dial hits one thousand -> someone has to go down and turn it off").
Questions answered late: Q2 who broke the dial (c04, ~39 %), Q1 basement locks (c05, ~46 %), Q3 why Dad can't walk down
his own stairs (c07, ~76 %), Q4 Grandpa's recorder with Ben's name (c07, ~79-81 %). See NOTES.md for exact ids.
RULES OF THE WORLD (never explained): Grandpa's basement machine holds the house at 100 G. Dad (since age 4), Ben and Rosie
grew up in it: normal inside, absurdly light/strong outside. Mom moved in at 25 and adapted. Outsiders are pinned flat.
The kitchen dial (glowing "G", needle, small knob under it with Grandpa's yellow tape "DON'T") is the status shot:
100 -> 101 -> 140 -> 200 -> 300 -> 600 -> 800 -> 900 -> 990 -> 1,000 -> off -> 1.
Cast: BEN (17, BLUE hoodie, hero), ROSIE (14, sister, pink hoodie, puff buns), OMAR (17, best friend, green hoodie),
MAYA (17, teal hoodie, camera on lanyard, moves in next door — innocent crush), MOM, DAD (grey sweater, three keys on a
string round his neck), GRANDPA (photo on the machine + voice on a recorder), MR. PARK (neighbour, robe, his car sinks),
DR. HELEN VOSS (National Gravity Lab, white coat — pressure, not a villain), COACH, NEWS (anchor voice).
Heart object: the hallway door frame — pencil height marks + Grandpa's line "GROW STRONG. STAY TOGETHER." (c02 plant,
c07 Grandpa's voice echoes it, c08 new marks incl. Maya's + Ben writes "WE DID.").
Mirror: c01 apple sinks into the tiles, Mom doesn't blink -> c08 apple bounces, Maya catches it, Mom blinks.
Sets: kitchen/living room/hallway/stairs, basement machine, school gym (+ roof), street (two houses, fence, lamp posts),
motel room, city skyline/TV. Effects: squash, cracks, sinking props, bent lamp posts, the dial, curving plane trails.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK 0:00-0:35 — sec 1: kitchen, morning. An apple slips from Ben's hand, hits the floor like a bomb (BOOM, dust)
# and sinks into the tiles. Mom keeps buttering toast. She doesn't blink.
("c01", "c01_r1", "ROSIE", "Mom. Ben broke the floor again."),
("c01", "c01_m1", "MOM", "Third tile this week, sweetie."),
# CLOSE push-in: the glowing G dial on the kitchen wall, needle steady on 100
# night: basement door, THREE padlocks; Dad tugs each one, turns off the hall light
("c01", "c01_n2", "N", "Why has Dad kept the basement locked for thirty years?"),
# flash-forward: the same dial, its little knob gone, needle shaking past 500, glass cracking
("c01", "c01_n3", "N", "Who broke the dial?"),
("c01", "c01_n1", "N", "Here's the thing. In Ben's kitchen, an apple weighs as much as a bowling ball. His house has one hundred times Earth's gravity."),
# flash-forward: Dad at the top of the basement stairs, sweating, knees shaking, the steps groaning
("c01", "c01_n4", "N", "Why can't the strongest man in town walk down his own stairs?"),
# flash-forward: a dusty voice recorder taped to a humming brass machine, label in old handwriting: BEN
("c01", "c01_n5", "N", "And what did Grandpa leave down there, with Ben's name on it?"),
# exterior wide: the house glowing at night, lamp posts bowing toward it, plane trail curving overhead
("c01", "c01_n6", "N", "By the end, the dial hits one thousand. And someone has to go down and turn it off."),

# c02 TWO MONTHS EARLIER — life in the heavy house (jokes) 0:35-1:45
# breakfast: milk drops out of the carton like a white steel rod; cereal flattens; steel spoons
("c02", "c02_n1", "N", "Two months earlier. Ben is seventeen, and he has never seen a normal breakfast."),
("c02", "c02_n2", "N", "Milk falls out of the carton like a metal pole. The cereal is flat before it lands."),
("c02", "c02_n3", "N", "The family eats with steel spoons. Plastic ones snap."),
# bathroom door: shower water hammers down like hail; Rosie steps out, hair flat, re-tying her puff buns
("c02", "c02_n4", "N", "The shower hits like hail. That's why Rosie wears two puff buns. It's the only hairstyle that survives."),
("c02", "c02_r1", "ROSIE", "Don't. Say. Anything."),
# Ben jumps for the cereal box on the top shelf; lands; the floor cracks in a star under his sneakers
("c02", "c02_n5", "N", "Ben jumps for the top shelf. He lands, and the floor cracks like a cookie."),
("c02", "c02_d1", "DAD", "Inside voice. Inside feet."),
# Mom on the stairs, wedding photo on the wall: young Mom crawling up the steps, laughing
("c02", "c02_n6", "N", "Mom moved in at twenty-five. It took her a year to climb the stairs. She says Dad was worth it."),
("c02", "c02_m1", "MOM", "Mostly."),
# hallway door frame: pencil marks DAD 4, BEN 4, ROSIE 3...; at the top in shaky old handwriting: GROW STRONG. STAY TOGETHER.
("c02", "c02_n7", "N", "On the hallway door frame, pencil marks show every birthday. At the top, Grandpa wrote: Grow strong. Stay together."),
("c02", "c02_n8", "N", "Grandpa died two winters ago. Nobody has painted that door frame since."),
# flashback, porch: Omar age nine steps over the doorstep and drops flat on the doormat like a pancake
("c02", "c02_n9", "N", "Only one outsider ever tried to come in. Omar, age nine. One step, and he was flat on the doormat."),
("c02", "c02_o1", "OMAR", "Nope. I like my legs."),
("c02", "c02_n10", "N", "Eight years later, they're still best friends. They hang out at Omar's."),

# c03 OUTSIDE EVERYTHING IS LIGHT — school, Maya next door, Maya visits 1:45-3:10
# sidewalk: Ben walks like an astronaut, one hand on the fence so he doesn't bounce away
("c03", "c03_n1", "N", "Outside, it's the opposite. Out here, everything feels like a feather to Ben. Including Ben."),
("c03", "c03_n2", "N", "He walks to school very carefully. One normal step, and he'd be on a roof."),
# gym, dodgeball: ball flies at Ben; he hops — sails up past the hoop and out the skylight; CUT: Ben sitting on the gym roof
("c03", "c03_n3", "N", "In gym, a dodgeball flies at his face. Ben hops. Just a little hop. He lands on the roof of the gym."),
("c03", "c03_c1", "COACH", "Get. Down. From. There."),
("c03", "c03_o1", "OMAR", "Bro. How?"),
("c03", "c03_b1", "BEN", "Big trampoline."),
# Rosie, bored, carries a tower of cafeteria chairs one-handed; Dad lifts the car's corner to change a tyre, no jack
("c03", "c03_n4", "N", "Rosie stacks all three hundred cafeteria chairs before the bell. Dad changes tyres without a jack. Neighbours think he does yoga."),
# Saturday, street: moving truck next door; a girl with a camera steps out
("c03", "c03_n5", "N", "Then, one Saturday, a moving truck parks next door. A girl with a camera steps out. Maya."),
# Ben waves too hard — floats up over the fence and lands in her flower bed
("c03", "c03_n6", "N", "Ben waves. Too hard. He floats over the fence and lands in her flower bed."),
("c03", "c03_y1", "MAYA", "Did you just... fly?"),
("c03", "c03_b2", "BEN", "Gardening."),
("c03", "c03_n7", "N", "Maya laughs. Ben's ears go red. Out here, it's the only heavy thing about him."),
# Monday, front door: Maya with a plate of cookies; Ben panicking in the doorway
("c03", "c03_n8", "N", "On Monday, she knocks on his door with cookies. Ben can't think of one reason to say no."),
# living room: Maya sits — the sofa sags to the floor, she is pinned flat; cookies sink into the carpet; camera presses her lap
("c03", "c03_n9", "N", "Maya takes one step inside, sits on the sofa, and can't get up."),
("c03", "c03_y2", "MAYA", "Is this sofa... magnetic?"),
("c03", "c03_n10", "N", "The cookies sink into the carpet. Her camera sits on her lap like an anvil."),
# stairs: Maya hauling herself up, step one... step three; Ben hovering, mortified
("c03", "c03_n11", "N", "She wants to see the house. The stairs take her eleven minutes. She reaches step three."),
("c03", "c03_y3", "MAYA", "Your house hates me."),
# Ben carries the whole sofa, Maya still on it, out onto the porch and sets it down gently
("c03", "c03_n12", "N", "Ben carries her out. Sofa and all. Very gently."),
("c03", "c03_y4", "MAYA", "Same time tomorrow?"),

# c04 THE TURN 3:10-3:45 — Ben breaks the knob (answers Q2); the stranger pays first
# night kitchen, dark: dial glows 100; little knob under it, yellow tape in Grandpa's writing: DON'T
("c04", "c04_n1", "N", "That night, Ben stares at the dial. Under it is a little knob. Grandpa's old tape says: DON'T."),
("c04", "c04_n2", "N", "Just a little lower, he thinks. Just enough for one girl to climb some stairs."),
("c04", "c04_n3", "N", "It doesn't turn. He turns harder."),
# SNAP — the knob is in his palm; CLOSE: needle ticks 100... 101... 103
("c04", "c04_n4", "N", "Snap. The knob is in his hand. And the needle starts to climb. One hundred and one. One hundred and three."),
("c04", "c04_n5", "N", "Ben puts the knob in his pocket. He goes to bed. He doesn't sleep."),
# morning, next door: Mr. Park's car sunk into the driveway up to its windows; Mr. Park in a robe with his coffee
("c04", "c04_n6", "N", "In the morning, the neighbour's car has sunk into the driveway, up to its windows."),
("c04", "c04_p1", "PARK", "Another sinkhole?!"),

# c05 THE MACHINE + COST WAVE 1 (friend) 3:45-5:10 — answers Q1; the street bends; Voss takes the house
# kitchen: dial 140; Dad lifts the string of three keys from his neck; three padlocks click open
("c05", "c05_n1", "N", "The dial says one hundred and forty. Dad takes three keys off the string around his neck."),
# basement reveal: a brass machine big as a truck, glass rings turning, humming; Grandpa's photo taped to it
("c05", "c05_n2", "N", "For the first time in his life, Ben sees the basement. A brass machine, as big as a truck. Humming."),
("c05", "c05_d1", "DAD", "Your grandpa built it. I promised him nobody would ever touch it."),
("c05", "c05_d2", "DAD", "Ben. Where's the knob?"),
("c05", "c05_b1", "BEN", "It just fell off."),
("c05", "c05_n3", "N", "The knob is in his pocket. Right now, it's the heaviest thing in the house."),
# street, day three: the fence bows inward; lamp posts bend toward the house like flowers toward the sun
("c05", "c05_n4", "N", "Day three. Two hundred. The pull leaks past the fence. Lamp posts bend toward the house, like flowers toward the sun."),
# Maya's yard: her porch steps crack; her bike sinks into the lawn; she films it
("c05", "c05_n5", "N", "Maya's porch steps crack. Her bike sinks into the lawn."),
("c05", "c05_y1", "MAYA", "Ben. What is happening to this street?"),
("c05", "c05_b2", "BEN", "Old pipes?"),
("c05", "c05_n6", "N", "Maya doesn't laugh this time."),
# city skyline, a TV in a shop window: aerial shot of the bent street
("c05", "c05_tv", "NEWS", "Breaking news. The street that eats cars."),
# day five: a white van at the corner; Dr. Voss with a clipboard; workers unroll yellow tape around the house
("c05", "c05_n7", "N", "Day five. Three hundred. A white van stops at the corner. Doctor Helen Voss, National Gravity Lab."),
("c05", "c05_v1", "VOSS", "This is the most important house on Earth. Everybody out. Now."),
# sunset: the family on the sidewalk behind yellow tape, four suitcases; Rosie glares at the dial in the window
("c05", "c05_n8", "N", "By sunset, the family stands behind yellow tape with four suitcases."),
("c05", "c05_r1", "ROSIE", "Somebody turned that knob. Somebody broke our house."),
("c05", "c05_n9", "N", "Ben opens his mouth. Nothing comes out."),

# c06 COST WAVE 2 (family) + LOW POINT + WORLD SCALE 5:10-6:10
# tiny motel room: Dad holds up the knob he found in Ben's hoodie pocket
("c06", "c06_n1", "N", "That night, in a tiny motel, Dad finds the knob in Ben's hoodie."),
("c06", "c06_b1", "BEN", "I wanted to help Maya."),
("c06", "c06_d1", "DAD", "You lied to me."),
("c06", "c06_n2", "N", "Dad doesn't shout. That's worse. He goes outside and sits on the curb. Rosie puts her headphones on."),
# night, empty street: Ben alone on the curb outside the tape; through the kitchen window the dial glows 600
("c06", "c06_n3", "N", "Ben walks back to his street alone. Through the kitchen window, the dial glows. Six hundred."),
# through the hallway window: the door frame, Grandpa's pencil line lit by the dial's glow
("c06", "c06_n3b", "N", "Past the dial, he can see the door frame. Grow strong. Stay together. Tonight, he did neither."),
# sky: a plane's trail bends off its path toward the house; then a second one
("c06", "c06_n4", "N", "Above him, a plane bends off its path toward the house. Then another one."),
("c06", "c06_v1", "VOSS", "At one thousand, it starts pulling satellites out of the sky."),
# Voss's robot rolls onto the porch, folds like a lawn chair and sinks; her team crawls, pinned to the lawn
("c06", "c06_n5", "N", "Voss sends in a robot. It reaches the porch, folds like a lawn chair, and sinks."),
("c06", "c06_n6", "N", "Her best team goes next. Three steps, and they're pinned to the lawn like stickers."),
("c06", "c06_tv", "NEWS", "The heaviest house on Earth. Live, all night. Four million watching."),
("c06", "c06_n7", "N", "Nobody can go in there. Nobody who grew up normal."),

# c07 CLIMAX 6:10-7:40 — live stream, 4 million, dial counting to 1,000; Dad holds the stairs (Q3); Grandpa's recorder (Q4)
# Ben ducks under the tape; the porch boards bow under him; he leans forward like into a storm and keeps walking
("c07", "c07_n1", "N", "Ben ducks under the tape. At eight hundred, the porch feels like wet cement. He keeps walking."),
("c07", "c07_v2", "VOSS", "Stop that kid!"),
# behind him, a big shape steps over the tape: Dad
("c07", "c07_n2", "N", "Then someone else steps over the tape. Dad."),
("c07", "c07_d1", "DAD", "Hey. Wait for me."),
# at the tape: Maya's camera, red REC light; Omar holds a phone light up for her
("c07", "c07_n3", "N", "At the tape, Maya lifts her camera. Omar holds the light. Four million people watch two figures walk into the house."),
# kitchen squashed flat; dial 900; the basement stairs groan, sag and start to fold
("c07", "c07_n4", "N", "Nine hundred. The fridge is squashed to the size of a suitcase. The basement stairs creak and start to fold."),
# Dad steps under the stairs, plants his back against them and pushes up; they stop sagging
("c07", "c07_n5", "N", "Dad gets under the stairs and pushes up with his whole back. They stop folding."),
("c07", "c07_d2", "DAD", "I hold. You go."),
("c07", "c07_n6", "N", "That's why the strongest man in town can't walk down his own stairs. Someone has to hold them up."),
("c07", "c07_b1", "BEN", "Dad, I'm so sorry."),
("c07", "c07_d3", "DAD", "Tell me later. Go."),
# basement: the machine glows white-hot, its dial at 950; taped to its side, the dusty recorder labelled BEN
("c07", "c07_n7", "N", "Ben crawls down, step by step. Taped to the roaring machine is a small recorder. It says BEN."),
# CLOSE: Ben's thumb presses play; Grandpa's photo on the machine
("c07", "c07_g1", "GRANDPA", "Hi, kiddo. If you're hearing this, the dial is climbing. And I bet you turned that knob."),
("c07", "c07_n8", "N", "Ben laughs and cries at the same time."),
("c07", "c07_g2", "GRANDPA", "When your dad was four, a storm took our first house. I promised him no wind would ever take our home again."),
("c07", "c07_g3", "GRANDPA", "But a house doesn't keep a family together. You do. Pull the red lever. Let it go."),
# a huge red lever; Ben pulls with both hands; it won't move; needle 990
("c07", "c07_n9", "N", "Nine hundred and ninety. The lever won't move. Ben pulls until his arms shake."),
# a second pair of hands grabs the lever: pink sleeves; Rosie, buns squashed flat as pancakes
("c07", "c07_n10", "N", "Then a second pair of hands grabs it. Pink sleeves. Puff buns, flat as pancakes. Rosie followed them in."),
("c07", "c07_r1", "ROSIE", "Somebody had to help."),
("c07", "c07_b2", "BEN", "Bye, Grandpa."),
# the needle touches 1,000; the lever clunks down; the machine's glow fades; silence
("c07", "c07_n11", "N", "The needle touches one thousand. The lever goes down. And the humming stops."),
# outside: lamp posts spring back up; Mr. Park's car pops out of the driveway; the plane trail straightens; Maya cheers
("c07", "c07_n12", "N", "Outside, the lamp posts spring back up. Mr. Park's car pops out of the driveway. The planes fly straight."),

# c08 RESOLUTION + MIRROR 7:40-8:15
# kitchen: the dial reads 1
("c08", "c08_n1", "N", "Now, the dial on the kitchen wall says one. Just one. Like every other house."),
("c08", "c08_n2", "N", "Now, Ben and Dad talk every night. No locks. No secrets."),
# Mr. Park circling his clean car with a flashlight, suspicious
("c08", "c08_n2b", "N", "Now, Mr. Park thinks his car is haunted."),
# Voss in the basement with Grandpa's notebooks, a tiny model machine and a space station sketch
("c08", "c08_n3", "N", "Doctor Voss gets Grandpa's notebooks. She wants a small machine for space, to keep astronauts' bones strong."),
("c08", "c08_n4", "N", "Rosie's hair finally stands up on its own. She hates it. She loves it."),
# porch: Omar steps over the doorstep — nothing happens — he cries a little
("c08", "c08_o1", "OMAR", "Legs still work. I'm coming in."),
# hallway door frame: Mom draws new pencil marks; Rosie hands Maya the pencil; Ben, ears red
("c08", "c08_n5", "N", "On the door frame, everybody gets a new pencil mark. Rosie insists Maya gets one too. Ben's ears go red."),
("c08", "c08_n6", "N", "Under Grandpa's words, Ben writes two more: We did."),
# MIRROR: kitchen, same angle as shot 1; Ben drops an apple; it bounces once; Maya catches it; Mom blinks
("c08", "c08_n7", "N", "And at breakfast, Ben drops an apple. It bounces. Maya catches it. Mom blinks."),
("c08", "c08_m1", "MOM", "Huh. Look at that."),
("c08", "c08_n8", "N", "So would you want to grow up in a house with a hundred times gravity?"),
]

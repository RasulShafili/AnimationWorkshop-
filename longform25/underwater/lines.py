"""What If You Could Only Breathe Underwater? — IFNation house format. Script DRAFT v1, 2026-12-17.
Topic: research/topics_next.md §2 (One Small If 703k / 46.9x; 228k in 3 days on a 391-sub channel; older 880k — three
independent hits). Our angle: a family secret in the water (Grandpa Joe) and a choice, not an ocean adventure.
Target ~8:00-8:30 (~1,300 words).
NARRATION: THIRD PERSON ("Ben"), narrator N.
HOOK RULES (owner 2026-12-16): mystery SEEN first (Ben asleep in a full bathtub, eyes open, blowing bubbles; Mom knocks
like it's normal), 4 spoken questions, premise by 0:20, ending promised ("Ben has to choose. The sea, or his family.").
Questions answered late: Q1 fishbowl city (c04, ~45 %), Q3 Grandpa Joe (c06, ~71 %), Q4 who calls his name (c07, ~79 %),
Q2 Rosie's duck on a rope (c07, ~85 %). See NOTES.md for exact ids.
RULES OF THE WORLD (never explained): on his 17th birthday Ben's lungs stop taking air; water works. On land he wears a
water helmet (giant fishbowl = a circle, water overlay, tiny pump on the back). Underwater he is calm, fast and at home.
Grandpa Joe had the same thing; the "call" is Grandpa humming an old family tune through the water.
Cast: BEN (17, BLUE hoodie, hero, water helmet on land), ROSIE (14, sister, pink hoodie, puff buns, yellow rubber duck
"Captain Quack"), OMAR (17, best friend, green hoodie, backpack of twelve water bottles), MAYA (17, teal hoodie, camera
on lanyard — innocent crush, no romance), MOM, DAD (hums the tune), GRANDPA JOE (white beard, old fisherman's sweater,
only underwater + one old photo), COACH, TYLER (copycat kid), DR. KANE (National Ocean Lab, white coat — pressure, not
a villain), NEWS (anchor voice).
Heart object: Captain Quack, Rosie's yellow rubber duck (c02 plant "so you're not lonely" -> c05 left on the tub edge ->
c06 Rosie holds it at the window -> c07 it sinks on a rope and leads Ben home -> c08 floats in the tub).
Second plant: the three-knock code (c02 Mom -> c07 three tugs on the rope -> c08 mirror).
Mirror: c01 Mom knocks, Ben just blows bubbles -> c08 Mom knocks, Ben knocks back three times, the duck floats on top.
Sets: bathroom/tub bedroom, kitchen (birthday cake, sink), school pool, classroom (fish tank), flooded underpass + school
bus + bridge, city street + fountain, river pier, school field + helicopter, storm drain/river, night beach, rescue boat
deck + winch, deep sea (blue gradient overlay, bubbles, submarine silhouette with headlights, old net).
2D fit: water = colour overlay + bubbles + wobble; helmet = circle; no sea creatures act (one goldfish, fish silhouettes).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK 0:00-0:35 — sec 1: bathroom, morning light. Ben asleep in a bathtub FULL of water, eyes wide open, hands
# folded on his chest, calmly blowing bubbles. Knock knock. Mom's voice through the door, totally normal.
("c01", "c01_m1", "MOM", "Ben! Breakfast, sweetie."),
# hallway: Rosie passes the door with a cereal bowl, rolls her eyes; in the tub one big bubble pops
("c01", "c01_r1", "ROSIE", "Is he doing the bubble thing?"),
# flash-forward: a busy city street, dozens of people walking with empty fishbowls on their heads
("c01", "c01_n1", "N", "Why is half the city walking around with fishbowls on their heads?"),
# flash-forward: a rocking boat deck at sea, Rosie tying a yellow rubber duck to a very long rope, tongue out
("c01", "c01_n2", "N", "Why is his little sister tying a rubber duck to a rope?"),
# back in the bathroom: close on Ben's calm open eyes behind the water
("c01", "c01_n0", "N", "Here's the thing. On his seventeenth birthday, air stopped working for Ben. Now he can only breathe underwater."),
# flash-forward: an old photo on the hallway wall, a smiling fisherman with a little boat; a black ribbon on the frame
("c01", "c01_n3", "N", "What really happened to Grandpa Joe, who sailed out one night and never came back?"),
# flash-forward: deep blue water, a soft glow far below, rings of sound pulsing up
("c01", "c01_n4", "N", "And who keeps calling Ben's name from the bottom of the sea?"),
# exterior: the house at night beside the sea, one bathroom window glowing blue
("c01", "c01_n5", "N", "By the end, Ben has to choose. The sea, or his family."),

# c02 THREE MONTHS EARLIER — the birthday, the helmet, the tub (house jokes) 0:35-1:50
# kitchen: birthday cake with 12 candles; Ben blows them out; his chest pulls, nothing comes in
("c02", "c02_n1", "N", "Three months earlier. Ben's seventeenth birthday. He blows out the candles. And nothing comes back in."),
("c02", "c02_n2", "N", "His mouth opens. His chest pulls. The air feels like trying to breathe sand."),
# Ben stumbles to the kitchen sink, shoves his face into the water; a stream of happy bubbles
("c02", "c02_n3", "N", "He shoves his face into the kitchen sink. And breathes. Water, all the way down."),
("c02", "c02_d1", "DAD", "Okay. Okay. Nobody panic."),
# Dad running in circles with the fire extinguisher, Mom holding the cake
("c02", "c02_n4", "N", "Dad panics."),
# next morning: Dad carries a giant fishbowl from the pet shop; fits it over Ben's head, water inside, pump on the back
("c02", "c02_n5", "N", "By morning, Dad turns a giant fishbowl into a helmet. Water inside. A tiny pump on the back."),
("c02", "c02_b1", "BEN", "I look like a lightbulb."),
("c02", "c02_r1", "ROSIE", "A dumb lightbulb."),
# bathroom: Dad knocks out the wall, puts in a bigger tub, a nightlight, a shelf of comics in plastic bags
("c02", "c02_n6", "N", "Dad turns the bathroom into Ben's new bedroom. Ben sleeps in the tub now. Eyes open. It's a fish thing."),
# Dad on his knees fixing the pump, humming; Ben in the tub, the water ripples with the tune
("c02", "c02_n7", "N", "While he works, Dad hums an old tune. He doesn't know where he learned it."),
("c02", "c02_n8", "N", "Underwater, Ben feels it in his chest. Like the tub is humming back."),
# Mom kneels at the tub, taps the edge three times
("c02", "c02_m1", "MOM", "If you're okay in there, knock three times."),
("c02", "c02_n9", "N", "So every night, Mom knocks. And every night, Ben knocks back. Three times."),
# Rosie in pyjamas drops her yellow rubber duck into the tub; it bobs above Ben's face
("c02", "c02_n10", "N", "Rosie is fourteen. She drops her yellow rubber duck into the tub. Its name is Captain Quack."),
("c02", "c02_r2", "ROSIE", "So you're not lonely down there."),
("c02", "c02_n11", "N", "Ben says ducks are for babies. He keeps it next to his pillow anyway. His pillow is a sponge."),
# Omar's room: Omar stuffing a backpack with water bottles, labelled BEN
("c02", "c02_n12", "N", "His best friend Omar packs twelve water bottles in his backpack. Helmet refills. Just in case."),
("c02", "c02_b2", "BEN", "Want to try the helmet?"),
("c02", "c02_o1", "OMAR", "Nope. I like my air dry."),

# c03 SCHOOL 1:50-2:55 — swim team, Maya, the crack, the fish tank
# school pool: the race splashes overhead; Ben sits cross-legged on the bottom doing homework in a plastic folder
("c03", "c03_n1", "N", "Ben joins the swim team. He doesn't race. He sits on the bottom of the pool and does homework."),
("c03", "c03_c1", "COACH", "Is that... allowed?"),
# hallway: a girl in a teal hoodie, camera on a lanyard, stops at Ben's locker
("c03", "c03_n2", "N", "Then there's Maya. Teal hoodie. Camera always around her neck."),
("c03", "c03_y1", "MAYA", "Cool helmet."),
# Ben's helmet fills with hundreds of nervous bubbles; only his eyes peek out; Maya walks off smiling
("c03", "c03_n3", "N", "Ben's helmet fills with nervous bubbles. Hundreds of them. He can't see a thing."),
("c03", "c03_o1", "OMAR", "Smooth, bro."),
# math class: Ben spins round too fast; helmet hits the door frame; CRACK; water sprays over the desks
("c03", "c03_n4", "N", "Then, in math class, Ben turns around too fast. His helmet hits the door. Crack."),
("c03", "c03_n5", "N", "Water sprays across the desks. Ben drops to his knees. Ten seconds. Twenty."),
# Omar vaults a desk, grabs the class fish tank off the shelf, plunges Ben's whole head into it
("c03", "c03_n6", "N", "Omar doesn't think. He grabs the class fish tank and shoves Ben's head right in."),
# the goldfish, eye to eye with Ben, furious
("c03", "c03_n7", "N", "Ben breathes. The goldfish is not happy about it."),
# a week later: a bathtub in the corner of the classroom, a sign: FOR BEN ONLY
("c03", "c03_n8", "N", "Next week, the school puts a bathtub in the corner of the classroom. Ben does spelling tests in it."),

# c04 CITY 2:55-4:15 — the storm, the bus, Fish Boy, the copycat (TURN)
# thunderstorm; the underpass by the school filling with brown water; a yellow school bus stuck, water at the windows
("c04", "c04_n1", "N", "Then the big storm comes. The underpass by the school floods in minutes."),
("c04", "c04_n2", "N", "A school bus is stuck down there. Water up to the windows. Little kids banging on the glass."),
# firefighters on the bridge waving for a boat; Ben pulls off his helmet and walks down the ramp into the water
("c04", "c04_n3", "N", "The firefighters wait for a boat. Ben doesn't wait. He takes off his helmet and walks in."),
# underwater: murky green overlay, Ben pops the back emergency door; a chain of kids pulled to the surface
("c04", "c04_n4", "N", "Down there, Ben breathes easier than he has all year. He pops the back door and pulls kids out."),
# on the bridge: Maya filming with her camera, rain on the lens
("c04", "c04_n5", "N", "On the bridge, Maya films everything."),
("c04", "c04_y1", "MAYA", "Nobody is going to believe this."),
# phone screen: views 1M -> 20M; TV headline FISH BOY
("c04", "c04_n6", "N", "By morning, her video has twenty million views. The news calls him Fish Boy."),
# the city fountain: Ben sits in the water signing autographs, a long line of fans
("c04", "c04_n8", "N", "Ben loves it. He sits in the city fountain and signs autographs for hours."),
# the city street from the hook: people with empty fishbowls on their heads, selfies, a fishbowl shop with a queue
("c04", "c04_n7", "N", "And by Monday, half the city is wearing fishbowls on their heads. Empty ones. It's a trend."),
("c04", "c04_r1", "ROSIE", "This is so embarrassing."),
# river pier: a boy in an empty fishbowl, arms out, a crowd filming
("c04", "c04_t1", "TYLER", "Look! I'm Fish Boy!"),
("c04", "c04_n9", "N", "Then a boy named Tyler jumps off the river pier. In an empty fishbowl."),
("c04", "c04_n10", "N", "Tyler can't breathe water. Nobody can. Nobody except Ben."),
# Ben dives; underwater he grabs Tyler's hood; on the dock Tyler coughs, ambulance lights, Ben dripping, frozen
("c04", "c04_n11", "N", "Ben gets him out in time. Only just. Tyler coughs up half the river on the dock."),
("c04", "c04_n12", "N", "Ben stares at the fishbowls in the crowd. Every one of them is there because of him."),
# TV: map of the country with red dots
("c04", "c04_w1", "NEWS", "Fish Boy copycats are turning up in hospitals all over the country."),

# c05 COUNTRY 4:15-5:15 — the lab, the call, the lie, the escape (cost: friend, then family)
# school field: a helicopter lands, grass flattening; Dr. Kane steps out in a white coat
("c05", "c05_n1", "N", "Two days later, a helicopter lands on the school field. The National Ocean Lab."),
("c05", "c05_k1", "DR. KANE", "Ben needs to come with us. For everyone's safety. Including his."),
# TV studio split screen: people arguing; Mom on the porch shaking her head at reporters
("c05", "c05_n2", "N", "A lab. A tank. Tests every day, far from home. Mom says no. The whole country argues on TV."),
# night, the tub: the drain glows faintly; sound rings ripple across the water; Ben's eyes snap wide
("c05", "c05_n3", "N", "That night, the tub drain starts to hum. Dad's old tune. Only Ben can hear it."),
("c05", "c05_n4", "N", "And under the tune, a voice. Ben. Ben."),
# Omar at Ben's door with the backpack of bottles
("c05", "c05_o1", "OMAR", "You look weird. Weirder. What's going on?"),
("c05", "c05_b1", "BEN", "Nothing. I'm fine."),
# night: Ben sneaking out the window toward the river, helmet glowing in the dark
("c05", "c05_n5", "N", "He's not fine. Every night, he sneaks down to the river to listen."),
# bus stop, morning: Omar waiting with the heavy backpack; the bus leaves; next day the spot beside him is empty
("c05", "c05_n6", "N", "Omar waits at the bus stop with twelve water bottles. Ben never shows. Omar stops waiting."),
# Ben's room: ocean maps taped over the comics; Rosie in the doorway holding the duck
("c05", "c05_r1", "ROSIE", "Are you going away?"),
("c05", "c05_b2", "BEN", "Maybe I belong out there."),
# Rosie runs off; Captain Quack left on the edge of the tub, facing the wall
("c05", "c05_n7", "N", "Rosie runs to her room. Captain Quack stays on the edge of the tub. Ben doesn't touch it."),
# dawn: white lab trucks pull up outside; Ben slides into the storm drain behind the house
("c05", "c05_n8", "N", "At dawn, the lab trucks arrive. Ben slips into the storm drain behind the house."),
# map animation: a blue dot swimming down the river to the sea; helicopters with searchlights
("c05", "c05_n9", "N", "He swims the river all the way to the sea. The whole country watches the search."),
("c05", "c05_w1", "NEWS", "Where is Fish Boy?"),

# c06 LOW POINT 5:15-6:05 — alone on the sea floor; Dad's story (past answered)
# Ben sitting alone on a rock on the sea floor; far above, the moon wobbles on the surface
("c06", "c06_n1", "N", "Ben sits on the sea floor, alone. Somewhere up there, it's Rosie's fifteenth birthday."),
# home: a cake with 8 candles nobody has lit; Rosie at the dark window holding Captain Quack
("c06", "c06_n2", "N", "He promised to help her blow out the candles. She waits at the window instead."),
# night beach: a flashlight; Dad knee-deep in the waves with Ben's helmet under his arm; Ben's head breaks the surface
("c06", "c06_n3", "N", "On the beach, a flashlight. Dad, knee deep in the waves, holding Ben's helmet."),
("c06", "c06_d1", "DAD", "I know about the voice."),
# Ben puts the helmet back on; they sit on the wet sand
("c06", "c06_n4", "N", "They sit on the wet sand. Dad talks in short, quiet sentences."),
("c06", "c06_d2", "DAD", "Grandpa Joe had it too. Since he was seventeen."),
# flashback, sepia: young Grandpa Joe in a fishbowl helmet on his boat; little Dad on his knee
("c06", "c06_d3", "DAD", "He hid it for years. Then the sea started calling him."),
# flashback: the empty boat at night, the moon, the rope trailing in the water
("c06", "c06_d4", "DAD", "One night, he walked into the waves. I was six. He never came back."),
("c06", "c06_n5", "N", "The tune Dad hums? Grandpa used to sing it to him. Dad forgot where it came from."),
("c06", "c06_b1", "BEN", "Then who's calling me?"),

# c07 CLIMAX (WORLD) 6:05-7:35 — the Deep Star, Grandpa, the duck, the rope
# Dad's phone buzzes; a TV in the beach shack: BREAKING — submarine on the sea floor, a countdown 6:00:00
("c07", "c07_w1", "NEWS", "Breaking news. The submarine Deep Star is stuck on the sea floor. Twelve people inside."),
("c07", "c07_n1", "N", "An old fishing net is wrapped around its propeller. The air inside will run out by morning."),
# world map: screens lighting up on every continent; a counter 90,000,000 LIVE
("c07", "c07_n2", "N", "Ninety million people are watching live. And the voice in the water comes from right there."),
# rescue boat deck at sunrise: Mom, Dad, Omar with the backpack, Maya with the camera, Rosie tying the duck to a rope
("c07", "c07_n3", "N", "On the rescue boat, everyone is there. Omar brought the bottles. Maya brought her camera."),
("c07", "c07_n4", "N", "And Rosie is tying Captain Quack to the end of a very long rope."),
# Ben at the rail; Mom grabs his wrist; lets go
("c07", "c07_m1", "MOM", "Knock three times. Promise."),
# Ben dives; the blue gets darker, bubbles stream up, the submarine headlights glow far below
("c07", "c07_n5", "N", "Ben dives. Down past the sunlight. Down where it's cold and blue and quiet."),
# beside the tangled submarine an old man with a white beard sits on the net, humming; rings of sound
("c07", "c07_n6", "N", "Beside the submarine, someone is waiting. An old man with a white beard. Humming Dad's tune."),
("c07", "c07_g1", "GRANDPA", "Hello, Ben. I've been calling you for months."),
("c07", "c07_g2", "GRANDPA", "Down here, you never need a helmet again. Stay with me."),
# together they tear the net off the propeller; the submarine lights flicker but it does not rise
("c07", "c07_n7", "N", "Together they tear the net away. But the Deep Star's engine is dead. It won't rise."),
("c07", "c07_n8", "N", "Ben pushes with everything he has. It doesn't move an inch."),
# from far above, a small yellow shape sinking through the dark: Captain Quack, tied to the rope with a wrench as weight
("c07", "c07_n9", "N", "Then, from far above, something yellow sinks through the dark. Captain Quack. On the end of a rope."),
# insert, boat deck: Rosie feeding out the rope, to Omar
("c07", "c07_r1", "ROSIE", "He always finds the duck. Always."),
# Ben ties the rope to the submarine's lifting hook; tugs three times
("c07", "c07_n10", "N", "Ben ties the rope to the submarine's hook. Then he tugs. Three times."),
# boat deck: the rope twitches three times in Rosie's hands
("c07", "c07_r2", "ROSIE", "That's him! Everybody pull!"),
# deck: Omar, Maya, Dad, Mom and the crew heave on the winch handle; the rope goes tight
("c07", "c07_n11", "N", "Omar grabs the winch. Then Dad. Then Maya. Then the whole crew. Slowly, the Deep Star rises."),
# underwater: Grandpa holds out his hand toward the dark; Ben looks at the rising duck
("c07", "c07_g3", "GRANDPA", "Come with me, Ben?"),
("c07", "c07_b1", "BEN", "I'm going home."),
("c07", "c07_g4", "GRANDPA", "Good. I wish I had. Tell your dad I'm sorry."),
# Grandpa smiles, swims back into the dark; the sound rings fade
("c07", "c07_n12", "N", "Grandpa smiles and swims back into the dark. The humming fades, for good."),
# surface: the submarine bursts out of the waves; twelve crew climb onto the deck; screens around the world cheer
("c07", "c07_n13", "N", "The Deep Star bursts out of the waves. Twelve people climb out into the sun. The whole world cheers."),
# Ben comes up last, holding the rubber duck; Rosie hugs his helmet
("c07", "c07_n14", "N", "Ben comes up last, holding a yellow rubber duck."),

# c08 RESOLUTION + MIRROR 7:35-8:15
# lab pool: Dr. Kane and rescue divers training with Ben; a clock showing 7 pm, Ben waving goodbye
("c08", "c08_n1", "N", "Now, Doctor Kane calls Ben for every big rescue at sea. He's always home before bedtime."),
# Tyler at a pool in a bright orange life jacket, giving a thumbs up
("c08", "c08_n2", "N", "Tyler wears a real life jacket now. Even in the bath."),
# Mom's windowsill: fishbowls full of soil and tomato plants
("c08", "c08_n3", "N", "The city's fishbowls are flower pots now. Mom grows tomatoes in three of them."),
# bus stop: Omar's backpack: twelve bottles and a spare helmet; Ben beside him
("c08", "c08_n4", "N", "Omar's backpack still holds twelve water bottles. And now, a spare helmet."),
# Dad hums at the tub, and this time he sings the words
("c08", "c08_n5", "N", "Dad still hums Grandpa's tune. Now he knows the words."),
# Maya's wall: her photo of Ben surfacing with the duck; she waves; Ben's helmet fills with bubbles
("c08", "c08_n6", "N", "Maya pins her best photo to the wall. Ben, holding a duck. His helmet still fills with bubbles when she waves."),
# MIRROR: bathroom, same angle as shot 1; Ben asleep in the tub, eyes open, bubbles; Captain Quack floating on top
("c08", "c08_n7", "N", "And every night, Mom knocks on the bathroom door. Like it's normal."),
("c08", "c08_m1", "MOM", "Night, sweetie."),
("c08", "c08_n8", "N", "This time, from under the water, Ben knocks back. Three times."),
("c08", "c08_n9", "N", "So if you could only breathe underwater... would you choose the sea, or your family?"),
]

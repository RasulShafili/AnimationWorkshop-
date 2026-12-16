"""What If You Were the Strongest but Pretended to Be Weak? — IFNation house format. Script v1, 2026-12-16.
Topic: owner pick from outlier scan 2026-12-16 (Kokishin 191k = 16x channel median). Target ~7:45 (~1,250 words).
NARRATION: THIRD PERSON ("Ben"), not "you" — the viewer is a detective who knows more than Maya (dramatic irony).
HOOK RULES (owner 2026-12-16, research in NOTES.md): mystery SEEN first (handprint), 4 spoken questions, premise by 0:20,
ending promised ("who tells them" -> Maya's front page in c08). Mid-film loops: Q2 Kane (answered c06), Q4 the past (answered c06 low point),
patch/heart (c04 -> c07), Tyler missing (c05 -> c07).
RULES OF THE WORLD (never explained): Ben ~1000x human strength + fast + unbreakable since birth. He must 'act' weak all day.
Cast: BEN (17, BLUE hoodie with a crooked pink heart patch on the left sleeve — sewn by Rosie at 6), ROSIE (14, sister, pink hoodie,
puff buns), OMAR (17, best friend, green hoodie), MAYA (17, school-paper reporter, teal hoodie, camera on lanyard — innocent crush,
THUMBNAIL GIRL), MOM (teal cardigan), DAD (grey sweater), TYLER (17, bully, red letterman jacket), COACH BRIGGS,
VICTOR KANE (Kane Robotics CEO, black suit, silver hair, small silver K pin), NEWS (anchor voice), TITAN (30 m robot, 2 red eyes).
Heart object: the pink heart patch — c02 plant, c04 Maya finds the torn patch, c07 hole in the sleeve on live TV, c08 Rosie sews a new one.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK 0:00-0:35 — rain, crosswalk; truck slides at Rosie; blur; truck stops dead, HANDPRINT dented into the grille; nobody there.
("c01", "c01_r1", "ROSIE", "Who... did that?"),
("c01", "c01_n1", "N", "Who stops a twenty-ton truck with one bare hand?"),
# hallway TV: MYSTERY HERO — $1,000,000 FOR A NAME
("c01", "c01_tv", "NEWS", "Mystery hero. One million dollars for a name."),
("c01", "c01_n2", "N", "Why is the whole city hunting him?"),
# gym: Ben dangles from the rope, slides down; class laughs; CLOSE: his palm — the grille pattern pressed into it
("c01", "c01_t1", "TYLER", "Bro, it's a rope!"),
("c01", "c01_n3", "N", "And why does the weakest kid in school have that same mark on his palm?"),
# secret montage: Ben lifts a city bus one-handed so a kitten can run out
("c01", "c01_n4", "N", "This is Ben. He's the strongest human who ever lived. And he pretends to be the weakest."),
# kitchen night: Mom grips his wrist, scared
("c01", "c01_m1", "MOM", "Promise me. Never again."),
("c01", "c01_n5", "N", "What happened the last time he didn't hide?"),
# Maya's bedroom wall: blurry photo of a blue hoodie, red strings
("c01", "c01_y1", "MAYA", "I'm going to find you."),
("c01", "c01_n6", "N", "By the end of this story, the whole world will know his name. Stay to the end to see who tells them."),

# c02 THREE WEEKS EARLIER — the job of being weak (jokes) 0:35-1:55
("c02", "c02_n1", "N", "Three weeks earlier. Ben's alarm rings. He turns it off. Gently. Very gently."),
("c02", "c02_n2", "N", "He has broken forty-one alarm clocks. Mom buys them in packs of ten."),
("c02", "c02_r1", "ROSIE", "Ben, open it."),
("c02", "c02_n3", "N", "Ben grabs the pickle jar. He groans. He shakes. He makes his face go red."),
("c02", "c02_b1", "BEN", "Too tight."),
("c02", "c02_n4", "N", "Under the table, he taps the lid with one finger. Pop."),
("c02", "c02_r2", "ROSIE", "Oh. I loosened it."),
("c02", "c02_n5", "N", "Ben is seventeen. He could throw this house into the next town. And nobody can ever know."),
("c02", "c02_n6", "N", "His only rule is the pink heart on his sleeve. Rosie sewed it on when she was six. It means: be gentle."),
("c02", "c02_n7", "N", "At school, being weak is a full-time job. Ben carries his backpack with both arms, like it's full of bricks. It's full of one sandwich."),
("c02", "c02_o1", "OMAR", "You okay, man?"),
("c02", "c02_b2", "BEN", "Leg day."),
("c02", "c02_n8", "N", "Omar has been his best friend for ten years. He has never seen Ben open a door on the first try."),
("c02", "c02_c1", "COACH", "Rope climb! Go!"),
("c02", "c02_n9", "N", "Ben climbs ten centimetres. He slides down. Slowly. With a sad little squeak. Everyone laughs. Nobody looks up at the ceiling hook. It's bent."),
("c02", "c02_t1", "TYLER", "Ben! Free money!"),
("c02", "c02_n10", "N", "Every Friday, Tyler arm-wrestles the whole lunchroom. Losing to Tyler is the hardest thing Ben does all week."),
("c02", "c02_n11", "N", "Push too little, and it looks fake. Push too much, and the table goes through the floor. Ben loses in six seconds. Perfect."),
("c02", "c02_n12", "N", "The table has a hand-shaped dent in it. Ben puts a lunch tray on top."),
("c02", "c02_n13", "N", "At the next table sits Maya. She runs the school paper. In two years, nothing has happened at this school. Ben has liked her for both of them."),

# c03 THE TRUCK 1:55-3:00 — replay the hook from Ben's side; the city goes crazy; Kane
("c03", "c03_n1", "N", "Then, on a rainy Tuesday, something happens."),
("c03", "c03_n2", "N", "Rosie is crossing the street with her headphones on. A delivery truck hits the brakes. And keeps sliding."),
("c03", "c03_n3", "N", "Ben is forty metres away, at the bus stop. Half a second later, he isn't."),
("c03", "c03_n4", "N", "One hand. Twenty tons. The truck stops like it hit a wall."),
("c03", "c03_n5", "N", "And Ben is back at the bus stop before Rosie opens her eyes. Hood up. Hand shaking."),
("c03", "c03_r1", "ROSIE", "Who... did that?"),
("c03", "c03_n6", "N", "By dinner, the video has ten million views. Rain, a truck, and a blur in a blue hoodie."),
("c03", "c03_tv", "NEWS", "Who is the Hoodie?"),
("c03", "c03_n7", "N", "The next morning, half the city wears blue hoodies. Mom makes Ben wear a yellow raincoat."),
("c03", "c03_k1", "KANE", "I'm Victor Kane. To whoever stopped that truck: thank you. One million dollars for your name."),
("c03", "c03_n8", "N", "Kane Robotics builds the city's delivery drones. That night, two hundred of them fly over the rooftops. Slowly. Looking."),
("c03", "c03_n9", "N", "Not everybody who's looking for the Hoodie wants to say thank you."),

# c04 MAYA HIRES HIM 3:00-4:10 — irony + crush; the Hoodie keeps saving; the torn patch
("c04", "c04_y1", "MAYA", "I need an assistant. Someone nobody notices."),
("c04", "c04_b1", "BEN", "Me?"),
("c04", "c04_y2", "MAYA", "You're perfect."),
("c04", "c04_n1", "N", "Maya wants to find the Hoodie. And she just hired him."),
("c04", "c04_n2", "N", "She measures the handprint in the truck. Ben stands right next to her, hands deep in his pockets."),
("c04", "c04_y3", "MAYA", "Whoever did this is a monster. In a good way."),
("c04", "c04_b2", "BEN", "Maybe it's a really strong grandma."),
("c04", "c04_n3", "N", "Maya laughs. It's the best day of his life."),
("c04", "c04_n4", "N", "And the Hoodie keeps showing up. Day four: a mall elevator snaps its cable. It stops one floor down, held from below."),
("c04", "c04_n5", "N", "Day nine: a crane drops a steel beam on the parade. The beam lands in the river, folded like a paperclip."),
("c04", "c04_n6", "N", "Every time, Ben is 'in the bathroom.'"),
("c04", "c04_o1", "OMAR", "Bro. See a doctor."),
("c04", "c04_n7", "N", "The reward goes up. Five million. Ten million. Kane's drones fly lower."),
("c04", "c04_n8", "N", "Then, in the parade mud, Maya finds a torn piece of blue hoodie. With a tiny pink heart sewn on it."),
("c04", "c04_n9", "N", "She pins it to her wall. Next to thirty photos of the Hoodie."),

# c05 THE TURN 4:10-5:00 — Tyler lies, Tyler disappears; Omar walks away
("c05", "c05_t1", "TYLER", "Yeah. I'm the Hoodie."),
("c05", "c05_n1", "N", "Tyler gets fame, free pizza and a TV interview. Then he gets a car ride to Kane Robotics."),
("c05", "c05_n2", "N", "On the news, Tyler is strapped into a machine. He can't lift a fridge."),
("c05", "c05_k1", "KANE", "Then you'll help me find the real one."),
("c05", "c05_n3", "N", "Tyler doesn't come home. His mom tapes flyers to every pole on Ben's street."),
("c05", "c05_n4", "N", "Ben could end it with one sentence. He walks past the flyers with his hood up."),
("c05", "c05_n5", "N", "Omar finds the bent hook in the gym. Then the dented table. Then he finds Ben."),
("c05", "c05_o1", "OMAR", "Ten years. Do you trust me or not?"),
("c05", "c05_b1", "BEN", "There's nothing to tell."),
("c05", "c05_n6", "N", "Omar stops saving him a seat at lunch."),
("c05", "c05_n7", "N", "Maya looks at the hole in Ben's sleeve for a long time. She doesn't say anything. She stops asking him to help."),

# c06 THE PAST — answer Q4 + Q2 5:00-5:55 (low point)
("c06", "c06_n1", "N", "That night, a drone hovers outside Ben's window. Its red light blinks. Mom pulls the curtains."),
("c06", "c06_m1", "MOM", "Promise me. Never again."),
("c06", "c06_b1", "BEN", "Tyler's missing because of me."),
("c06", "c06_m2", "MOM", "Ben. Remember what happened."),
("c06", "c06_n2", "N", "Eleven years ago, Dad's car slid off a bridge into a river."),
("c06", "c06_n3", "N", "A six-year-old boy pulled it out. With one hand."),
("c06", "c06_n4", "N", "The next morning, men in black suits knocked on the door. They brought a contract. And a cage."),
("c06", "c06_n5", "N", "That night, the family drove away with everything in one car. New town. New school. New names."),
("c06", "c06_n6", "N", "Every man in a black suit wore the same small silver pin. A letter K."),
("c06", "c06_n7", "N", "Ben's birthday is next week. Nobody at school knows it. Not even Omar."),
("c06", "c06_tv", "NEWS", "This Saturday, at the homecoming game, Kane Robotics presents TITAN. Live."),

# c07 CLIMAX 5:55-7:05 — homecoming, 40,000 people, live TV; Titan; hood down; Maya + Omar finish it
("c07", "c07_n1", "N", "Saturday. Forty thousand people. Live on national TV. Rosie plays drums in the band. Maya is down on the field with her camera."),
("c07", "c07_n2", "N", "Titan walks onto the field. Thirty metres of steel. And in the glass pod on its chest sits Tyler."),
("c07", "c07_k1", "KANE", "Meet our test pilot!"),
("c07", "c07_n3", "N", "At halftime, Titan's eyes turn red. It rips a goalpost out of the ground. And it walks toward the band."),
("c07", "c07_n4", "N", "Ben is in the top row. Yellow raincoat. Mom grabs his wrist. Then she lets go."),
("c07", "c07_m1", "MOM", "Go."),
("c07", "c07_n5", "N", "Ben takes off the raincoat. Under it is his old blue hoodie, with a hole where the heart used to be."),
("c07", "c07_n6", "N", "And then he does something he has never done in his whole life. He pulls his hood down."),
("c07", "c07_n7", "N", "He jumps from the top row and lands on the fifty-yard line. The grass cracks in a perfect circle."),
("c07", "c07_n8", "N", "Titan swings. Ben catches its fist. Thirty tons. One hand. Forty thousand people stop breathing."),
("c07", "c07_n9", "N", "He opens the glass pod and lifts Tyler out like a kitten."),
("c07", "c07_t1", "TYLER", "You?!"),
("c07", "c07_b1", "BEN", "Sorry I took so long."),
("c07", "c07_n10", "N", "Then he folds Titan's arm into a cube, and the robot sits down very carefully."),
("c07", "c07_n11", "N", "Up in the VIP box, Kane smiles. He got exactly what he wanted."),
("c07", "c07_k2", "KANE", "Got you."),
("c07", "c07_n12", "N", "But Maya's camera has been pointed at the VIP box since kickoff. And Omar runs to the scoreboard room with her memory card."),
("c07", "c07_n13", "N", "On a screen the size of a house, forty thousand people watch Victor Kane press the red button."),
("c07", "c07_n14", "N", "He is arrested before the fourth quarter."),

# c08 RESOLUTION + MIRROR 7:05-7:45
("c08", "c08_n1", "N", "Monday, the school paper has its first front page in two years. Four words. His name is Ben."),
("c08", "c08_y1", "MAYA", "You were my assistant the whole time."),
("c08", "c08_b1", "BEN", "Still am. If you want."),
("c08", "c08_n2", "N", "Now, Tyler loses arm-wrestles on purpose. To his little cousins."),
("c08", "c08_n3", "N", "Omar saves Ben a seat again. He's still mad about the bathroom thing."),
("c08", "c08_n4", "N", "The family uses their real names. Dad tells the bridge story at every barbecue. Mom buys one alarm clock. It lasts a month."),
("c08", "c08_n5", "N", "And Rosie sews a new pink heart on his sleeve. Bigger. And even more crooked."),
("c08", "c08_r1", "ROSIE", "Ben, open it."),
("c08", "c08_n6", "N", "Ben opens the pickle jar with two fingers. In front of everyone. Rosie rolls her eyes."),
("c08", "c08_n7", "N", "So if you were the strongest person alive... would you hide it?"),
]

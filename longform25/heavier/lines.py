"""What If You Were 100x Heavier Than Everyone Else? — island/rankzero look, Miko-style narration. Script v2 (after the critic), 2026-12-24.
Status: SCRIPT, topic and night build approved by the owner 2026-12-24 00:35.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER: Ben's body gets heavier (same look, never fat jokes). RULE: it jumps every time he says he's fine and it isn't true.
The viewer can see the rule from c03_b1 on; Omar proves it in c05. COUNTER: the number Omar writes on Ben's hand (x2 5 20 50 100).
SUM: 140 lb x 100 = 14,000 lb = seven tons = the iron weight of the cable car = one hundred people on a rope.
HEART OBJECT: Dad's envelope (c02 arrives, c03 on the desk, c05 read, c07 Rosie knew since Tuesday).
RUNNING GAGS: the rope and the sandwich; the two doors as shoes; Omar weighs everything (the goose); the cello; the plate.
CAST: BEN, OMAR, ROSIE (14), MOM; silent: Brock, football team, three grandmothers, van driver.
TURN 40 %: Omar's arm. LOW 60-65 %: the letter. CLIMAX: he has to ask for help. No power wins it, a hundred people do.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN — the power at work, funny (Friday, x100)
("c01", "c01_n1", "N", "Eleven football players are pulling on a rope. On the other end, there's you. You're eating a sandwich."),
("c01", "c01_b1", "BEN", "Have you started?"),
("c01", "c01_n2", "N", "You look like everyone else. But you weigh one hundred times more. Seven tons. That's more than an elephant."),
("c01", "c01_n3", "N", "On Monday, you weighed the same as everybody. And on Saturday, twelve people will hang over a gorge on one cable."),
("c01", "c01_n4", "N", "You'll have to hold them all. And seven tons won't be enough."),
("c01", "c01_n5", "N", "But first, it's Monday. And your chair is still in one piece."),

# c02 SETUP — the boy who carries things
("c02", "c02_n1", "N", "You're seventeen, and you carry things. Mom works nights, and Dad works far away. So you carry the shopping, and your sister's cello."),
("c02", "c02_n2", "N", "Rosie has had one lesson. She just likes how people jump out of the way."),
("c02", "c02_n3", "N", "And when somebody asks if it's heavy, you always say the same thing."),
("c02", "c02_b1", "BEN", "I'm fine."),
("c02", "c02_n4", "N", "Omar is your best friend. His family owns the scrapyard, so he weighs everything. Cars. Fridges. Once, a goose."),
("c02", "c02_o1", "OMAR", "Nine pounds. And very angry."),
("c02", "c02_n5", "N", "On Saturday, the winter fair opens on the other side of the gorge. You get there in a little old cable car."),
("c02", "c02_n6", "N", "Omar loves it. There's an iron weight on the end of the cable, to hold it tight. Seven tons."),
("c02", "c02_n7", "N", "Dad has promised to meet you there. So every evening, Rosie puts out a plate for him. Just to practise."),
("c02", "c02_n8", "N", "Then the post comes. One envelope. Dad's handwriting. And it's only for you."),
("c02", "c02_n9", "N", "You read it in the hall. You read it again. Then you put it in your pocket."),
("c02", "c02_r1", "ROSIE", "Is he still coming on Saturday?"),
("c02", "c02_b2", "BEN", "Yes. I'm fine. It's fine."),
("c02", "c02_n10", "N", "And under your left foot, something goes crack."),

# c03 AT FIRST AMAZING — x2, x5, x20, x50
("c03", "c03_n1", "N", "On Tuesday, the bathroom scale says two hundred and eighty pounds. You get off. You get on again. The scale gives up."),
("c03", "c03_n2", "N", "So Omar puts you on the scale for cars. He writes the number on your hand. Times two."),
("c03", "c03_o1", "OMAR", "How do you feel?"),
("c03", "c03_b1", "BEN", "I'm fine."),
("c03", "c03_n3", "N", "The needle jumps. Times five. Omar taps the glass. He thinks it's broken."),
("c03", "c03_n4", "N", "And at first, it's amazing."),
("c03", "c03_n5", "N", "Every morning, Brock bumps you into the lockers. Today, he bumps you. Then he has a little lie down."),
("c03", "c03_n13", "N", "That evening, Rosie throws you your clean hoodie. She looks at you for a long time. And she doesn't make a joke."),
("c03", "c03_n14", "N", "The envelope is lying on your desk. You don't remember putting it there."),
("c03", "c03_n6", "N", "On Wednesday, Mom asks if you miss Dad. You're fine. Times twenty. A storm takes every umbrella in town. Three grandmothers hold on to you."),
("c03", "c03_n8", "N", "But now you leave holes in the car park. So Omar ties two old doors under your shoes."),
("c03", "c03_o2", "OMAR", "Elephants don't sink. Big feet. It's all about the feet."),
("c03", "c03_n9", "N", "You walk like a duck. But you don't sink."),
("c03", "c03_n10", "N", "On Thursday, an empty van rolls down the hill, straight at the school crossing. You step into the road."),
("c03", "c03_n11", "N", "The van stops. You say sorry to it. Everybody runs over to ask if you're hurt."),
("c03", "c03_b2", "BEN", "I'm fine."),
("c03", "c03_n12", "N", "Times fifty. There's a seesaw at the zoo, right next to the elephants. That's all you're going to say about it."),

# c04 THE TURN — Omar's arm, the stairs
("c04", "c04_n1", "N", "On Friday, the whole school comes out to watch. Eleven players. One rope. And you, with a sandwich."),
("c04", "c04_n2", "N", "You're at times one hundred now. It happened at breakfast. Mom asked if you'd slept."),
("c04", "c04_n3", "N", "They pull for ten minutes. Then you sneeze. Eleven players land in the hedge."),
("c04", "c04_n4", "N", "Everybody's shouting your name. And you do what you always do when you're happy. You throw your arm around Omar."),
("c04", "c04_n5", "N", "He laughs. Then he stops laughing."),
("c04", "c04_n6", "N", "It's only a small sound. Like a pencil."),
("c04", "c04_o1", "OMAR", "Ben. Get off. Please."),
("c04", "c04_n7", "N", "His arm is broken in two places. You want to go with him. But the ambulance needs all of its wheels."),
("c04", "c04_n8", "N", "At home, you climb the stairs very slowly. The first step is fine. The second step is fine. There isn't a third step anymore."),
("c04", "c04_n9", "N", "You're standing in the cellar. There's a hole above you, and it's the shape of you. Rosie looks down through it."),
("c04", "c04_r1", "ROSIE", "Are you okay?"),
("c04", "c04_n10", "N", "You see the beam above her head. It's cracked from one end to the other. And for once, you don't say it."),
("c04", "c04_n11", "N", "You can't sleep here. Not one more night. The next floor could be hers."),

# c05 MIDPOINT + LOW — the scrapyard, the notebook, the letter
("c05", "c05_n1", "N", "You sleep at the scrapyard, between two old buses. It's the only floor in town that can hold you."),
("c05", "c05_n2", "N", "At midnight, the gate opens. It's Omar. His arm is in plaster. He isn't angry. He's brought his notebook."),
("c05", "c05_o1", "OMAR", "I wrote down every number. And what you said just before it."),
("c05", "c05_n4", "N", "Tuesday. I'm fine. Times five. Thursday. I'm fine. Times fifty. You don't need to read the rest."),
("c05", "c05_o2", "OMAR", "It only happens when it isn't true. You're not heavy, Ben. You're carrying something."),
("c05", "c05_n5", "N", "Your hand goes to your pocket. He sees it. And he waits. He's good at that. He waited two hours for the goose."),
("c05", "c05_b1", "BEN", "Go home, Omar."),
("c05", "c05_n7", "N", "When he's gone, you take out the envelope. One sheet of paper. It's the heaviest thing in the whole scrapyard."),
("c05", "c05_n8", "N", "Dear Ben. I won't be there on Saturday. I'm staying here, for good. Please tell Rosie for me. You're so good at carrying things."),

# c06 SATURDAY — the lie sends her up
("c06", "c06_n1", "N", "You'll tell her in the morning. You practise on one of the buses. It takes it quite well."),
("c06", "c06_n2", "N", "But in the morning, there's nobody in the kitchen. Only a clean plate on the table. And a note on the window."),
("c06", "c06_n3", "N", "Gone to the fair. See you at the top."),
("c06", "c06_n4", "N", "You told her Dad would be there. So that's where she's gone."),
("c06", "c06_n5", "N", "You run. With two doors on your feet. Windows shake. Car alarms go off behind you, one street after another."),
("c06", "c06_n6", "N", "And there's the cable car, halfway across. Twelve people inside. One of them has a pink hood. She waves."),
("c06", "c06_n7", "N", "Then something groans in the old station. That iron weight has hung on the same hook for sixty years."),
("c06", "c06_n9", "N", "The hook breaks. Seven tons of iron drop into the gorge. The cable goes loose. And the cabin starts to fall."),

# c07 CLIMAX — a hundred people
("c07", "c07_n1", "N", "You don't think. You grab the end of the cable, and you sit down."),
("c07", "c07_n2", "N", "It goes tight. The cabin stops, sixty metres above the river."),
("c07", "c07_n3", "N", "And that's how you got here. One rope. Seven tons. No sandwich."),
("c07", "c07_n5", "N", "Then the floor cracks. It's an old wooden platform. It was built for people. Not for you."),
("c07", "c07_n6", "N", "You press both doors flat against the wood. Big feet. The crack stops. Then it goes on."),
("c07", "c07_n7", "N", "Omar runs out of the queue. Behind him, somebody calls: are you okay?"),
("c07", "c07_o1", "OMAR", "You're too heavy for the floor!"),
("c07", "c07_b1", "BEN", "If I get lighter, she falls!"),
("c07", "c07_n8", "N", "You open your mouth. You know exactly what's going to come out. It's been coming out your whole life."),
("c07", "c07_b2", "BEN", "No. I'm not fine."),
("c07", "c07_b3", "BEN", "Help me!"),
("c07", "c07_n9", "N", "Omar looks at the rope. He looks at the people. And he starts to weigh them."),
("c07", "c07_o2", "OMAR", "You weigh as much as a hundred people. So I need a hundred people!"),
("c07", "c07_n10", "N", "Brock takes the cable first. Then the football team. Three grandmothers. Ninety-eight. Ninety-nine. And Omar, with one hand."),
("c07", "c07_n11", "N", "But you still weigh seven tons, and the wood is breaking. You have to put it down. All of it. Now."),
("c07", "c07_b4", "BEN", "Rosie! Dad isn't coming! He's not coming home! I lied to you!"),
("c07", "c07_n12", "N", "It goes across the whole gorge. And then it's very quiet."),
("c07", "c07_n13", "N", "Something lets go of your chest. Times fifty. A hundred pairs of shoes slide through the snow. Times twenty. Times five."),
("c07", "c07_n14", "N", "The cabin drops one metre. And it stops. They've got her."),
("c07", "c07_n15", "N", "And you're just a boy on a broken floor, holding a rope with everybody else."),
("c07", "c07_n16", "N", "They walk backwards, all together, step by step. And the cabin comes home."),
("c07", "c07_n17", "N", "The door opens. Rosie walks straight up to you."),
("c07", "c07_r1", "ROSIE", "I know. I've known since Tuesday. It was in your hoodie. I did the washing."),
("c07", "c07_n18", "N", "But every evening, she put out the plate."),
("c07", "c07_r2", "ROSIE", "That was for you. You looked like you needed it."),
("c07", "c07_b5", "BEN", "Then why did you go up there?"),
("c07", "c07_r3", "ROSIE", "I like cable cars."),
("c07", "c07_n19", "N", "Then she hugs you so hard that you lose your balance. You haven't lost your balance all week."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Now, the cable car has a new hook and a new weight. Omar weighed it himself. Twice."),
("c08", "c08_n2", "N", "His plaster has ninety-nine names on it. And one very angry footprint."),
("c08", "c08_n3", "N", "Nobody has fixed the hole in the stairs. The cello lives there now."),
("c08", "c08_n4", "N", "On Monday, eleven players pick up the rope again. You land in the hedge. Your sandwich gets there first."),
("c08", "c08_n5", "N", "Dad calls on Sundays. He said sorry. It still isn't fine. But you say so now. And so does Rosie. Loudly."),
("c08", "c08_n6", "N", "There are three plates on the table. And when you come home with the shopping, everybody takes a bag."),
("c08", "c08_n7", "N", "Then, one morning, Rosie asks Mom how she's feeling."),
("c08", "c08_m1", "MOM", "I'm fine."),
("c08", "c08_n8", "N", "And under Mom's chair, something goes crack."),
("c08", "c08_n9", "N", "You look at Rosie. Rosie looks at you. And you both move your chairs next to hers."),
("c08", "c08_n10", "N", "So if you were a hundred times heavier than everyone else... who would you ask to hold the rope?"),
]

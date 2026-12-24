"""What If You Were Raised by Giants and Thought You Were One? — script v2 (own critic pass), 2026-12-24 night.
Status: story and voices approved by the owner 2026-12-24 night.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes. Late summer, a green valley behind a hill.
RULE: the giants are twenty times bigger than you. Everything they own is too. You grew up lifting their spoons, so among people you're absurdly strong.
IRONY: the viewer sees from second one that Ben is a normal boy. Ben doesn't. The town never got any bigger when he walked towards it.
COUNTER: the pencil marks on the kitchen door (Ben's mark goes up one finger a year; Dad puts a new plank under him every birthday).
HEART OBJECT: the sandwich Mom cuts into tiny pieces with nail scissors. c01 embarrassing, c06 he understands it, c08 he eats it.
SPLINTER RULE: "Say three. Pull on two." c02 plant, c07 climax, c08 turned on Ben.
WHY THEY LIED: they were afraid he'd go home. He is home.
CAST: BEN, MOM and DAD (giants), ROSIE (giant, 6, as tall as a church), OMAR (17, town); silent: Omar's mother, mayor, baker, townspeople.
DAYS: Saturday (0) birthday, Sunday the walk, Sunday to next Sunday in town, Sunday evening Mom comes, Monday (9) Rosie.
DIFFERENT FROM strongmom (a parent hides a power, holds a tower), hidden, heavier: here the small one is needed because he's small.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 Saturday, giant kitchen: life at the wrong size, premise, promise
("c01", "c01_n1", "N", "Dinner's at six. So you leave your bedroom at five."),
("c01", "c01_n2", "N", "Down the curtain. Along the shelf. Over the butter. You sit down next to your meatball, and it's taller than you."),
("c01", "c01_r1", "ROSIE", "Ben's late again!"),
("c01", "c01_n3", "N", "That's Rosie, your little sister. She's six. She's as tall as a church."),
("c01", "c01_n4", "N", "You're a giant too. You're just a small one. The doctor calls it a slow start. He used a magnifying glass."),
("c01", "c01_n5", "N", "In nine days, you'll find out why you never grow. And you'll have to save a whole town, because you're the only one who's small enough."),

# c02 Saturday: birthday, the door, the splinter, the tiny town
("c02", "c02_n1", "N", "Today you're seventeen. And every birthday, Dad measures you on the kitchen door. You climb onto the little step in front of it. Rosie's marks go up like a ladder. Yours look like one thick line."),
("c02", "c02_d1", "DAD", "One finger taller than last year!"),
("c02", "c02_n2", "N", "Dad's a terrible actor. You've never noticed."),
("c02", "c02_n3", "N", "Mom gives you your lunch. She still cuts your sandwich into tiny pieces. You're seventeen. It's embarrassing."),
("c02", "c02_n4", "N", "But there's one job that only you can do. When somebody has a splinter, they call you. Nobody else in the valley has hands this small."),
("c02", "c02_n5", "N", "Rosie hates it. So you've got a trick. You say you'll pull on three. And you pull on two."),
("c02", "c02_r1", "ROSIE", "You said three!"),
("c02", "c02_b1", "BEN", "I always say three."),
("c02", "c02_n6", "N", "In the evening, Dad carries you up the hill in his shirt pocket. Far away, there's a little town, with little people in it."),
("c02", "c02_b2", "BEN", "Why are they so small?"),
("c02", "c02_d2", "DAD", "Because they're far away."),
("c02", "c02_n7", "N", "That sounds right. But the next morning, you want to see them big. So you start walking."),

# c03 Sunday: they don't get any bigger; everything fits
("c03", "c03_n1", "N", "You walk for two hours. The trees get smaller. The flowers get smaller. And the people don't get any bigger."),
("c03", "c03_n2", "N", "A boy is painting a fence. He stops. You stop. You've never looked anybody in the eye before. Not without a ladder."),
("c03", "c03_b1", "BEN", "Wow. You're a small giant too!"),
("c03", "c03_o1", "OMAR", "I'm... what?"),
("c03", "c03_n3", "N", "His name's Omar. He invites you in. You knock on the door, politely. The door lands in the garden behind the house."),
("c03", "c03_n4", "N", "When your forks are as big as trees, you get a bit strong. At home, you're the weakest one by far. Here, Omar's mom asks you to move a chair. You move the piano too. She's still playing it."),
("c03", "c03_n5", "N", "And then you sit down. On a chair. And your feet touch the floor."),
("c03", "c03_n6", "N", "You look at them for a long time. There's a cup, and it fits your hand. There's a spoon, and you don't need your shoulder."),
("c03", "c03_n7", "N", "Omar's door has pencil marks too. He puts you against it. Your line lands next to his."),
("c03", "c03_o2", "OMAR", "Ben. You're not a small giant. You're just a boy."),
("c03", "c03_n8", "N", "For seventeen years, you've been waiting to grow. And you were already finished."),

# c04 the week in town: being big, and THE TURN
("c04", "c04_n1", "N", "You mean to go home that evening. But the bed's your size. You've never slept in a bed where you could find both ends."),
("c04", "c04_n2", "N", "On Monday, you carry the baker's oven upstairs. On Tuesday, you win a tug of war. Against the school. The building."),
("c04", "c04_n3", "N", "On Wednesday, they put you in the football team. You kick the ball once. A farmer finds it the next day."),
("c04", "c04_n4", "N", "People wave at you. They say, big man. Nobody's ever called you big. So you stay one more day. And one more."),
("c04", "c04_n5", "N", "Then the cups start to shake on the shelves. Everybody runs to close the windows."),
("c04", "c04_o1", "OMAR", "It's the giants. They come over the hill one day, and they'll step on us all."),
("c04", "c04_n6", "N", "It's Friday. It's only Dad, putting the bins out. You could tell them that."),
("c04", "c04_n7", "N", "But somebody asks where you're from. And the whole table's listening. So you say, from the other side."),
("c04", "c04_n8", "N", "That night, there's thunder behind the hill. Again and again. The town hides under its beds. But you know that thunder. It's your name."),

# c05 Sunday evening: Mom comes; the word
("c05", "c05_n1", "N", "On Sunday evening, the sun goes out. It's Mom. She's standing at the edge of the town, on her toes, so she won't break anything."),
("c05", "c05_n2", "N", "She's holding your lunchbox. She's looked for you all week. Now she's looking here. People scream. Somebody rolls out the old cannon."),
("c05", "c05_o1", "OMAR", "Ben! Do you know that thing?"),
("c05", "c05_n3", "N", "Everybody's looking at you. Big man. And it's only a little word."),
("c05", "c05_b1", "BEN", "No."),
("c05", "c05_n4", "N", "You say it very quietly. But giants have very big ears."),
("c05", "c05_n5", "N", "She doesn't cry. She puts the lunchbox down behind the last house, gently, like you put down a sleeping bird. And she goes home on tiptoe. Not one window breaks."),

# c06 Sunday night: LOW, the sandwich
("c06", "c06_n1", "N", "The town has a party. They think she was scared of the cannon. You go and find the lunchbox. It's as big as a garage."),
("c06", "c06_n2", "N", "Omar helps you with the lid. Inside, there's one sandwich. In four hundred tiny pieces."),
("c06", "c06_o1", "OMAR", "Who cuts a sandwich like that?"),
("c06", "c06_n3", "N", "You pick up a piece. It's exactly as big as your mouth. The crust's gone, because you don't like it. She does it with her nail scissors. Her hands are bigger than this street."),
("c06", "c06_n4", "N", "It takes her half the night. Every night, for seventeen years. That's six thousand sandwiches."),
("c06", "c06_n5", "N", "And you were embarrassed."),
("c06", "c06_b1", "BEN", "My mom. My mom cuts it like that."),
("c06", "c06_n6", "N", "Omar looks at the sandwich. Then he looks at the hill. And he doesn't say thing again."),
("c06", "c06_n7", "N", "You start walking home. But halfway up, somebody steps right over you. Somebody in pyjamas."),

# c07 Monday: CLIMAX
("c07", "c07_r1", "ROSIE", "BEN! WHERE ARE YOU?"),
("c07", "c07_n1", "N", "She's six. She's never been out alone. She looks for you under the bridge. She looks for you in the church. She takes the roof off, very carefully. And then she steps on something."),
("c07", "c07_n2", "N", "It's the golden arrow, from the top of the tower. It's gone right into her foot. And Rosie sits down. In the river."),
("c07", "c07_n3", "N", "She's crying. She won't get up, because it hurts. And behind her, the water has nowhere to go. It comes into the first street. Then the second."),
("c07", "c07_n4", "N", "Twenty men tie a rope to the arrow, and they pull. She screams. All the windows are gone. Then the mayor points the cannon at her face."),
("c07", "c07_n5", "N", "You're the strongest person in this town. But you can't lift her. And you can't stop a river. So you do the only thing left. You climb up, and you sit down on the end of the cannon."),
("c07", "c07_b1", "BEN", "Don't! She's my sister. She's six!"),
("c07", "c07_n6", "N", "Nobody moves. They look up, for the first time. And they see the pyjamas. There are ducks on them."),
("c07", "c07_n7", "N", "You run through the water to her foot. It's as big as a bus. And you put your small hands on the arrow."),
("c07", "c07_r2", "ROSIE", "Ben? You got lost."),
("c07", "c07_b2", "BEN", "I know. I'm sorry. Look at me, not at the foot. I'll pull on three."),
("c07", "c07_n8", "N", "But she's shaking, and the whole street shakes with her. She needs a hand to hold. And yours are busy."),
("c07", "c07_n9", "N", "Then Omar walks into the river. He puts both arms around her little finger. Then his mom comes. Then the baker. Then the mayor. The whole town's holding on to one hand."),
("c07", "c07_b3", "BEN", "One."),
("c07", "c07_b4", "BEN", "Two."),
("c07", "c07_n10", "N", "Pop."),
("c07", "c07_r3", "ROSIE", "You said three!"),
("c07", "c07_b5", "BEN", "I always say three."),
("c07", "c07_n11", "N", "She laughs. It blows all the hats off. And she stands up, and the river goes home."),

# c08 RESOLUTION: the truth, the planks, the mirror
("c08", "c08_n1", "N", "Rosie carries you back over the hill. Mom and Dad are sitting at the kitchen table. There's a plate for you. It's been there all week."),
("c08", "c08_b1", "BEN", "I'm never going to grow. Am I?"),
("c08", "c08_d1", "DAD", "No."),
("c08", "c08_n2", "N", "There was a storm, he says. And in the morning, there was a very small baby, asleep in his left boot."),
("c08", "c08_m1", "MOM", "We were going to tell you. Then you called me Mom."),
("c08", "c08_n3", "N", "You look at the little step in front of the kitchen door. It isn't a step. It's seventeen planks. He's put a new one under your feet, every birthday. So you'd never be sad."),
("c08", "c08_b2", "BEN", "I told them I didn't know you."),
("c08", "c08_m2", "MOM", "I know. Did you eat your lunch?"),
("c08", "c08_n4", "N", "You sit in her hand, and you eat it. All of it. Even that takes two days."),
("c08", "c08_n5", "N", "Now there's a little door in the big door. Omar comes on Saturdays. Dad puts the bins out in his socks. And the town's got a very big babysitter."),
("c08", "c08_n6", "N", "One morning, you get a splinter. Rosie wants to help. She's got the tweezers. They're as long as a train."),
("c08", "c08_r1", "ROSIE", "I'll pull on three."),
("c08", "c08_n7", "N", "And Dad takes the planks away. He draws one last line on the door, right above your head. And next to it he writes, finished."),
("c08", "c08_n8", "N", "So, where would you live? In the town, where you're the biggest? Or at home, where you're the smallest?"),
]

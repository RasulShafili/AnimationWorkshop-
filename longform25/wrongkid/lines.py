"""What If Your Little Sister Got the Superpower Instead of You? - script v2 after a critic, 2026-12-30 (night build).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
RULE: in Ben's family the oldest child gets very strong on the 17th birthday, at four o'clock. This time it goes to Rosie (14). The truth, found by Omar in c05: she is strong only while Ben is within thirty steps. It always needed two.
PLANT: in every old photo on the stairs there is an ARM at the edge, holding a sandwich, cut off by the frame (visible from c02 on, never mentioned before c06).
THEME: the person just outside the picture.
PLACE: Snowford, small snowy town with one ice rink. Winter all the time.
HEART OBJECTS: the lunch box; the cape that says BEN; the empty frame; the anvil.
RUNNING GAGS: eggs, Steve the egg; door handles; sliding home on their bellies across the rink; cheese or ham; Omar's list.
CAST: BEN, ROSIE 14, OMAR, MOM, GRANDMA 78, HOST (TV man); silent: DAD, WALTER (Grandma's brother, 76), town, hockey team.
TURN 40 %: he puts the lunch box down and walks away; at thirty steps there is a crash. LOW: she fails on live TV with the same face he had on his birthday. CLIMAX: she holds up the roof of the rink, and all he can do is stay beside her.
Nobody gets hurt. L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: the anvil
("c01", "c01_n1", "N", "It's your seventeenth birthday. And your whole family is standing around an anvil."),
("c01", "c01_n2", "N", "Grandma says the oldest child in your family gets super strong at seventeen. At exactly four o'clock. She did. Mom did."),
("c01", "c01_n3", "N", "It's four o'clock. You grab the anvil. You pull. Grandma's already crying, she's so proud."),
("c01", "c01_n4", "N", "Nothing happens."),
("c01", "c01_r1", "ROSIE", "Sorry. That's on my homework."),
("c01", "c01_n5", "N", "And your little sister picks up the anvil with one hand, and takes her homework."),
("c01", "c01_n6", "N", "So she got the superpower. You got her lunch box. And in six weeks, a roof is going to come down on eight hundred people. And you'll be standing right under it. With a cheese sandwich."),

# c02 SETUP: the family, the job
("c02", "c02_n1", "N", "You were ready for this your whole life. You've even got the cape. Grandma knitted it. It says BEN, in very big letters."),
("c02", "c02_n2", "N", "And there are the photos on the stairs. Mom, holding up a tractor. Grandma, holding up a train. And at the end, an empty frame, with your name on it."),
("c02", "c02_n3", "N", "Nobody knows what to say. So Dad says there's cake."),
("c02", "c02_n4", "N", "Rosie tries to give it back. She holds your hand and squeezes, as hard as she can. Now you've got no superpower, and a very flat hand."),
("c02", "c02_n5", "N", "On Monday, she goes to school. She forgets to let go of the front door."),
("c02", "c02_m1", "MOM", "Somebody has to stay with her. Just until she gets used to it."),
("c02", "c02_n6", "N", "Everybody looks at you. So that's your job now. You carry her lunch box, a bag of door handles, and a list of excuses."),
("c02", "c02_b1", "BEN", "It was like that when we got here."),

# c03 AT FIRST: training, fame, the frame
("c03", "c03_n1", "N", "At first, it's a disaster. She leans on the bus stop, and the bus stop lies down. She throws one snowball. They find it in the next town."),
("c03", "c03_n2", "N", "So you train her, with eggs. Day one, twelve eggs, no survivors. Day nine, one egg lives. You call him Steve."),
("c03", "c03_n3", "N", "You write it all down. How to open a door. How to stroke a dog. How to hug Mom. On every page, it says, slowly."),
("c03", "c03_n4", "N", "And then she gets good. She pulls the snow plough out of the river. She pushes a whole train up the hill, because the driver said please."),
("c03", "c03_n5", "N", "Wherever she runs, you run behind her with the lunch box. She never waits. You're getting really fast. Nobody notices."),
("c03", "c03_n6", "N", "And every evening, you two take the short way home, over the ice rink. You run, you dive, and you slide on your bellies, right out of the back door."),
("c03", "c03_r1", "ROSIE", "On three!"),
("c03", "c03_n7", "N", "Soon the whole town loves her. There's a Rosie pizza. A man in the street stops you, and asks for a photo. He means, could you take it?"),
("c03", "c03_n8", "N", "Then one night, you hear something on the stairs. It's Grandma. She's taking your name off the empty frame. She's trying to be very quiet about it."),

# c04 THE TURN: the bag
("c04", "c04_n1", "N", "In January, the television comes. The strongest girl in the world, live. The man with the microphone has a question for you, too."),
("c04", "c04_h1", "HOST", "And who are you? The driver?"),
("c04", "c04_n2", "N", "Rosie opens her mouth to say it. But the music's already playing."),
("c04", "c04_n3", "N", "At home, you watch it again. Under her face, it says ROSIE. Under your face, it says BAG."),
("c04", "c04_n4", "N", "On Tuesday, the whole school calls you Bag."),
("c04", "c04_n5", "N", "On Thursday, in the canteen, Rosie's holding up the drinks machine, because somebody lost a coin. She's hungry. So she shouts."),
("c04", "c04_r1", "ROSIE", "Ben! Lunch box!"),
("c04", "c04_n6", "N", "She doesn't mean it like that. But it's very quiet. And then somebody laughs."),
("c04", "c04_b1", "BEN", "Carry it yourself. You're the strong one."),
("c04", "c04_n7", "N", "You put the lunch box on the floor, and you walk out. Ten steps. Twenty steps. Thirty."),
("c04", "c04_n8", "N", "One more step. And behind you, something very heavy falls down."),
("c04", "c04_n9", "N", "Nobody's under it. This time. But Rosie's looking at her hands. She tries to pick it up again. It doesn't move."),

# c05 MIDPOINT: live TV; thirty steps
("c05", "c05_n1", "N", "She doesn't tell anybody. On Friday, you walk past her room, and she lifts up her bed to find a sock. It works. So she thinks it was just a bad day."),
("c05", "c05_n2", "N", "On Saturday, she's on television again. Five million people. A big stage. A red car. And you two still aren't talking. So you're at home on the sofa, with Omar. And Steve."),
("c05", "c05_n3", "N", "She puts her hands under the car. She pulls. And you know that face. You had it on your birthday."),
("c05", "c05_n4", "N", "Nothing happens."),
("c05", "c05_h1", "HOST", "Maybe she left it in her bag!"),
("c05", "c05_n5", "N", "Everybody laughs. You waited for this, a little bit. You thought it would feel better."),
("c05", "c05_n6", "N", "Omar isn't laughing. He's got your notebook. Every egg, every door, every train. He's looking for the one thing that's on every page."),
("c05", "c05_o1", "OMAR", "Ben. On Thursday, when it fell. Where were you?"),
("c05", "c05_b1", "BEN", "Walking away."),
("c05", "c05_o2", "OMAR", "How far?"),
("c05", "c05_n7", "N", "Thirty steps."),
("c05", "c05_n8", "N", "She was never strong when you weren't there. Not once. The power didn't go to the wrong kid. It just needs two."),

# c06 LOW POINT: the arm in the photo
("c06", "c06_n1", "N", "Rosie comes home late, and she locks her door. On Sunday evening, you pick up the lunch box, and you go to look for her. But Grandma's sitting on the stairs, under her photo. The one with the train."),
("c06", "c06_g1", "GRANDMA", "Look at the edge."),
("c06", "c06_n2", "N", "You've walked past it ten thousand times. There, at the very edge, the frame cuts somebody off. You can only see an arm. It's holding a sandwich."),
("c06", "c06_g2", "GRANDMA", "That's my brother. Walter."),
("c06", "c06_n3", "N", "He carried her lunch for eleven years. Nobody ever asked who he was. One day, he got tired of it, and he moved to the sea."),
("c06", "c06_n4", "N", "The next morning, she couldn't lift a chair. She told everybody she'd retired."),
("c06", "c06_g3", "GRANDMA", "I knew. I was too proud to tell him. And then I took your name down."),
("c06", "c06_n5", "N", "You look at the other photos. Great-grandpa's boat. There's an arm. Mom's tractor. There's an arm, with flour on it. That's Dad. He's never been more than thirty steps away. So nobody ever noticed."),
("c06", "c06_b1", "BEN", "Where's Rosie?"),
("c06", "c06_n6", "N", "She's at the ice rink. The whole town is there tonight, to cheer her up. And it's been snowing for three days. All of it is on the roof."),

# c07 CLIMAX: stay
("c07", "c07_n1", "N", "Eight hundred people are clapping. Somebody's put a snow plough on the ice for her. Rosie doesn't even look at it. She's looking at the doors."),
("c07", "c07_n2", "N", "You come in through the back door. It's the wrong end. She's a hundred steps away."),
("c07", "c07_n3", "N", "First, there's just a small crack. It sounds like a very big egg."),
("c07", "c07_n4", "N", "And then the roof comes down. Not all of it. Not yet. One long beam bends, right over the front rows."),
("c07", "c07_n5", "N", "Rosie runs under it, and puts up both hands. She knows she isn't strong. She does it anyway."),
("c07", "c07_n6", "N", "Everybody's running out. You're the only one who's running in."),
("c07", "c07_n7", "N", "Eighty steps. Sixty. Forty. The beam comes down. Thirty-two. It touches her hands. Thirty-one."),
("c07", "c07_n8", "N", "Thirty. And Rosie stands up. And the whole roof goes up with her."),
("c07", "c07_r1", "ROSIE", "BEN?"),
("c07", "c07_n9", "N", "Eight hundred people, two doors. Mom's holding the doors open, with Dad right behind her. It still takes five minutes. And you stand next to Rosie. You can't lift. You can't help. You can only not leave."),
("c07", "c07_r2", "ROSIE", "It's going to fall! Go! Run!"),
("c07", "c07_b1", "BEN", "If I go, it falls."),
("c07", "c07_n10", "N", "A piece of roof as big as a car lands right behind you. Your legs would really like to go home. So you open the lunch box."),
("c07", "c07_b2", "BEN", "Cheese or ham?"),
("c07", "c07_r3", "ROSIE", "Cheese."),
("c07", "c07_n11", "N", "The last person out is Omar. He's carrying Steve. And then the front doors disappear, under a mountain of snow. Now there's nobody left. Just you two, and a roof."),
("c07", "c07_n12", "N", "So there's only the back door, a hundred steps away. And if she lets go, it all comes down."),
("c07", "c07_n13", "N", "You look at the ice. She looks at the ice. You've gone home this way every evening for six weeks."),
("c07", "c07_r4", "ROSIE", "On three?"),
("c07", "c07_n14", "N", "Three. She throws the roof up into the air. You grab her sleeve. And you run. You've been running behind her for six weeks. You're the fastest boy in town. Nobody ever noticed."),
("c07", "c07_n15", "N", "Then you throw the lunch box onto the ice, you both dive onto it, and you slide. Behind you, the whole roof comes down, row after row after row."),
("c07", "c07_n16", "N", "And you shoot out of the back door, into eight hundred pairs of boots."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Nobody got hurt. The lunch box is completely flat. It's in the town hall now, behind glass."),
("c08", "c08_n2", "N", "The man with the microphone comes back. He only wants to know one thing."),
("c08", "c08_h1", "HOST", "So which one of you is the strong one?"),
("c08", "c08_r1", "ROSIE", "Yes."),
("c08", "c08_n3", "N", "Grandma writes a letter to the sea. It's fifty years late. On Sunday, Walter comes, by train. He's brought sandwiches."),
("c08", "c08_n4", "N", "They look at each other for a while. And then Grandma picks up the train. Just to check."),
("c08", "c08_n5", "N", "Omar makes a list of who carries whose lunch. It's much longer than anybody thought. Next to his own name, he draws a very small egg."),
("c08", "c08_n6", "N", "And on the stairs, the last frame isn't empty any more. It's a girl, holding up a snow plough. And right next to her, in the middle of the picture, there's a boy with a sandwich."),
("c08", "c08_n7", "N", "Monday, four o'clock. Somebody's put the anvil on the homework again."),
("c08", "c08_r2", "ROSIE", "Ben? Can you come here for a second?"),
("c08", "c08_n8", "N", "She's wearing the cape. It still says BEN. She doesn't want to change it."),
("c08", "c08_n9", "N", "So who's standing next to you... just outside the picture?"),
]

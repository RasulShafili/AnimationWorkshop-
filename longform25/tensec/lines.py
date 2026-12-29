"""What If You Had Super Strength for Only 10 Seconds a Day? - script v2 after a critic, 2026-12-30 (night build, owner: "as many films as you can until morning, with checks").
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
RULE: Ben claps ONCE and is the strongest person in the world for exactly ten seconds. One time a day. It comes back at midnight. Only HIS clap counts. After ten seconds he is as weak as before (he cannot open jam).
PRICE: he can never clap for anybody. So he keeps his hands in his pockets, also at his sister's show.
LOOPHOLE, planted in c02: one clap just before midnight + one just after = twenty seconds. Omar always falls asleep before he can see it.
THEME: a day has 86,400 seconds. What do you do with the other 86,390?
PLACE: Bellwater, small summer town on a hill above a deep lake; Main Street runs straight down from the fair to the water; clock tower half way.
HEART OBJECTS: hands in pockets; Omar's stopwatch; the front row ticket; the jam jar.
RUNNING GAGS: jam; the mosquito; Omar asleep; the blue bear; Mr. Bell's hat; the cat who does not want to leave.
CAST: BEN, ROSIE 14 (tells jokes on a small stage), OMAR (stopwatch), BELL (70, ice cream van); silent: Iron Ida (arm wrestling champion), man with the very big spanner, cat, fair crowd.
TURN 38 %: he spends the seconds on a prize, forty minutes later he claps and nothing happens. LOW: he does not clap for Rosie. CLIMAX: he must WAIT, then twenty seconds, then his own weak arm.
Nobody gets hurt. L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: the truck and the cat, in real time
("c01", "c01_n1", "N", "You clap once. And for ten seconds, you're the strongest person in the world."),
("c01", "c01_n2", "N", "Ten. You pick up the truck. Nine. There's your ball. Eight. There's also a cat."),
("c01", "c01_n3", "N", "Seven. The cat likes it under there. Five. Please, cat. Three. Good cat. Two. You put the truck down. One."),
("c01", "c01_n4", "N", "Zero. And now you can't open your lunch box."),
("c01", "c01_r1", "ROSIE", "Give it here."),
("c01", "c01_n5", "N", "That's the deal. One clap. Ten seconds. Then nothing, until midnight."),
("c01", "c01_n6", "N", "In three weeks, a giant wheel full of people is going to roll through your town. You'll need twenty seconds. You've got ten."),

# c02 SETUP: mosquito, jam, Omar, midnight, never clap
("c02", "c02_n1", "N", "The next morning, there's a mosquito in the kitchen. You clap. You miss. Then you open the fridge, and the whole door comes with you."),
("c02", "c02_n2", "N", "Ten seconds later, the door's as heavy as a door. It lands on your foot. And that was it for today."),
("c02", "c02_n3", "N", "The rest of the time, you're not strong at all. In your house, your little sister opens the jam."),
("c02", "c02_n4", "N", "Your best friend Omar owns a stopwatch. He's been waiting his whole life for this. He tests you for a week."),
("c02", "c02_o1", "OMAR", "Always ten. Never eleven. I even asked nicely."),
("c02", "c02_n5", "N", "It has to be your own clap. It works once a day. And at midnight, exactly, it comes back."),
("c02", "c02_n6", "N", "So what if you clap just before midnight, and again just after? Omar really wants to see that. He's fallen asleep three nights in a row."),
("c02", "c02_n7", "N", "But there's one problem. One little clap costs you the whole day. So you can't clap at a concert. You can't clap at a birthday. You can't even clap at a mosquito."),
("c02", "c02_n8", "N", "So from now on, your hands live in your pockets. And you don't tell Rosie why. She puts everything in her jokes."),
("c02", "c02_r1", "ROSIE", "Are your hands cold?"),
("c02", "c02_b1", "BEN", "Very."),
("c02", "c02_n9", "N", "It's July."),

# c03 AT FIRST BRILLIANT: ten planned seconds a day; the fair; Rosie's jokes
("c03", "c03_n1", "N", "At first, it's brilliant. A day has eighty-six thousand four hundred seconds. And Omar plans ten of them, very carefully."),
("c03", "c03_n2", "N", "Monday. A car is stuck in a ditch. You lift it out. There are four seconds left, so you turn it round. Now it's a good parking space."),
("c03", "c03_n3", "N", "Tuesday. A tree is lying across the road. You throw it away. It goes up. And up. You and Omar spend the last four seconds running."),
("c03", "c03_n4", "N", "Wednesday. You carry Omar's piano up to the third floor. On the second floor, Omar says zero."),
("c03", "c03_n5", "N", "The piano lives on the second floor now."),
("c03", "c03_n6", "N", "Nobody knows it's you. In the newspaper, they call him Mr. Ten. You cut it out and hide it under your bed. It takes you three tries to cut the paper."),
("c03", "c03_n7", "N", "And at the top of Main Street, they're building the summer fair. The Big Wheel is as high as the clock tower. One man with a very big spanner checks every bolt. Twice."),
("c03", "c03_n8", "N", "There's a small stage, too. That's where Rosie's going to tell her jokes. She's been practising on you since she was six."),
("c03", "c03_r1", "ROSIE", "My brother tried to hit a mosquito. It felt so sorry for him, it bit itself!"),
("c03", "c03_n9", "N", "You laugh so much that your hands jump out of your pockets. They stop one inch apart."),
("c03", "c03_n10", "N", "That was close."),

# c04 THE TURN: the bear, then the ice cream van
("c04", "c04_n1", "N", "Friday. First night of the fair. Iron Ida has never lost at arm wrestling. If you beat her, you win a blue bear, as big as a sofa."),
("c04", "c04_o1", "OMAR", "Ben. It's only eight o'clock. There's a lot of today left."),
("c04", "c04_n2", "N", "But everybody's looking at your arms. And somebody laughs. So you take your hands out of your pockets."),
("c04", "c04_n3", "N", "One clap. Three seconds. Iron Ida lands softly in the candyfloss."),
("c04", "c04_n4", "N", "And then the whole fair claps. For you. It's the best sound you've ever heard."),
("c04", "c04_n5", "N", "Forty minutes later, you're still carrying the bear. And at the bottom of the hill, an ice cream van starts to roll."),
("c04", "c04_n6", "N", "It's Mr. Bell's. He's inside. He's got his back to the lake, and he's looking for the chocolate sauce."),
("c04", "c04_n7", "N", "You drop the bear. You run. You clap. Nothing happens. You clap again. You clap all the way down to the water."),
("c04", "c04_n8", "N", "The van goes in like a very big ice cube."),
("c04", "c04_n9", "N", "Mr. Bell climbs out of the window. He's wet up to his hat, but he's fine. He had that van for forty years. He looks at you. You're standing there, still clapping."),
("c04", "c04_y1", "BELL", "It isn't that funny, son."),
("c04", "c04_n10", "N", "So you make a new rule. No more prizes. No more fun. From now on, every single second is for somebody who needs it."),

# c05 COST: Rosie's show
("c05", "c05_n1", "N", "Saturday. Rosie's first show. Forty chairs. Thirty-one people. You're in the front row, with your hands in your pockets."),
("c05", "c05_r1", "ROSIE", "My brother's so weak, the jam opens him!"),
("c05", "c05_n2", "N", "They love it. They love all of it. And at the end, everybody claps. Even Iron Ida. Even Mr. Bell, and he had a terrible week."),
("c05", "c05_n3", "N", "But Rosie isn't looking at them. She's looking at you."),
("c05", "c05_n4", "N", "It's nine o'clock. There are three hours of today left. Somebody might need it. You smile at her, as hard as you can."),
("c05", "c05_n5", "N", "She waits. You can see the exact second when she stops waiting."),
("c05", "c05_r2", "ROSIE", "Was it that bad?"),
("c05", "c05_b1", "BEN", "No! It was great! I just can't clap."),
("c05", "c05_r3", "ROSIE", "Everybody can clap, Ben."),
("c05", "c05_n6", "N", "You could tell her. But then somebody screams, over by the swings. So you run."),
("c05", "c05_n7", "N", "It's a rubber spider. You scream, too."),
("c05", "c05_n8", "N", "When you come back, the stage is dark. There's a ticket on your chair. Front row, for tomorrow. She's crossed out your name."),
("c05", "c05_n9", "N", "And at midnight, you've still got all ten seconds. You saved them the whole day. For nobody."),

# c06 LOW POINT: the other 86,390
("c06", "c06_n1", "N", "Sunday. Last day of the fair. You sit on the steps of the clock tower, and you watch everybody. Just in case."),
("c06", "c06_o1", "OMAR", "You know there are eighty-six thousand three hundred and ninety other ones, right?"),
("c06", "c06_b1", "BEN", "Other what?"),
("c06", "c06_o2", "OMAR", "Seconds. You don't need to be strong to say sorry."),
("c06", "c06_n2", "N", "You think about that. It takes you about four seconds. Then you get up and run."),
("c06", "c06_n3", "N", "But there's nobody on the small stage. Mr. Bell says she didn't feel very funny tonight. She wanted to be somewhere high and quiet."),
("c06", "c06_n4", "N", "You look up. The Big Wheel. Last ride of the summer. She's in the top cabin, all alone."),
("c06", "c06_n5", "N", "It's two minutes to midnight. And next to your foot, something falls into the grass. It's a bolt. It's as long as your arm."),
("c06", "c06_n6", "N", "The man with the spanner looks at the bolt. Then he looks up. And the Big Wheel turns once more. And leaves."),

# c07 CLIMAX: wait, twenty seconds, then the jam arm
("c07", "c07_n1", "N", "It rolls out of the gate quite slowly, with all its lights on. Twenty cabins, swinging like lamps. Forty people, screaming in a circle."),
("c07", "c07_n2", "N", "Main Street goes down. All the way down. And at the bottom, there's the lake."),
("c07", "c07_o1", "OMAR", "It's a hundred tons! You can stop it in ten seconds! And then what? Then it just rolls again!"),
("c07", "c07_b1", "BEN", "Omar. What time is it?"),
("c07", "c07_n3", "N", "Omar looks at his watch. Then he looks at you. And for the first time in his life, he's awake."),
("c07", "c07_n4", "N", "One minute to midnight. If you clap now, you've got ten. If you wait, you've got ten to stop it, and ten more to push it back. So you run next to the wheel. And you wait."),
("c07", "c07_n5", "N", "It eats a lamp post. It eats the bakery sign. Everybody's shouting at you to do something. And you wait."),
("c07", "c07_n6", "N", "Up in the top cabin, Rosie sees you. You're right there. You've got your hands in front of you. And you're not clapping. Again."),
("c07", "c07_r1", "ROSIE", "BEN! PLEASE!"),
("c07", "c07_o2", "OMAR", "NOW!"),
("c07", "c07_n7", "N", "You clap. Ten. You jump in front of it. Eight. Your shoes cut two long lines into the street. Six. The clock tower goes past. Three. You can smell the lake. Two. It stops. One."),
("c07", "c07_n8", "N", "Zero. The Big Wheel is leaning on a boy who can't open jam."),
("c07", "c07_n9", "N", "It starts to roll again. And the clock strikes midnight."),
("c07", "c07_n10", "N", "You let go. You clap. Ten. You catch it. Eight. You push it back up the hill. Five. You jam it between the tower and the big stone steps, very gently, like a bicycle. Two. One."),
("c07", "c07_n11", "N", "It holds. People climb out, one cabin after another. Rosie's cabin is right at the top, next to the clock. Then its door swings open. One of her shoes falls down into the street."),
("c07", "c07_n12", "N", "You run up two hundred steps. You lean out, next to the big hand of the clock. And you catch her arm. Her foot finds the ledge. It's as wide as a pencil."),
("c07", "c07_n13", "N", "There's no clap left. There's just you."),
("c07", "c07_r2", "ROSIE", "Ben, you can't even open jam!"),
("c07", "c07_b2", "BEN", "I know."),
("c07", "c07_n14", "N", "Down in the street, Omar counts. He can't help it. Eight. Nine. Ten."),
("c07", "c07_n15", "N", "You don't let go."),
("c07", "c07_o3", "OMAR", "Eleven!"),
("c07", "c07_n16", "N", "Then the whole street counts. Twelve. Twenty. Thirty. Your arm is shaking, and it hurts, and it's yours. And at forty-one, Iron Ida reaches past you, and pulls you both in."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Nobody got hurt. The clock's been two minutes slow ever since. Nobody wants to fix it."),
("c08", "c08_n2", "N", "You tell Rosie everything. The mosquito. The bear. The pockets. And you say sorry. She's quiet for a long time. Then she opens the jam for you."),
("c08", "c08_n3", "N", "On Tuesday, you pull Mr. Bell's van out of the lake. It takes four seconds. You use the other six to say sorry."),
("c08", "c08_n4", "N", "Iron Ida gets the blue bear. They're very happy."),
("c08", "c08_n5", "N", "And next Saturday, there's a small stage, and three hundred people. There's a ticket on a chair in the front row. This time, your name isn't crossed out. Rosie does the one about the jam."),
("c08", "c08_n6", "N", "It's nine o'clock. There are three hours of today left. Somebody might need it."),
("c08", "c08_n7", "N", "And you take your hands out of your pockets."),
("c08", "c08_n8", "N", "It's the loudest clapping in the world. Hats fly off. The curtain is never seen again."),
("c08", "c08_n9", "N", "Ten seconds later, it's over. You're not strong any more. And you're still clapping."),
("c08", "c08_r1", "ROSIE", "You can stop now."),
("c08", "c08_b1", "BEN", "No."),
("c08", "c08_n10", "N", "So what would you do with your ten seconds? And what would you do with all the others?"),
]

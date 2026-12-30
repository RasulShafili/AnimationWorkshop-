"""What If You Were Super Strong but Only When Nobody Believed in You? — script v1, night build 2026-12-30 (film 5).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER (never explained): everybody near him who thinks he can't makes him stronger. PRICE: one person near him who believes he can, and it is gone.
SETTING: Red Marble, a small railway town in a red desert, under one giant round rock ("the Marble") on a thin stone neck.
HEART OBJECTS: the chalk list with 412 names (one tick for every new believer); Mrs. Cole's piece of string; the pickle jar.
RUNNING GAGS: Rosie "I don't believe it."; Omar "You can do it!"; the pickle jar; Vic's truck.
CAST: BEN, OMAR (17, always believed in him), ROSIE (14, believes nothing), COLE (66, station master), VIC (truck driver); silent: the town, a goat.
TURN 40 %: Omar comes home. LOW 60 %: he sends Omar away, and the town sees him fail. CLIMAX: the Marble rolls; Omar is afraid for him.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: never tell this boy that he can't
("c01", "c01_n1", "N", "This man has just told you that you can't lift his truck. He really shouldn't have said that."),
("c01", "c01_v1", "VIC", "No way. That's impossible!"),
("c01", "c01_n2", "N", "Oh, that's even better. Everybody who thinks you can't do it makes you stronger."),
("c01", "c01_v2", "VIC", "Wow. You're the strongest kid I've ever seen!"),
("c01", "c01_n3", "N", "And that's the problem. One person who thinks you can, and it's gone. So now it's just a truck again."),
("c01", "c01_n4", "N", "There are four hundred and twelve people in your town. And every time you help one, you lose one."),
("c01", "c01_n5", "N", "Above the town, there's a rock as big as a hotel. On Sunday, it's going to roll. By then, they'll all believe in you. And your best friend is going to be the biggest problem of all."),

# c02 SETUP: why he was always weak
("c02", "c02_n1", "N", "Three weeks ago, you're the weakest boy in Red Marble. You can't open a jar of pickles. You've been trying since Christmas."),
("c02", "c02_n2", "N", "And you had one big fan. Omar. He's believed in you since you were four."),
("c02", "c02_o1", "OMAR", "You can do it! You can do it!"),
("c02", "c02_n3", "N", "You can't do it. You never can. Not with Omar shouting next to you. Remember that."),
("c02", "c02_n4", "N", "Then Omar goes to his grandma's, for two weeks. And that evening, a spoon rolls under the fridge."),
("c02", "c02_r1", "ROSIE", "Leave it. You can't even lift a pillow."),
("c02", "c02_n5", "N", "Your sister Rosie doesn't believe in anything. Not in ghosts, not in the weather report, and never, ever in you."),
("c02", "c02_n6", "N", "So you lift the fridge. With one hand. With the milk in it. You're so surprised that you say sorry to the fridge."),
("c02", "c02_r2", "ROSIE", "It's probably empty."),
("c02", "c02_n7", "N", "She says it, and the fridge gets lighter."),

# c03 AT FIRST AMAZING
("c03", "c03_n1", "N", "Rosie is the best battery in the world. You lift the sofa. She says it's a light sofa. You lift the car. She says it was going up anyway."),
("c03", "c03_n2", "N", "But the town needs you more than the sofa does. The baker's van is stuck in the sand. He says, sorry, kid, I need a crane."),
("c03", "c03_n3", "N", "He doesn't need a crane."),
("c03", "c03_n4", "N", "Big Hank says nobody has ever beaten him at arm wrestling. You beat him. He wants to try again. But now he believes in you. So this time, you fly over the fence."),
("c03", "c03_n5", "N", "And that's how you learn the rule. Everybody works only once."),
("c03", "c03_n9", "N", "So you take Rosie everywhere. You pay her in ice cream. One scoop for every I don't believe it."),
("c03", "c03_n6", "N", "So you write a list. Four hundred and twelve names, in chalk, on the garage wall. One line for everybody who believes in you."),
("c03", "c03_n7", "N", "A goat in a well. A train that won't start. A piano, a very big cactus, and a bride who's late. Fifty lines. A hundred. Two hundred."),
("c03", "c03_n8", "N", "And it gets harder and harder to find a street where nobody believes in you."),

# c04 THE TURN: the string, and Omar comes home
("c04", "c04_n1", "N", "There's one more person in town that nobody believes. Mrs. Cole, from the station. Every morning, she measures the Marble with a piece of string."),
("c04", "c04_c1", "COLE", "It's moved. Two fingers since Monday. It's going to roll."),
("c04", "c04_n2", "N", "Everybody laughs. That rock's been up there for a million years. They say, go home, Mrs. Cole."),
("c04", "c04_n3", "N", "You don't laugh. You know how that feels."),
("c04", "c04_n4", "N", "So you climb up there at night, to push it back. It's five hundred tons. You take Rosie with you. She says you can't. You push all night. And it moves. One finger."),
("c04", "c04_n5", "N", "One doubter isn't enough. You need a hundred. And while you're thinking about that, the ten o'clock train comes in."),
("c04", "c04_o1", "OMAR", "Ben! They told me everything! I always knew it!"),
("c04", "c04_n6", "N", "You were just carrying his suitcase. With one hand. Now it's sitting on your foot."),

# c05 COST: he sends his best friend away
("c05", "c05_n1", "N", "It doesn't matter who laughs at you now. When Omar's near you, you're as weak as wet bread. And Omar's always near you."),
("c05", "c05_n2", "N", "So you hide from him. Behind the bakery. In a barrel. Under the goat. He finds you every time. And he always brings you lemonade."),
("c05", "c05_b1", "BEN", "Can't you just think I'm useless? Only until Sunday?"),
("c05", "c05_o1", "OMAR", "I tried. All night. I can't do it."),
("c05", "c05_n3", "N", "And you're tired, and you're scared, and there's a rock. So you say it."),
("c05", "c05_b2", "BEN", "Then go away. I was better without you."),
("c05", "c05_n4", "N", "He doesn't shout. He puts the lemonade down, very carefully. And he goes."),
("c05", "c05_n5", "N", "That night, you go up to the rock again. Rosie says you can't. You push, and you push. Nothing. And you don't understand it."),
("c05", "c05_n6", "N", "Then you see him. He's sitting at the bottom of the hill, in the dark, all by himself. Just in case you need somebody."),
("c05", "c05_r1", "ROSIE", "I don't believe in much. But I believe you're an idiot."),

# c06 SUNDAY: the town finds out
("c06", "c06_n1", "N", "Sunday. The whole town's in the square. There's a banner. We believe in you. There's a band. And there's a cake, and it looks like you, a bit."),
("c06", "c06_n2", "N", "They want you to lift the town bell. Only two tons. Four hundred and ten people hold their breath. And they all believe in you. Every single one."),
("c06", "c06_n3", "N", "You pull. You go red. You go purple. The bell doesn't even say ding."),
("c06", "c06_n4", "N", "Then somebody laughs. Then somebody else. Big Hank says it was a trick. The baker says it was a very small van."),
("c06", "c06_n5", "N", "And one after another, four hundred and ten people stop believing in you. They rub out the lines on your wall. They eat the cake."),
("c06", "c06_n7", "N", "Only one person doesn't laugh. He's standing at the very back, behind the ice cream van. But you don't see him."),
("c06", "c06_n6", "N", "It's the worst minute of your life. And then the ground shakes."),
("c06", "c06_c1", "COLE", "Two fingers. I told you. Two fingers!"),

# c07 CLIMAX: the Marble rolls
("c07", "c07_n1", "N", "The stone neck breaks. The Marble leans over, like somebody looking for a coin. And it rolls."),
("c07", "c07_n2", "N", "It rolls over the water tower. It rolls over the old cinema. There's one road down, and the whole town's standing at the end of it."),
("c07", "c07_n3", "N", "Everybody runs. You don't. There are four hundred and ten people here who think you can't do it. You should be the strongest boy in the world."),
("c07", "c07_n4", "N", "So you try the bell again. It doesn't move. Because there's still one. There's always been one."),
("c07", "c07_n5", "N", "And he's running the wrong way. Everybody's running down the road. And Omar's running up. To you."),
("c07", "c07_b1", "BEN", "Omar! Tell me I can't do it!"),
("c07", "c07_o1", "OMAR", "You can't do it."),
("c07", "c07_n6", "N", "He's a terrible liar. The rock takes the bakery."),
("c07", "c07_n7", "N", "And then Omar looks up. He sees how big it is. And he sees how small you are. And he grabs your arm with both hands."),
("c07", "c07_o2", "OMAR", "Ben, don't. Please. You can't. You can't!"),
("c07", "c07_n8", "N", "And this time, he means it. For the first time in thirteen years, Omar doesn't believe in you."),
("c07", "c07_n9", "N", "He's never been so wrong."),
("c07", "c07_n10", "N", "You turn round. You put up your hands. And five hundred tons of rock stop. Like a football."),
("c07", "c07_n11", "N", "Everything's quiet. Then behind you, somebody opens their eyes. Somebody whispers, he did it. And the rock gets heavier."),
("c07", "c07_r1", "ROSIE", "It's hollow! It's from the cinema! It's made of paper! Don't be silly!"),
("c07", "c07_n12", "N", "She's the best in the world at this. Everybody looks at the rock. And everybody thinks, well, yes, probably paper."),
("c07", "c07_n13", "N", "Thank you, Rosie. You push it back up the road. One step. Ten steps. Round the corner, and over the edge, into the old dry lake."),
("c07", "c07_n14", "N", "And it lands. It isn't paper. Every window in town says so."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "So now they all believe in you. All four hundred and twelve. You'll never lift a truck again. You can't even lift the cake that's left."),
("c08", "c08_b1", "BEN", "I wasn't better without you."),
("c08", "c08_o1", "OMAR", "I know. I never believed that."),
("c08", "c08_n2", "N", "They believe Mrs. Cole now, too. When she says it's going to rain, the whole town brings umbrellas."),
("c08", "c08_n3", "N", "The Marble's still in the lake. It keeps the wind out. On hot days, it's the best shade in the desert. The goat lives there."),
("c08", "c08_n7", "N", "And when Vic tells the story in the next town, nobody believes a word of it. It's a pity. You'd be very strong there."),
("c08", "c08_n4", "N", "And in the evening, you sit in the garage with the pickle jar. You've still got a little bit of hope. And you've got Omar."),
("c08", "c08_o2", "OMAR", "You can do it! You can do it!"),
("c08", "c08_n5", "N", "Pop. It took you eight months, and no power at all."),
("c08", "c08_r1", "ROSIE", "I loosened it."),
("c08", "c08_n6", "N", "So what would you choose? To be the strongest person in the world? Or one friend who always believes you are?"),
]

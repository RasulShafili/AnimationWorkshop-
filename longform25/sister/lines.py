"""What If Your Little Sister Secretly Trained You for 10 Years and You Had No Idea? — script v2 after two critics (opening rule v4), 2026-12-28.
Status: SCRIPT v2, waits for the owner's OK. No voices yet. Topic: owner asked for a training story; format proven (grandma version 41 M views), little sister = 0 near-same titles.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
IDEA: every silly game of a small sister was training. Carry me = strength (she got a little heavier every day), peas = reflexes, the floor is lava = jumps,
hold your breath in the tunnel, hide-and-seek = finding people, all the shopping in one trip = carrying many.
WHY: at four she read the museum wall: the volcano Gladys wakes every hundred years, and the next time is a Sunday ten years away. Nobody listens to a four-year-old. Her brother always played.
PORT GLADYS: small island town, pink houses, black sand, a volcano where people dry their socks. 312 steps up to the school.
HEART OBJECTS: pink notebook (99 levels, first page = crayon drawing, last page = Monday: just play); the whistle.
RUNNING GAGS: my legs are tired; peas; socks on the volcano; the piano teacher; Omar's science.
CAST: BEN, ROSIE (14; 4 in the memories), OMAR, MAYOR; silent: piano teacher, eleven children, strong man, uncle in the boat, baker of the cake. Nobody gets hurt.
TURN 38 %: the notebook. MIDPOINT: Sunday, Gladys wakes up; he quits. LOW 62 %: the first page. CLIMAX: the last jump, "Get on."
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: the steps, the van, the tick
("c01", "c01_n1", "N", "Every morning, you carry your little sister to school. On your back. Up three hundred and twelve steps."),
("c01", "c01_r1", "ROSIE", "My legs are tired."),
("c01", "c01_n2", "N", "Her legs have been tired for ten years."),
("c01", "c01_n3", "N", "Today, an empty bread van rolls down the hill. Straight at you."),
("c01", "c01_n4", "N", "You put out one hand. The van stops. The other hand is holding her lunch box."),
("c01", "c01_b1", "BEN", "Since when can I do that?"),
("c01", "c01_n5", "N", "The whole street is staring. Only Rosie isn't surprised. She takes out a small pink notebook. And she ticks a box."),
("c01", "c01_n6", "N", "Your little sister has been secretly training you for ten years. You've got twelve days left. And she won't tell you what for."),

# c02 SETUP: Port Gladys, Omar, the games
("c02", "c02_n1", "N", "The van rolled all the way down from Gladys. That's the volcano. She hasn't moved for a hundred years. The whole town dries its socks on her."),
("c02", "c02_n2", "N", "Your best friend Omar checks the van. Two tons. He checks your arm. He checks the van again."),
("c02", "c02_o1", "OMAR", "Do it again. With my uncle's boat."),
("c02", "c02_n3", "N", "You lift the boat. His uncle is still in it. He doesn't wake up."),
("c02", "c02_n4", "N", "You put the boat down, very quietly. When do you ever lift anything heavy? Oh. Every morning."),
("c02", "c02_n5", "N", "She was four when she first asked you to carry her. The next day, she asked again. And every single day, she weighed a tiny bit more."),
("c02", "c02_n6", "N", "At dinner, she throws peas at your head. You always thought she just hated peas. Nobody has hit you with one since you were twelve."),
("c02", "c02_n7", "N", "And every summer, the same game. The floor is lava. You jump from the shed to the house. You always land one foot short."),
("c02", "c02_r1", "ROSIE", "You touched the floor! Again! From the beginning!"),
("c02", "c02_n8", "N", "You never asked why a four-year-old had a whistle."),

# c03 AT FIRST AMAZING, then the games get strange
("c03", "c03_n1", "N", "At first, it's fantastic. You carry the shopping in one trip. For the whole street."),
("c03", "c03_n2", "N", "At the summer fair, the strongest man in the world asks for your autograph. Then he asks for a hug."),
("c03", "c03_n3", "N", "Omar throws things at you, for science. A shoe. A melon. A bigger melon. You catch them all with your eyes shut."),
("c03", "c03_o1", "OMAR", "What about a cactus?"),
("c03", "c03_b1", "BEN", "No."),
("c03", "c03_n4", "N", "You run across the harbour, on the tops of the boats. You don't even wet a sock."),
("c03", "c03_n5", "N", "Everybody's in a party mood. On Sunday, it's a hundred years since Gladys last woke up. The baker is making a cake that looks just like her."),
("c03", "c03_n6", "N", "But Rosie doesn't care about cake. Every evening, she puts her hand on the ground and counts the little shakes. Last week, one hand was enough. Tonight, she needs both."),
("c03", "c03_n7", "N", "And the games get strange. Hold your breath to the end of the tunnel. Now do it again, and carry the piano teacher."),
("c03", "c03_n8", "N", "Then hide-and-seek. In the dark. With eleven children from your street. You find them all in four minutes."),
("c03", "c03_r1", "ROSIE", "Too slow."),
("c03", "c03_n9", "N", "You don't get a tick."),

# c04 THE TURN: the notebook
("c04", "c04_n1", "N", "Thursday night. Her school bag falls over in the hall. You pick up the whistle. And there's the notebook."),
("c04", "c04_n2", "N", "Ben. Level one, carry me. Level two, peas. Level three, lava. There are ninety-nine levels. Ninety-eight have a tick."),
("c04", "c04_n3", "N", "Every game you ever played is in there. Every summer. Every rainy Sunday. With your times."),
("c04", "c04_n4", "N", "The week you were ill, she sat on your bed and read you comics. It says, rest week."),
("c04", "c04_n5", "N", "The day you both laughed until you couldn't stand up. It says, stomach muscles."),
("c04", "c04_r1", "ROSIE", "You weren't supposed to see that."),
("c04", "c04_b1", "BEN", "Did you ever just want to play with me?"),
("c04", "c04_n6", "N", "You wait for her to say yes. She pulls at a loose thread on her sleeve."),
("c04", "c04_n7", "N", "The last level is ninety-nine. It doesn't have a name. It only has a day. Sunday."),
("c04", "c04_b2", "BEN", "What happens on Sunday?"),
("c04", "c04_n8", "N", "She doesn't look at you. She looks out of the window, at the mountain."),

# c05 MIDPOINT: why; he quits; nobody listens
("c05", "c05_r1", "ROSIE", "Gladys wakes up."),
("c05", "c05_n1", "N", "She was four. Her class went to the museum. Everybody looked at the dinosaur. Rosie looked at the wall behind it."),
("c05", "c05_n2", "N", "Four dates. Four times, Gladys woke up. Always a hundred years apart, to the day. And the next one was in ten years, on a Sunday."),
("c05", "c05_n3", "N", "She told her teacher. She told the mayor. She told a policeman, and she brought a drawing. They all said she was very cute."),
("c05", "c05_n4", "N", "So she went home, to the only person who never laughed at her."),
("c05", "c05_n4b", "N", "She nearly told you, too. But if you laughed, there'd be nobody left."),
("c05", "c05_r2", "ROSIE", "Ben? Will you play with me?"),
("c05", "c05_n5", "N", "That should be enough. But you keep thinking about the comics. She did all the silly voices. And then she wrote down, rest week."),
("c05", "c05_b1", "BEN", "Find another donkey, Rosie."),
("c05", "c05_n6", "N", "On Friday, you don't carry her. She walks up all three hundred and twelve steps by herself. And you see that her legs really do get tired."),
("c05", "c05_n7", "N", "On Saturday, you tell the mayor. Just in case. He laughs so much that he has to sit down."),
("c05", "c05_y1", "MAYOR", "Gladys? She can't even dry a sock!"),
("c05", "c05_n8", "N", "You tell nine people. All nine laugh. It's been one day, and you can't stand it. She's had ten years of it."),

# c06 LOW POINT: the first page
("c06", "c06_n1", "N", "That night, you open the notebook again. This time, you start at the beginning."),
("c06", "c06_n2", "N", "The first page is a drawing, in crayon. A mountain with a big red mouth. A whole town. And one very small boy, carrying everybody."),
("c06", "c06_n3", "N", "Under it, in letters as big as your hand, it says, my brother can do it."),
("c06", "c06_n4", "N", "You were seven. You couldn't open the jam. And she drew you like that anyway."),
("c06", "c06_n5", "N", "Then you turn to the very last page. The one after level ninety-nine. It says, Monday."),
("c06", "c06_n6", "N", "Just play."),
("c06", "c06_n7", "N", "You run to her room. The bed is empty. The whistle is gone. Outside, it's getting light. It's Sunday."),
("c06", "c06_n8", "N", "On the mountain, all the socks catch fire."),

# c07 CLIMAX: every game
("c07", "c07_n1", "N", "First there's a rumble. The band thinks it's the drummer. Then the road behind the cake turns orange."),
("c07", "c07_n2", "N", "Everybody runs to the harbour. But the lava is already in Main Street. It cuts the town in half. And half the town is on the wrong side."),
("c07", "c07_n3", "N", "Then you hear a whistle. She's at the top of the old bell tower. She can see everything from there."),
("c07", "c07_r1", "ROSIE", "BEN! THE FLOOR IS LAVA!"),
("c07", "c07_n4", "N", "And your feet know exactly what to do."),
("c07", "c07_n5", "N", "Roof. Lamp post. Bus. Statue. You've fallen off your own sofa ten thousand times. It was for this."),
("c07", "c07_n6", "N", "A burning rock comes down, as big as a melon. You duck. You pull the mayor down too. It's just a pea."),
("c07", "c07_n7", "N", "The tunnel is full of smoke. You hold your breath to the end. You're already carrying the piano teacher."),
("c07", "c07_n8", "N", "Two people. Five people. A whole family with a sofa. It's just the shopping, in one trip."),
("c07", "c07_n9", "N", "Omar counts them into the boats. And then he stops counting."),
("c07", "c07_o1", "OMAR", "The children! There are eleven children missing!"),
("c07", "c07_n10", "N", "It's dark. It's loud. They're scared, so they're hiding. Then something sneezes under the baker's counter. You know that sneeze."),
("c07", "c07_n11", "N", "You find all eleven. In three minutes."),
("c07", "c07_r2", "ROSIE", "BETTER!"),
("c07", "c07_n12", "N", "You lift the last child into the boat. You wait for the whistle. Nothing. You look back. The bell tower is standing in a lake of fire."),
("c07", "c07_n13", "N", "She trained you to save the whole town. She never wrote down who comes back for her."),
("c07", "c07_n14", "N", "There's no level for that. You just run."),
("c07", "c07_n15", "N", "The gap is as wide as your garden. From the shed to the house. You always land one foot short."),
("c07", "c07_r3", "ROSIE", "It's too far, Ben! Don't!"),
("c07", "c07_n16", "N", "So you go back. You take the whole street for a run-up. And you jump."),
("c07", "c07_b1", "BEN", "Get on."),
("c07", "c07_r4", "ROSIE", "I'm heavier now."),
("c07", "c07_b2", "BEN", "I know. I was there."),
("c07", "c07_n17", "N", "You lift her up a bit, the same as every morning. And then you jump back. One foot further than ever. With your sister on your back."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Nobody in Port Gladys got hurt. One man lost all his socks."),
("c08", "c08_n2", "N", "The town moves a little further away from Gladys. You carry the houses."),
("c08", "c08_n3", "N", "And when Rosie says something now, the mayor writes it down."),
("c08", "c08_n4", "N", "Omar has started training his goldfish. He won't tell anyone what for."),
("c08", "c08_n5", "N", "On Monday morning, you're both standing at the bottom of the steps. The notebook is full. Rosie takes off her whistle, and gives it to you."),
("c08", "c08_r1", "ROSIE", "My legs are tired."),
("c08", "c08_b1", "BEN", "What level is this?"),
("c08", "c08_n6", "N", "She doesn't say anything. She just holds out her arms, like she did when she was four."),
("c08", "c08_n7", "N", "So you carry her. All three hundred and twelve steps. And halfway up, a pea hits you on the back of the head."),
("c08", "c08_r2", "ROSIE", "Got you."),
("c08", "c08_n7b", "N", "Hang on. How do you catch a pea, when you're carrying the sniper?"),
("c08", "c08_n8", "N", "So which silly game did you play when you were small... and what was it really for?"),
]

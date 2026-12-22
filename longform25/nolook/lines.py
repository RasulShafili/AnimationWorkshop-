"""What If You Could Fly, but Only When Nobody Was Watching? — island/rankzero look, Miko-style narration. Script v3 (critic pass), 2026-12-22.
Status: SCRIPT ONLY, waiting for the owner's OK. New premise (research/backlog/PREMISES_20.md, top of the list).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER (never explained): Ben flies. One pair of open eyes on him and he drops. People count, cameras count, cats count, dogs don't.
FLIP OF HIDDEN STRENGTH: he WANTS everyone to know and can never prove it. The most honest boy in town is called a liar.
HEART OBJECT: Rosie's old sleep mask with two drawn-on eyes. c02 plant, c05 proof, c06 given back, c07 in her pocket, c08.
RUNNING GAGS: arm flapping at "Bird Boy" (insult -> applause at the end); the town thanks "the wind"; cats; Omar's umbrella, bigger every time. OMAR NEVER LEAVES in this film: he goes quiet.
CAST: BEN, OMAR, ROSIE (14), MAX (17, honest sceptic, channel PROVE IT), ALDER (old man), silent: caretaker, cat, baby, cameraman.
TURN 40 %: Max's livestream makes Ben drop old Mr. Alder. MIDPOINT: 400 closed eyes, one peek. LOW 70 %: his first lie.
CLIMAX: thirty thousand people have to close their eyes. The sceptic convinces them. Nobody sees the greatest thing that ever happened.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN — evening balloon festival, 200 m up a torn balloon, Rosie on the rope; everyone looks UP
("c01", "c01_n1", "N", "Your little sister is hanging from a broken balloon. Thirty thousand people are watching. And that's the problem."),
("c01", "c01_n2", "N", "Because you can fly. But only when nobody is watching."),
("c01", "c01_n3", "N", "One pair of eyes, and you drop like a fridge."),
("c01", "c01_n4", "N", "You've told the truth about it for ten years. The whole town calls you a liar."),
("c01", "c01_n5", "N", "And tonight, you have to make every one of them close their eyes."),
("c01", "c01_n6", "N", "Five weeks earlier, you're stuck on the school roof. Again."),

# c02 SETUP
("c02", "c02_n1", "N", "You flew up at six in the morning. Then the caretaker opened his curtains. Now you need a ladder."),
("c02", "c02_o1", "OMAR", "He's sleepwalking! He's very good at it!"),
("c02", "c02_n2", "N", "That's Omar, your best friend. He believes you. Once, he closed his eyes and held your hand, and his shoes got lighter."),
("c02", "c02_n3", "N", "The rules are simple. People count. Cameras count. Cats count. Dogs don't. Nobody knows why."),
("c02", "c02_n4", "N", "When you were seven, you told your whole class. You jumped off the teacher's desk. Twenty-six kids were watching."),
("c02", "c02_n5", "N", "You still have the scar. And the name. Bird Boy."),
("c02", "c02_n5b", "N", "Once, you left your school bag on top of the church tower. As proof. They said it was the wind."),
("c02", "c02_n6", "N", "People flap their arms at you in the corridor. The dinner lady does it with two spoons."),
("c02", "c02_n7", "N", "Your sister Rosie used to believe you. When she was four, she put on a sleep mask, and you flew her around the garden."),
("c02", "c02_n8", "N", "She drew two eyes on it, so the mask could look for her. Now she's fourteen. She thinks it was a swing."),
("c02", "c02_r1", "ROSIE", "If it's true, and nobody can ever see it... what's the point?"),
("c02", "c02_b1", "BEN", "It's still true."),
("c02", "c02_n9", "N", "In five weeks, it will be the only thing between her and the ground."),

# c03 AT FIRST AMAZING — the night sky
("c03", "c03_n1", "N", "But at night, the town closes its eyes. And the whole sky is yours."),
("c03", "c03_n2", "N", "You race the last train. You lie down on a cloud. It's wet. Nobody ever tells you that."),
("c03", "c03_n3", "N", "And since you're up there anyway, you fix things. A kite in a tree. A loose tile. The church clock, wrong since 1974."),
("c03", "c03_n4", "N", "One night, you save a cat from a chimney. The cat looks at you. You both come down the fast way."),
("c03", "c03_n5", "N", "In the morning, people look up, and thank the wind."),
("c03", "c03_n6", "N", "They leave biscuits out for it. The wind likes chocolate."),
("c03", "c03_n7", "N", "So the whole town believes in a wind that fixes clocks. But not in you."),
("c03", "c03_n8", "N", "Omar has an emergency kit. Plasters, a helmet and an umbrella to hide you. It's too small. He buys a bigger one."),
("c03", "c03_n9", "N", "Then a new boy comes to school. Max. He has a channel called Prove It, and two million people watch it."),
("c03", "c03_n10", "N", "He has caught fake ghosts, fake psychics and one fake dentist. He has never lied to anyone. And he has never been wrong."),
("c03", "c03_m1", "MAX", "You're Bird Boy? Great. Fly. I'll wait."),
("c03", "c03_n11", "N", "He waits for forty minutes. You stand there. On the ground."),
("c03", "c03_n12", "N", "That night, Max puts little cameras all over town. He doesn't tell anyone."),

# c04 THE TURN
("c04", "c04_n1", "N", "Two in the morning. Old Mister Alder is up on his roof in his pyjamas, fixing his TV aerial. He slips."),
("c04", "c04_n2", "N", "You catch him in the air. His eyes are shut tight. You carry him down, slowly, past his own bedroom window."),
("c04", "c04_a1", "ALDER", "The wind has hands."),
("c04", "c04_n3", "N", "And then a tiny red light goes on in the hedge. Somewhere, somebody is watching live."),
("c04", "c04_n4", "N", "You drop. Only three metres. But he's eighty-one. He breaks his leg."),
("c04", "c04_n5", "N", "The video shows a dark lawn, an old man in pain, and you, lying on top of him."),
("c04", "c04_n6", "N", "Mister Alder says the wind caught him. That doesn't help. So you tell them the truth."),
("c04", "c04_b1", "BEN", "I was flying him down."),
("c04", "c04_n7", "N", "It's the worst moment in history to say it."),
("c04", "c04_n8", "N", "Nobody flaps their arms anymore. They just cross the street. And at home, Rosie opens an old box."),

# c05 MIDPOINT — the test
("c05", "c05_n1", "N", "The sleep mask. There are pine needles stuck inside the band. The kind that only grow at the very top of the tree."),
("c05", "c05_r1", "ROSIE", "Swings don't go that high."),
("c05", "c05_r1b", "ROSIE", "If I test it alone, they'll just have two liars. We test it in front of everyone."),
("c05", "c05_n3", "N", "The school hall. Four hundred people. Rosie walks up to the microphone, and her knees are shaking."),
("c05", "c05_r2", "ROSIE", "My brother isn't a liar. Close your eyes. Ten seconds. That's all."),
("c05", "c05_n4", "N", "And they do it. For her. One. Two. Your feet leave the floor."),
("c05", "c05_n5", "N", "Five. Six. You're flying over people who know your name. You've waited ten years for this."),
("c05", "c05_n6", "N", "Eight. Max has never closed his eyes for anyone. He opens one."),
("c05", "c05_n7", "N", "You come down on the piano. Every key at once."),
("c05", "c05_n8", "N", "Four hundred people open their eyes. They see you on the floor. Somebody starts to laugh."),
("c05", "c05_n9", "N", "Max doesn't laugh. He's very pale. He says nothing, and he leaves."),
("c05", "c05_n10", "N", "The next day, they don't flap their arms at you. They flap them at Rosie."),

# c06 COST WAVE 2 + LOW POINT — the first lie
("c06", "c06_n1", "N", "On the bus. In her class. She sits very straight, and pretends to read."),
("c06", "c06_n2", "N", "There's only one way to make it stop. On Friday, you pick up the microphone."),
("c06", "c06_b1", "BEN", "I can't fly. I made it up."),
("c06", "c06_n3", "N", "It's the first lie you've ever told. And it's the first time they believe you."),
("c06", "c06_n4", "N", "They even clap. The dinner lady gives you an extra pudding."),
("c06", "c06_o1", "OMAR", "Ten years. I told everyone you don't lie."),
("c06", "c06_b2", "BEN", "I did it for Rosie."),
("c06", "c06_o2", "OMAR", "Did you ask her?"),
("c06", "c06_n5", "N", "Omar still walks home with you. But he doesn't talk. Omar always talks. And at home, the sleep mask is lying on your pillow."),
("c06", "c06_r1", "ROSIE", "So it was a swing."),
("c06", "c06_n6", "N", "You want to say no. You nod."),
("c06", "c06_n7", "N", "You don't fly that night. Or the next one. The church clock stops. The biscuits go soft in the rain."),
("c06", "c06_n8", "N", "Then it's the Sky Festival. Forty balloons, thirty thousand people. Rosie has won a ride. She doesn't look for you."),
("c06", "c06_n9", "N", "You watch from behind the sausage stand. On the ground, like everybody else."),
("c06", "c06_n10", "N", "And at eight minutes past nine, a rope snaps."),

# c07 CLIMAX
("c07", "c07_n1", "N", "The pilot is still on the ground. The balloon isn't. It tears open on the church tower. Rosie falls out, and catches a rope."),
("c07", "c07_n2", "N", "The fire ladder is too short. The helicopter needs twenty minutes. The rope has about three."),
("c07", "c07_n3", "N", "And that's how you got here. On a stage, with a microphone, in front of everyone who ever laughed at you."),
("c07", "c07_b1", "BEN", "Please. Close your eyes."),
("c07", "c07_n4", "N", "Somebody flaps their arms. Nobody closes anything."),
("c07", "c07_n5", "N", "All your life, you wanted just one person to see you fly. Now you need the opposite."),
("c07", "c07_n6", "N", "Then somebody takes the microphone out of your hand. It's Max."),
("c07", "c07_m1", "MAX", "I peeked. In the hall. He was up at the ceiling. And I said nothing. That's the only lie I ever told you."),
("c07", "c07_n7", "N", "Two million people trust Max. You can see what that sentence costs him."),
("c07", "c07_m2", "MAX", "Close your eyes. All of you. Now."),
("c07", "c07_n8", "N", "Old Mister Alder goes first. Then the dinner lady. Then row after row, like lights going out. The cameraman turns his camera to the ground."),
("c07", "c07_n9", "N", "Thirty thousand people, and not one sound. You jump."),
("c07", "c07_n10", "N", "And you fall on your face. Somebody is still looking. It's a baby."),
("c07", "c07_n11", "N", "Babies don't do what they're told. But behind the baby stands Omar. He has the biggest umbrella in the world."),
("c07", "c07_o1", "OMAR", "Five weeks of sunshine! Finally!"),
("c07", "c07_n12", "N", "It opens. And you go up like a rocket."),
("c07", "c07_n13", "N", "Now there's only one pair of eyes left. Hers. She sees her brother in the air. And you start to drop."),
("c07", "c07_b2", "BEN", "Rosie! Don't look!"),
("c07", "c07_n14", "N", "She has one hand on the rope. With the other, she pulls out an old sleep mask."),
("c07", "c07_n15", "N", "She puts it on. And she lets go."),
("c07", "c07_n16", "N", "It's the greatest thing that ever happened in this town. Thirty thousand people were there. Nobody saw it."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "When they open their eyes, two kids are standing on the grass. The rope is empty."),
("c08", "c08_n2", "N", "Then the dinner lady lifts her arms, and she flaps them. Slowly. Then everybody does. This time, it means thank you."),
("c08", "c08_n3", "N", "Now, Max has a new most popular video. It's one minute of black. Forty million people have watched it."),
("c08", "c08_n4", "N", "Mister Alder still leaves biscuits out. But there's a name on the plate now."),
("c08", "c08_n5", "N", "And every night at nine, the whole town closes its eyes for one minute. Even the cats. Omar is working on the cats."),
("c08", "c08_n6", "N", "Rosie stands in the garden. She puts on the mask, and she holds out her hand."),
("c08", "c08_r1", "ROSIE", "Higher than the tree. How high are we?"),
("c08", "c08_b1", "BEN", "Don't look."),
("c08", "c08_n7", "N", "So if you could fly, and nobody could ever see it... would you tell them anyway?"),
]

"""What If You Were Reborn in a Block World? (Part 1) — our own block world and cast (Max, Lily, Jay). ~1,450 words.
L = [(chapter, id, speaker, text)]  speakers: N (narrator, 2nd person = Max), LILY, JAY, MAX, TRADER, BOOK"""
L = [
# c01 cold open — night 100, the siege (payoff in c11)
("c01", "c01_n1", "N", "Night one hundred. You are standing on the wall of a castle you built with your own hands, block by block."),
("c01", "c01_n2", "N", "Below you, ten thousand monsters. Above you, something with wings so big it blocks out the moon."),
("c01", "c01_jay1", "JAY", "Max... how many lives do you have left?"),
("c01", "c01_n3", "N", "One. You have one life left. And tonight you are going to need it. So how did you get here?"),
# c02 how it started
("c02", "c02_n1", "N", "One hundred days ago it was three in the morning. You, Lily and Jay were playing a block game on a video call. Just one more night, you said."),
("c02", "c02_lily1", "LILY", "Max, your screen is glowing. Like, really glowing."),
("c02", "c02_n2", "N", "There is a flash. Your room is gone. You wake up on soft square grass, under a square sun, and your hands are... blocks."),
("c02", "c02_n3", "N", "Above your head floats a red bar. Ten hearts. Below it, a word you have seen a thousand times on a screen. Survive."),
("c02", "c02_jay1", "JAY", "Bro. We are inside the game. We are actually inside the game!"),
# c03 day one: rules
("c03", "c03_n1", "N", "Day one. You learn the rules fast. You punch a tree, and it drops a perfect cube of wood."),
("c03", "c03_n2", "N", "Four planks make a table. The table makes a sword. A sad, wooden sword, but it is yours."),
("c03", "c03_n3", "N", "Jay decides to test the second rule the hard way. He jumps into a hole to see how deep it is."),
("c03", "c03_jay2", "JAY", "It's fine, it's fine, it's... not fine!"),
("c03", "c03_n4", "N", "Jay dies. Then he pops back into the world, right where you started, with nothing in his pockets. So that is how dying works here. You come back. Or so you think."),
# c04 night one
("c04", "c04_n1", "N", "The sun goes down, and the world changes. The grass turns grey. And then you hear it. Something bouncing."),
("c04", "c04_n2", "N", "Purple cubes with one glowing eye. Gloomers. Ten of them. Then twenty. They do not walk. They hop, and every hop gets closer."),
("c04", "c04_lily1", "LILY", "Into the hill! Dig! Dig now!"),
("c04", "c04_n3", "N", "You dig into the side of the hill like your life depends on it, because it does. Lily seals the hole with the last block of dirt. Three of you in a dark box, listening to things knock on the walls all night."),
# c05 days 2–10: building a life
("c05", "c05_n1", "N", "Day two. You build a real house. Day four, a farm. Day six, Lily finds a grey wolf in the forest and feeds it a bone."),
("c05", "c05_n2", "N", "The wolf follows her everywhere after that. She names him Bolt. Jay names him Bolt the Destroyer. Bolt does not care."),
("c05", "c05_n4", "N", "Day eight. A Gloomer sneaks into the farm at dawn and jumps at Jay from behind. Before you can even turn around, Bolt is already in the air. One bite, and the Gloomer pops into purple smoke."),
    ("c05", "c05_n3", "N", "Day ten. You find a cave. And deep inside it, something you have only seen on a screen. Blue crystal, glowing in the stone."),
# c06 the cave: lives are limited
("c06", "c06_n1", "N", "You swing your pickaxe once. Twice. The crystal breaks. And the floor under you breaks with it."),
("c06", "c06_n2", "N", "Lava. You fall straight into it. Your hearts drain one by one, and the world goes red."),
("c06", "c06_n3", "N", "You wake up next to your bed. Alive. You laugh. And then you see the new number above your head."),
("c06", "c06_max1", "MAX", "Lives... two? Since when do we have lives?"),
("c06", "c06_n4", "N", "Everyone started with three. Nobody told you. And nobody knows what happens when the number reaches zero."),
# c07 days 20–40: extreme growth montage
("c07", "c07_n1", "N", "So you stop playing like it is a game. Day twenty, iron armor. Day twenty five, a crystal sword that hums when you hold it."),
("c07", "c07_n2", "N", "Day thirty, you turn the small house into a fortress. Walls ten blocks high. Towers on every corner. Lava moats, because you are done being the one who falls in."),
("c07", "c07_n3", "N", "Lily builds farms that plant themselves. Jay builds a minecart railway that goes straight through a mountain, and a second railway, just for Bolt."),
("c07", "c07_n5", "N", "Day thirty five. Your first Brute. Three blocks tall, fists like anvils, and you are alone on the wall. You dodge once, twice, and then the crystal sword goes straight through its armor. You stand there shaking. The traders from the village start to clap."),
    ("c07", "c07_n4", "N", "Day forty. A village of square-headed traders appears outside your gate. They want one thing. Crystal."),
("c07", "c07_trader1", "TRADER", "Hmm. Crystal. Hmm. Crystal for a map. Hmm."),
# c08 day 50: Jay down to one life
("c08", "c08_n1", "N", "Day fifty. The map shows a black mountain in the north, and Jay wants to see it first. Alone."),
("c08", "c08_n2", "N", "He gets halfway there before the Brutes find him. Giant horned monsters, three blocks tall, red eyes, fists like anvils."),
("c08", "c08_n3", "N", "Jay loses a life. Then the second. When you and Lily finally reach him, he has one heart, one life, and he is crying."),
("c08", "c08_jay3", "JAY", "One more hit and I'm gone. Like, gone gone."),
# c09 day 60: the temple and the book
("c09", "c09_n1", "N", "Day sixty. At the foot of the black mountain, you find a temple older than anything in this world. Inside, on a stone table, a book."),
("c09", "c09_book1", "BOOK", "Whoever defeats the Void Wyrm may go home. The door opens once. For one player."),
("c09", "c09_n2", "N", "One door. Three friends. Nobody says anything on the long walk back. But everybody is counting."),
# c10 days 70–90: cracks
("c10", "c10_n1", "N", "Day seventy. Jay starts leaving at night. He comes back with diamonds he never shows you, and a sword nobody saw him make."),
("c10", "c10_n2", "N", "Day eighty. Lily trains with you on the wall every morning. Sword against sword, until her blocks are blue with bruises."),
("c10", "c10_lily2", "LILY", "If it comes down to one door, you go. You have a family waiting."),
("c10", "c10_n3", "N", "You do not answer. Because Jay has a family too. And so does she."),
("c10", "c10_n4", "N", "Day ninety. The sky above the black mountain turns purple. The ground shakes every night. Something up there is waking up."),
# c11 night 100: the siege (cold open payoff)
("c11", "c11_n1", "N", "Night one hundred. The Gloomers come first, a purple flood against your walls. Then the Brutes, smashing the gate with their fists."),
("c11", "c11_n2", "N", "You fight on the wall, crystal sword in one hand, a torch in the other. Lily holds the east tower. Bolt holds the stairs."),
("c11", "c11_n5", "N", "A Brute breaks through the gate. You jump off the wall, land on its head, and ride it straight into the lava moat. You jump off at the last second. It does not."),
    ("c11", "c11_n3", "N", "And then the Void Wyrm lands on your castle. Its wings break the towers like they are made of sand. Its breath turns stone into nothing."),
("c11", "c11_n4", "N", "Its tail swings straight at Lily. You jump in front of her. You lose a life. The number above your head turns red. One."),
("c11", "c11_lily3", "LILY", "Max! No!"),
# c12 the fight
("c12", "c12_n1", "N", "That is when Jay comes back. With the sword nobody saw him make. A sword of pure fire."),
("c12", "c12_jay4", "JAY", "I didn't run away. I was making this. For us."),
("c12", "c12_n2", "N", "You go up the Wyrm's back together, block by block, while it tries to throw you off into the dark. Fire on the left wing. Crystal on the right."),
("c12", "c12_n5", "N", "The Wyrm rolls in the sky. Jay slips. One heart left, falling into nothing. You grab his hood with one hand and the Wyrm's spine with the other, and you do not let go of either."),
    ("c12", "c12_n3", "N", "Two swords hit its heart at the same time. The Void Wyrm screams, and breaks into a million glowing cubes that fall like snow."),
("c12", "c12_n4", "N", "Where it fell, a door opens in the air. Behind it, you can see your own bedroom. Your computer. Your bed. Home."),
# c13 the choice — cliffhanger for Part 2
("c13", "c13_n1", "N", "The door says one player. Jay has one life. Lily has three. You have one. You look at each other."),
("c13", "c13_n2", "N", "And then something comes out of the door instead. A giant square hand, from the other side. It grabs Lily, and pulls."),
("c13", "c13_lily4", "LILY", "Max! Don't let go!"),
("c13", "c13_n3", "N", "You catch her wrist. The door starts to close. And the number above your head starts to flash. To be continued."),
("c13", "c13_n4", "N", "If only one of you could go home, who should it be? Tell me in the comments. And subscribe, because in part two, we find out what is on the other side of that door."),
]

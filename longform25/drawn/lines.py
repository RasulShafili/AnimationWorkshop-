"""What If Everything You Drew Came to Life? — island/rankzero look, Miko-style narration. Script v3 (critic pass), 2026-12-22.
Status: SCRIPT ONLY, waiting for the owner's OK. Outline source: research/backlog/OUTLINE_3.md (changed, see NOTES.md).
Lane: the PUBLIC big power (every third film). NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense.
POWER (never explained): INK drawings peel off the page and become real. Pencil and crayon do nothing. Tear the page = paper again. It began on his 17th birthday.
FIX RULE (c03_n2, pays off in c07): a living drawing can be changed by drawing ON it (brakes on the bike -> eyebrows on the dragon).
FEELING RULE (c02_n10): a drawing is born with the feeling you had while drawing it. Everything in the plot follows from this.
RUNNING GAGS: Ben can't draw hands (everything has banana hands); "You're so right, Ben"; the kit (eraser -> mop -> stepladder).
HEART OBJECT: Rosie's crayon drawing OUR FAMILY (she was 7), taped inside the sketchbook cover. c02 plant, c06 ruined, c08 drawn again.
CAST: BEN, OMAR, ROSIE (14), OMAR2 (tall cool copy, too polite), MAYOR, BELL (café owner, 70), HOST (breakfast TV); silent: cat,
bike, sandwich, whale, second moon, knight, ink dragon with Ben's angry eyebrows.
TURN 40 %: the second moon floods a stranger's café. MIDPOINT: Omar Two. LOW 70 %: OUR FAMILY scribbled black. CLIMAX: two tiny lines.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN — storm, harbour, lighthouse beam, a 60 m ink dragon around the tower, ANGRY EYEBROWS clearly visible
("c01", "c01_n1", "N", "A dragon made of ink is wrapped around the lighthouse. Twenty thousand people stare at it. Then they all stare at you."),
("c01", "c01_n2", "N", "Because you drew it."),
("c01", "c01_n3", "N", "Everything you draw comes to life. And you were very angry when you drew this one."),
("c01", "c01_n4", "N", "It only wants one person in this whole town. Your little sister."),
("c01", "c01_n5", "N", "You'll draw a bridge, a whale and a second moon. But by the end, only two tiny lines will matter."),
("c01", "c01_n6", "N", "Thirty days earlier, you're in art class, and you're bored. So you draw a cat."),

# c02 SETUP — rainy harbour town, kitchen, art class
("c02", "c02_n6", "N", "The cat sits up. It peels itself off the page like a sticker. It has little human hands."),
("c02", "c02_n7", "N", "It waves. The art teacher faints into the clay."),
("c02", "c02_n8", "N", "By lunch, the whole school knows. By dinner, there's a TV van in your garden."),
("c02", "c02_n1", "N", "Things like this don't happen in Saltby. Saltby has one lighthouse and four hundred kinds of rain."),
("c02", "c02_n2", "N", "The pen is a present from Omar, your best friend. You turned seventeen yesterday. It cost him four weeks of snacks."),
("c02", "c02_o1", "OMAR", "Now make me taller."),
("c02", "c02_n9", "N", "Omar works out the rules. It started on your birthday. Only ink. And if you tear the page, it's just paper again."),
("c02", "c02_n10", "N", "And a drawing keeps the feeling you had when you drew it. You were bored. That cat will be bored forever."),
("c02", "c02_n3", "N", "The sketchbook is from your sister Rosie. Inside the cover, there's a crayon drawing. She was seven. Our Family."),
("c02", "c02_r1", "ROSIE", "You never draw us."),
("c02", "c02_b1", "BEN", "I will. When I get better at hands."),
("c02", "c02_n4", "N", "You can't draw hands. Yours look like sad bananas."),
("c02", "c02_o2", "OMAR", "So if you could draw a perfect best friend... would you?"),
("c02", "c02_b2", "BEN", "Already got one."),
("c02", "c02_o3", "OMAR", "Correct answer."),
("c02", "c02_n11", "N", "Remember that answer. You won't."),

# c03 AT FIRST AMAZING — every drawing bigger, every feeling visible
("c03", "c03_n1", "N", "At first, it's the best month of your life. You draw a bike when you're excited. It doesn't know how to stop."),
("c03", "c03_n2", "N", "You chase it for two days. Then you draw brakes on it. Now it stops."),
("c03", "c03_n3", "N", "You draw Omar a sandwich when you're hungry. So the sandwich is hungry too. It eats his crisps."),
("c03", "c03_n4", "N", "Rosie gets a pony. You were sleepy when you drew it. It hasn't woken up yet."),
("c03", "c03_n5", "N", "Omar starts an emergency kit. Scissors, an eraser and a cheese sandwich. A real one. He checked."),
("c03", "c03_n6", "N", "Then the mayor is at your door, in the rain."),
("c03", "c03_m1", "MAYOR", "Son. Could you draw us a bridge?"),
("c03", "c03_n7", "N", "It takes a roll of paper as long as the beach. You're proud of every line."),
("c03", "c03_n8", "N", "In the morning, a bridge stands up out of the sea. You can see how proud it is. It stands very straight."),
("c03", "c03_n9", "N", "The town builds a statue of you. It keeps its hands behind its back."),
("c03", "c03_n10", "N", "Next, they want a whale. You draw it at midnight, alone, while Omar waits for you at the cinema."),
("c03", "c03_n11", "N", "So the whale comes out lonely. It follows every boat in the harbour and sings to it."),
("c03", "c03_o1", "OMAR", "I saved your seat. For the whole film."),
("c03", "c03_b1", "BEN", "Sorry. Whale."),
("c03", "c03_n12", "N", "And on day sixteen, the mayor wants one more thing. A second moon."),

# c04 THE TURN — double tide, a stranger pays
("c04", "c04_n1", "N", "Two Moons Over Saltby. A night festival. Twenty thousand tickets."),
("c04", "c04_n2", "N", "You draw it on the roof, with half the town cheering. You feel huge. So the moon comes out huge."),
("c04", "c04_n3", "N", "It's beautiful. It's also a little too close."),
("c04", "c04_n4", "N", "The moon pulls on the sea. That's what makes the tide. And now two of them are pulling."),
("c04", "c04_n5", "N", "At midnight, the harbour climbs out of the harbour."),
("c04", "c04_n6", "N", "It goes down Fish Street and into a tiny café. Mrs. Bell has owned it for forty years."),
("c04", "c04_l1", "BELL", "It's all right, love. I was going to wash the floor anyway."),
("c04", "c04_n7", "N", "Her chairs float past you, one by one."),
("c04", "c04_n8", "N", "You run to tear up the page. But it's in a gold frame, on the mayor's wall."),
("c04", "c04_m1", "MAYOR", "Twenty thousand tickets, son. It's only water."),
("c04", "c04_n9", "N", "You could argue. But outside, they're shouting your name. So you say nothing, and the moon stays."),
("c04", "c04_n10", "N", "Somebody does argue. He's standing right behind you, with wet shoes."),

# c05 COST WAVE 1 + MIDPOINT — Omar Two
("c05", "c05_o1", "OMAR", "She's sweeping the sea out of her café. Go and say sorry."),
("c05", "c05_b1", "BEN", "It's only chairs, Omar."),
("c05", "c05_n1", "N", "You sound exactly like the mayor. Omar's kit has a mop in it now. He goes to help Mrs. Bell."),
("c05", "c05_n2", "N", "That night, you take the pen he gave you. And you draw a better Omar."),
("c05", "c05_n3", "N", "Taller. Cooler. Never busy, never tired. You draw him feeling sorry for yourself. So he feels sorry for you too."),
("c05", "c05_t1", "OMAR2", "You're so right, Ben."),
("c05", "c05_n4", "N", "Omar Two loves all your ideas. He laughs before the joke. His hands are bananas. You stop noticing."),
("c05", "c05_n5", "N", "On Monday, he's sitting in Omar's chair."),
("c05", "c05_n6", "N", "The real Omar looks at him for a while. Then he looks at you."),
("c05", "c05_o2", "OMAR", "You said you already had one."),
("c05", "c05_n7", "N", "He puts something on the table and leaves. It's a cinema ticket. The seat next to his."),
("c05", "c05_b2", "BEN", "What if I drew a third moon?"),
("c05", "c05_t2", "OMAR2", "You're so right, Ben."),
("c05", "c05_n8", "N", "And for the first time ever, you want somebody to tell you you're wrong."),
("c05", "c05_n9", "N", "On Saturday, somebody does. In front of four million people."),

# c06 COST WAVE 2 + LOW POINT — live TV, the page, the scribble
("c06", "c06_n1", "N", "Breakfast television. You, Omar Two and Rosie, on one yellow sofa."),
("c06", "c06_h1", "HOST", "So, Rosie! What's it like to have a genius for a brother?"),
("c06", "c06_r1", "ROSIE", "I miss my brother. And I miss Omar. This one is paper."),
("c06", "c06_n2", "N", "She has your sketchbook. She finds the page. She looks at Omar Two. He looks at her."),
("c06", "c06_t1", "OMAR2", "You're so right, Rosie."),
("c06", "c06_n3", "N", "Rip. He waves with the wrong hand. Then there are two halves of a page on the sofa."),
("c06", "c06_b1", "BEN", "You ruin everything! You can't even draw!"),
("c06", "c06_n4", "N", "You grab the book. It falls open at the cover. Our Family. And you scribble on it, harder and harder, until it's black."),
("c06", "c06_n5", "N", "You have never been this angry. And you're holding the ink pen."),
("c06", "c06_n6", "N", "The black shape opens its eyes. It eats its own page. Then it climbs out of the window, and into the sea."),
("c06", "c06_n7", "N", "They look for it all day. You sit in Mrs. Bell's wet café and draw Our Family again. In pencil. Forty times."),
("c06", "c06_n8", "N", "Every one is better than Rosie's. And every one is wrong."),
("c06", "c06_b2", "BEN", "Mrs. Bell? I'm sorry about the sea."),
("c06", "c06_l1", "BELL", "There. That wasn't so hard. Now do the difficult one."),
("c06", "c06_n9", "N", "The mayor doesn't cancel the festival. Twenty thousand tickets. So two moons come up. And something else comes up too."),

# c07 CLIMAX
("c07", "c07_n1", "N", "And that's how you got here. One dragon, twenty thousand umbrellas, and everybody staring at you."),
("c07", "c07_n2", "N", "It was born angry at one person. Rosie is out on the pier. And it has just seen her."),
("c07", "c07_n3", "N", "You can't tear the page. It ate the page. So you draw a knight. But you're scared, so he hides behind you."),
("c07", "c07_n4", "N", "You draw a bigger dragon. It takes one look and joins the crowd."),
("c07", "c07_n5", "N", "Then the pen is empty. And the dragon comes down the lighthouse, toward your sister."),
("c07", "c07_r1", "ROSIE", "Ben! It's got your eyebrows!"),
("c07", "c07_n6", "N", "She's right. Two thick, angry lines. Yours."),
("c07", "c07_n7", "N", "It's not a monster. It's a drawing. And you've fixed a drawing before."),
("c07", "c07_b1", "BEN", "I need a pen!"),
("c07", "c07_n8", "N", "Somebody pushes through the umbrellas. He has a stepladder, and wet shoes."),
("c07", "c07_o1", "OMAR", "It's a free one. From the bank."),
("c07", "c07_n9", "N", "Omar holds the ladder. Rosie stands completely still, so the dragon puts its head down. Right down. She can smell the ink."),
("c07", "c07_r2", "ROSIE", "Draw faster, please."),
("c07", "c07_n10", "N", "But you can't be angry now. Not even a little. It would feel it."),
("c07", "c07_b2", "BEN", "I was wrong. I'm sorry."),
("c07", "c07_n11", "N", "You say it to her. You say it to Omar. And you mean it. Then you draw two tiny lines."),
("c07", "c07_n12", "N", "The eyebrows tip up in the middle. And the biggest monster in the world looks very, very sorry."),
("c07", "c07_n13", "N", "It picks Rosie up in its terrible banana hands. And it holds her like an egg."),
("c07", "c07_n14", "N", "The mayor looks at the sea around his knees. Then he goes inside, and tears up the moon himself."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Now there's one moon. The sea stays in the sea."),
("c08", "c08_n2", "N", "The dragon runs the lighthouse. It's very good with ships. The whale isn't lonely anymore."),
("c08", "c08_n3", "N", "Rosie found the two halves of Omar Two, and taped him back together. He works in Mrs. Bell's café."),
("c08", "c08_t1", "OMAR2", "Two cakes? You're so right."),
("c08", "c08_n4", "N", "Every Friday, you go to the cinema with the real Omar. You're always early. You save his seat."),
("c08", "c08_n5", "N", "And on Sunday, the three of you sit at the kitchen table, and you finally draw Our Family."),
("c08", "c08_r1", "ROSIE", "The hands are terrible."),
("c08", "c08_b1", "BEN", "I know. Leave them."),
("c08", "c08_n6", "N", "You draw it in crayon, so nobody climbs out. They don't need to. They're all here."),
("c08", "c08_n7", "N", "So if everything you drew came to life... what would you draw first?"),
]

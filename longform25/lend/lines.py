"""What If You Could Lend Your Strength to Anyone? — script v1, night build 2026-12-30 (film 4).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER (never explained): he has the strength of a hundred tons and can lend it, one ton a handshake. PRICE: what is lent, he hasn't got.
SETTING: Port Penny, a small harbour town in high summer: white houses, coral roofs, turquoise sea, a long old wooden pier.
HEART OBJECTS: library cards 1-100 with a stamp (BACK BY SIX); card number one is missing (c02 -> c08); Omar's push-ups (2 -> 11).
RUNNING GAGS: Mrs. Bloom and the bus; Rosie's stamp; the seagull and the biscuit; the dog that walks Pia.
CAST: BEN, ROSIE (14, the librarian), OMAR (17), FINN (70, looks after the pier); silent: MRS. BLOOM (81), PIA (6) and her very big dog, the baker, the town.
TURN 40 %: ten tons don't come back. LOW 62 %: nobody comes back. DISCOVERY: the thief is holding up the pier. CLIMAX: everybody returns a ton.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: an old lady holds up a bus
("c01", "c01_n1", "N", "The old lady from next door is holding up a bus. She's eighty-one. Her cat was under it."),
("c01", "c01_n2", "N", "She isn't strong. You are. She's only borrowed it from you, until six o'clock."),
("c01", "c01_r1", "ROSIE", "Library card, please."),
("c01", "c01_n3", "N", "You've got the strength of a hundred tons. And you can lend it to anybody. You shake hands, and it's theirs."),
("c01", "c01_n4", "N", "There's just one problem. What you lend, you haven't got. So today, you need a little rest after every sandwich."),
("c01", "c01_n5", "N", "But it always comes back at six. Until Friday. On Friday, ten tons don't come home. And you'll have to go out in the dark, and catch the thief."),

# c02 SETUP: how the library began
("c02", "c02_n1", "N", "It used to be easy. You did everything yourself. Can you lift my boat? Can you lift my sofa? Can you hold this cow for a minute?"),
("c02", "c02_n2", "N", "By July, there's a queue outside your bathroom."),
("c02", "c02_n3", "N", "So your little sister Rosie opens a library, in your garage. A hundred tons. A hundred cards. One shelf, one stamp, and one very strict librarian."),
("c02", "c02_r1", "ROSIE", "One ton each. Be nice with it. Back by six."),
("c02", "c02_n4", "N", "Card number one is already missing. Rosie says it's a printing mistake. She says it very fast."),
("c02", "c02_n5", "N", "The first ton goes to Omar, your best friend. He looks at the card. He gives it back."),
("c02", "c02_o1", "OMAR", "No thanks. I'm making my own."),
("c02", "c02_n6", "N", "He's been doing push-ups since June. He can do two."),

# c03 AT FIRST AMAZING
("c03", "c03_n1", "N", "And at first, it's wonderful. The baker picks up his oven, and finds the ring he lost in nineteen ninety."),
("c03", "c03_n2", "N", "Pia is six. She's got a very big dog. Every morning, that dog takes Pia for a walk. Today, Pia takes the dog."),
("c03", "c03_n3", "N", "Mrs. Bloom carries her piano down to the beach, because it's never seen the sea."),
("c03", "c03_n4", "N", "And here's the best bit. At six, they all come back. They shake your hand, and the ton comes home. And every ton comes home with a story."),
("c03", "c03_n5", "N", "When you did it for them, they always said thank you. Now they say something much better. They say, I did it."),
("c03", "c03_n6", "N", "You go to bed every night with a hundred tons, and about forty stories."),
("c03", "c03_n7", "N", "Well. Ninety-nine tons. You really must talk to that printer."),

# c04 THE TURN: Mr. Finn
("c04", "c04_n1", "N", "By August, the whole town's borrowing. At lunch, you're so empty that Omar has to carry your lunch box. He loves it. It's his training."),
("c04", "c04_n2", "N", "Then, on Friday, Mr. Finn comes in. He's seventy. He looks after the old pier, all by himself. He has never asked anybody for anything."),
("c04", "c04_f1", "FINN", "I need ten."),
("c04", "c04_n3", "N", "Nobody's ever asked for ten. So you ask him what it's for. He looks at the door. He looks at the clock."),
("c04", "c04_f2", "FINN", "It's just a small job. I'll be back in an hour."),
("c04", "c04_n4", "N", "You shake his hand. It's a bit wet. And off he goes, with ten tons of you. He's running."),
("c04", "c04_n5", "N", "Six o'clock. Everybody's back, everybody's got a story. Rosie closes the big book. Then she opens it again."),
("c04", "c04_r1", "ROSIE", "Ten are missing. He's overdue."),

# c05 COST: the town decides he's a thief, then nobody comes back
("c05", "c05_n1", "N", "He isn't at home. His bed's empty. His boat's still there, but his big hammer is gone."),
("c05", "c05_n2", "N", "And in a small town, a story grows faster than a boy. By breakfast, he's a thief. By lunch, he's carried away a bank."),
("c05", "c05_n3", "N", "Port Penny hasn't got a bank."),
("c05", "c05_o1", "OMAR", "Maybe he's just late."),
("c05", "c05_b1", "BEN", "He's got ten tons, Omar. What could make him late?"),
("c05", "c05_n4", "N", "Remember that question. It's a better one than you think."),
("c05", "c05_n5", "N", "It's Saturday, the day of the big summer dance. Every single card is out. You've lent ninety, and the thief's got the rest. You can't even lift the stamp."),
("c05", "c05_n6", "N", "Six o'clock. Rosie sits down behind the big book. She's got her stamp ready. Nobody comes."),
("c05", "c05_n7", "N", "Seven o'clock. Nobody. You see the baker walk past, with a ton in his arms. He sees you too. He walks a little faster."),
("c05", "c05_n8", "N", "Because if the thief can keep his, why should they bring theirs back?"),
("c05", "c05_r1", "ROSIE", "They were all so nice with it."),
("c05", "c05_n9", "N", "She waits until it's dark. Then she puts the stamp in the drawer. And you can't even close the garage door for her."),

# c06 DISCOVERY under the pier
("c06", "c06_n1", "N", "So you go out to find him. You're tired, you're angry, and you're about as strong as a wet sock."),
("c06", "c06_n2", "N", "Out on the pier, three hundred people are dancing. There are lights, and a band, and everybody's jumping at the same time."),
("c06", "c06_n3", "N", "You stay down on the beach. And that's when you hear it. Somebody's humming the same song. Under the pier."),
("c06", "c06_n4", "N", "It's black down there. It's cold. And in the middle of it, up to his chest in the sea, there's Mr. Finn."),
("c06", "c06_n5", "N", "He's got the whole pier on his shoulders."),
("c06", "c06_f1", "FINN", "Oh, no. Is it after six?"),
("c06", "c06_n6", "N", "It was only one broken post. He wanted to hold it up for an hour, and mend it, and tell nobody. But when he picked it up, he couldn't put it down again."),
("c06", "c06_n7", "N", "He called. The waves were louder. He's been standing here for thirty hours. He had two biscuits. A seagull took one."),
("c06", "c06_b1", "BEN", "We all said you were a thief."),
("c06", "c06_f2", "FINN", "Well. I am very late."),
("c06", "c06_n8", "N", "You've never been so ashamed in your life. And then, above your head, the second post goes, crack."),

# c07 CLIMAX: the library closes
("c07", "c07_n1", "N", "The pier drops as far as your hand. The band stops. Mr. Finn's knees go into the sand. Ten tons isn't enough any more."),
("c07", "c07_n2", "N", "You push up next to him, with everything you've got. You've got nothing."),
("c07", "c07_n3", "N", "If three hundred people start to run, it all comes down. They have to walk. Slowly. One after another. But who can make a whole town stand in a queue?"),
("c07", "c07_r1", "ROSIE", "The library is closing! Everything back, please! Now!"),
("c07", "c07_n4", "N", "She's standing on the beach, with the big book and the stamp. And nobody in this town has ever dared to run past Rosie."),
("c07", "c07_n5", "N", "So they come down. One after another, very red in the face. Into the water, in their best shoes. The baker's first."),
("c07", "c07_n6", "N", "He shakes your hand. One ton. Stamp. The next one. Two. Stamp. Three."),
("c07", "c07_n7", "N", "And they still tell you their stories, only shorter. I moved the sofa. I won. I danced with my wife, and I lifted her up to the lights."),
("c07", "c07_n8", "N", "Twenty. Your knees stop shaking. Forty. Your back gets straight. Sixty. And slowly, the whole pier starts to go up again."),
("c07", "c07_b1", "BEN", "Mr. Finn. You can let go now."),
("c07", "c07_n9", "N", "He's forgotten how. You take it off his shoulders, very gently, like a wet coat."),
("c07", "c07_n10", "N", "Then somebody screams. Right at the end of the pier, there's Pia, with her very big dog. And between her and everybody else, there's a hole."),
("c07", "c07_n11", "N", "You can't move. You're holding up the pier. All the tons in town are standing here, in the water."),
("c07", "c07_n12", "N", "But one boy never borrowed any. He's running. He jumps. He lies down flat, and holds out his arms."),
("c07", "c07_o1", "OMAR", "Jump! I've got you! I think!"),
("c07", "c07_n13", "N", "He catches her with one hand, and the dog with the other. And he pulls them up. His arms are shaking. Eleven. He can do eleven now."),
("c07", "c07_b2", "BEN", "Whose strength was that?"),
("c07", "c07_o2", "OMAR", "Mine."),
("c07", "c07_n14", "N", "Everybody's off, and everybody's out of the water. Mr. Finn takes off his cap. You give the old pier one last push, out to sea. And you let go."),
("c07", "c07_n15", "N", "A hundred years of pier fall into the sea. It takes four seconds. Then it's quiet, and a seagull lands on the last post."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Rosie counts the cards that night. Three times. Ninety-nine."),
("c08", "c08_n2", "N", "Then she goes a bit pink. She takes a card out of her own pocket. Number one. She's had it since the first of July."),
("c08", "c08_r1", "ROSIE", "You always fall asleep in the garage. Who do you think carries you to bed?"),
("c08", "c08_n3", "N", "She holds it out to you. You put it back in her pocket."),
("c08", "c08_n4", "N", "They build a new pier. All of them, a ton each. Mr. Finn tells them what to do, and he's terrible at sitting down."),
("c08", "c08_n5", "N", "The baker paints the sign. Finn's Pier. And under it, in small letters. Sorry we said you took the bank."),
("c08", "c08_n6", "N", "There's a new rule in the library, too. Back by six. And if somebody's late, go and look for them."),
("c08", "c08_n7", "N", "Omar's at fourteen. He still doesn't want a card."),
("c08", "c08_n8", "N", "And the old lady from next door is holding up a bus again. The cat's fine. It's sitting on the wall. She just likes it."),
("c08", "c08_r2", "ROSIE", "It's five to six, Mrs. Bloom."),
("c08", "c08_n9", "N", "So if you could lend your strength to anyone... who would get it first?"),
]

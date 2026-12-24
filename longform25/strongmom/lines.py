"""What If Your Mom Was Secretly the Strongest Person Alive? — script v2 (after the critic), 2026-12-24 evening.
Status: SCRIPT ONLY, waiting for the owner's OK. No voices made.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes. Summer, small harbour town.
RULE: Mom can lift anything. Everything else about her is ordinary: she gets tired, her hands hurt, her nose itches.
WHY SHE HIDES: when people know, they stop asking how she is and only ask what she can carry. Then Ben does exactly that.
COUNTER: the paper number tickets from the butcher's machine (1 ... 412, 413) and the red "now serving" sign.
HEART OBJECT: the jam jar. c01 "I'm not strong enough" (a white lie), c04 she opens it herself, c06 ticket 413, c08 it is true; then he loosens it for her.
CLIMAX: no lifting helps. She holds the tower, he holds everything else: one finger, one question, forty minutes. She cannot put it down: there is no ground left to put it on. She tried one hand: it dropped.
CAST: BEN, MOM, ROSIE (14), OMAR; silent: mayor, piano lady, sofa man, late man, Grandma, whale.
DAYS: Thursday (0) car, Friday Omar + bus, Saturday whale, Sunday the line, Tuesday ticket 413, Friday the tower is moved (an old pipe breaks under the new place, water washes the sand away all night), Saturday (9) it falls.
DIFFERENT FROM hidden (Ben hides his own power, robot), heavier (a hundred people pull), loser (stadium): nobody else lifts anything here.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 Thursday evening: the power at work, funny; premise; promise
("c01", "c01_n1", "N", "Mom's bringing the shopping home. The bags are in one hand. The car's in the other."),
("c01", "c01_n2", "N", "She puts it down very gently. She even checks that it's straight."),
("c01", "c01_n3", "N", "You jump away from the window. She comes into the kitchen, and gives you a jar of jam."),
("c01", "c01_m1", "MOM", "Ben, can you open this for me? I'm not strong enough."),
("c01", "c01_n4", "N", "Your mom is the strongest person alive. She's kept it secret for seventeen years. And you just happened to look out of the window."),
("c01", "c01_n5", "N", "In nine days, she'll be holding up a clock tower, in front of the whole town. And you'll have to save everybody. With one finger."),

# c02 Thursday evening: the clues, the reason, the promise
("c02", "c02_n1", "N", "You open the jar. You always open the jar. You've been very proud of that, since you were four."),
("c02", "c02_n2", "N", "But now, you start to think. When you were small, she used to vacuum under the sofa. You were on the sofa. So was Grandma."),
("c02", "c02_n3", "N", "And last summer, you wanted more sun in your bedroom. The next morning, you had more sun."),
("c02", "c02_b1", "BEN", "Mom? Did you turn the house around?"),
("c02", "c02_m1", "MOM", "Only a little."),
("c02", "c02_n4", "N", "Then she tells you, very quietly. When she was ten, she lifted a tractor off a dog. The dog was fine."),
("c02", "c02_n5", "N", "But the next morning, there was a line outside her door."),
("c02", "c02_m2", "MOM", "Nobody asked me how I was anymore. They only asked me what I could carry."),
("c02", "c02_n6", "N", "So her family moved away, and she's hidden it ever since. You promise that you won't tell anybody."),
("c02", "c02_n7", "N", "And you don't. For almost eleven hours."),

# c03 Friday and Saturday: it's amazing
("c03", "c03_n1", "N", "Omar is your best friend, so he doesn't count. Mom looks at you for a long time. Then she picks up the garden shed. Omar is in it."),
("c03", "c03_o1", "OMAR", "Again!"),
("c03", "c03_n2", "N", "That afternoon, the school bus gets stuck in the mud. Mom walks around behind it, where nobody can see. The bus comes out. Good girl, says the driver, and he pats the wheel."),
("c03", "c03_n3", "N", "And at home, she cleans under the fridge. Then under the piano. Then under the neighbor's car."),
("c03", "c03_n4", "N", "And she's laughing. You've never seen her laugh like that. It must be hard work, pretending that a bag is heavy."),
("c03", "c03_n5", "N", "Then, on Saturday, there's a whale on the beach. Thirty tons. Two hundred people are standing around it with little buckets."),
("c03", "c03_n6", "N", "The whale is breathing very slowly. You look at Mom. She looks at all those people, and she shakes her head."),
("c03", "c03_b1", "BEN", "Please, Mom."),
("c03", "c03_n7", "N", "She takes off her shoes. She gives you her bag. And she carries the whale into the sea."),
("c03", "c03_n8", "N", "Nobody says a word. The whale swims away. Then two hundred phones come out."),

# c04 Sunday to Tuesday: the line, and THE TURN
("c04", "c04_n1", "N", "On Sunday morning, there's a line outside your door."),
("c04", "c04_n2", "N", "But these are nice people. They really need help. So you make it fair. Omar brings the number machine from the butcher's shop."),
("c04", "c04_n3", "N", "Every ticket has one question on it. What's too heavy? By the evening, four hundred and twelve tickets are gone."),
("c04", "c04_n4", "N", "Number one is a piano. Number nine is a fishing boat. Number thirty is a bridge that squeaks. She holds it up, and Omar puts in the oil."),
("c04", "c04_n5", "N", "You sit at a little table with a big red stamp. Somebody calls you boss. Mom sits down to eat her sandwich. You look at the line. And you stamp the next ticket."),
("c04", "c04_n6", "N", "Number one hundred and six wants to see his sofa by the window. Then he wants to see it where it was before."),
("c04", "c04_n7", "N", "Number two hundred is late for work, and he needs a lift. So Mom picks him up. He meant in the car."),
("c04", "c04_n8", "N", "On Tuesday evening, Mom puts a jar of jam down, right on top of your tickets."),
("c04", "c04_m1", "MOM", "Ben, can you open this for me?"),
("c04", "c04_b1", "BEN", "Mom. You can lift a boat."),
("c04", "c04_n9", "N", "You don't even look up. So she opens it herself. Click. It's a very small sound."),

# c05 Friday: the tower, the price
("c05", "c05_n1", "N", "On Friday, the red sign says four hundred and twelve. The last one. It's the mayor. She wants the clock tower a little to the left. It's for the photos."),
("c05", "c05_m1", "MOM", "It's been there for three hundred years. I don't think it wants to move."),
("c05", "c05_n2", "N", "Mom looks at you. You could say no. But everybody's watching, and they all know your name."),
("c05", "c05_b1", "BEN", "Please, Mom."),
("c05", "c05_n3", "N", "Nine hundred tons. She puts her arms around it, and she moves it. Just a little. And the whole town goes crazy."),
("c05", "c05_n4", "N", "Nobody hears the crack, deep under the ground. It's an old water pipe. All night, the water runs. And it takes the sand away with it."),
("c05", "c05_n5", "N", "You find Mom behind the fish shop, sitting on an empty box. Your sister Rosie is holding ice on her hands. They won't stop shaking."),
("c05", "c05_b2", "BEN", "Mom, they want one more photo."),
("c05", "c05_n6", "N", "It just comes out. Rosie puts down the ice."),
("c05", "c05_r1", "ROSIE", "When did you last ask Mom how she is?"),

# c06 Friday night: LOW, ticket 413
("c06", "c06_n1", "N", "That night, you can't sleep. You count the tickets. A piano. A boat. A sofa. The same sofa."),
("c06", "c06_n2", "N", "You know everything that Mom lifted this week. But you don't know how she is. You never asked."),
("c06", "c06_n4", "N", "And then, at the bottom of the box, there's one more ticket. Number four hundred and thirteen. It's from Tuesday. There's no stamp on it."),
("c06", "c06_n5", "N", "What's too heavy? A jam jar. Who can help? Ben. When? Any evening. I can wait."),
("c06", "c06_n6", "N", "It's Mom's handwriting."),
("c06", "c06_n7", "N", "She took a number. In her own kitchen. And she's been waiting for you since Tuesday."),
("c06", "c06_n8", "N", "When the sun comes up, you run down to the kitchen. Her shoes are gone. There's a note on the table. Gone to say sorry to the tower."),

# c07 Saturday: CLIMAX
("c07", "c07_n1", "N", "It's market day. The square is full. You run through all those people, with the ticket in your hand. And then, crack."),
("c07", "c07_n2", "N", "The ground opens. The clock tower starts to fall, right onto the café. There are forty people inside, and the stones are blocking the door."),
("c07", "c07_n3", "N", "Everybody runs away from it. One person runs the other way."),
("c07", "c07_n4", "N", "She catches it."),
("c07", "c07_n5", "N", "Nine hundred tons, and two hands. She can't put it down. There's no ground left to put it on. So she holds it, and the firefighters start to cut a hole in the back wall."),
("c07", "c07_n6", "N", "The whole town is cheering. Everybody's filming. You're the only one who's looking at her face."),
("c07", "c07_b1", "BEN", "Mom? What's wrong?"),
("c07", "c07_m1", "MOM", "My nose itches."),
("c07", "c07_n7", "N", "It sounds funny. It isn't. She tries to scratch it. One hand, for one second. And the tower drops. Everybody screams."),
("c07", "c07_n8", "N", "She puts the hand back. But now it itches even more. Her arms are shaking. The tower is shaking. And you run, right under nine hundred tons, and you put up one finger."),
("c07", "c07_m2", "MOM", "A little to the left."),
("c07", "c07_n9", "N", "You go a little to the left. She breathes out. The tower stops shaking. And the first people climb out through the wall."),
("c07", "c07_m3", "MOM", "Ben, go away. It's dangerous."),
("c07", "c07_b2", "BEN", "What if it itches again?"),
("c07", "c07_n10", "N", "She thinks about that. And you take the ticket out of your pocket."),
("c07", "c07_b3", "BEN", "Number four hundred and thirteen. How are you, Mom?"),
("c07", "c07_n11", "N", "It's very quiet under there."),
("c07", "c07_m4", "MOM", "I'm so tired, Ben."),
("c07", "c07_b4", "BEN", "I'm sorry. I just kept calling the next number."),
("c07", "c07_n12", "N", "You can't lift a tower. But you can stay. You dry her face. You ask about her week, and this time, you listen. The whale was heavier than it looked."),
("c07", "c07_n14", "N", "And one by one, all over the square, the phones go down."),
("c07", "c07_n15", "N", "After forty minutes, all forty people are out, and three big cranes are holding the tower."),
("c07", "c07_n16", "N", "But Mom's fingers won't let go. So you open them for her. One by one. All ten."),

# c08 RESOLUTION
("c08", "c08_n1", "N", "That evening, there's a jar of jam on the table."),
("c08", "c08_m1", "MOM", "Ben, can you open this for me? I'm not strong enough."),
("c08", "c08_n2", "N", "And this time, it's true."),
("c08", "c08_n3", "N", "You turn it. Nothing happens. You try again. Nothing. But you've been opening these since you were four!"),
("c08", "c08_m2", "MOM", "I always loosened it for you. Just a little."),
("c08", "c08_n4", "N", "You try a towel. You try hot water. You tell the jar how old you are. It takes you eleven minutes. And then, click."),
("c08", "c08_n5", "N", "You, Mom and Rosie eat the whole jar. With spoons."),
("c08", "c08_n6", "N", "On Sunday morning, there's a line outside your door. But nobody's brought anything heavy. They've all brought soup."),
("c08", "c08_n7", "N", "The number machine is on your fridge now. Every evening, somebody takes a ticket. And everybody else has to listen."),
("c08", "c08_n8", "N", "And next Thursday, before Mom comes home, you take the new jar out of the cupboard. And you loosen it. Just a little."),
("c08", "c08_m3", "MOM", "Oh! Look at that. I must be getting stronger."),
("c08", "c08_n9", "N", "So, if your mom could lift anything in the world, would you tell your best friend? Or would you keep her secret?"),
]

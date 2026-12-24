"""What If You Had Infinite IQ but Forgot Everything at Midnight? — script v2 (after the critic), 2026-12-24 (night).
Status: SCRIPT ONLY, waiting for the owner's OK. No voices made.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
RULE: infinite IQ since 1 December, but at midnight everything since 1 December is gone. The IQ stays. Family and November stay.
WAY OUT, possible from the start: whoever meets him just AFTER midnight is still known at breakfast.
COUNTER: the red digital watch on Ben's wrist (08:12 ... 23:59:50 ... 00:01).
HEART OBJECT: Omar's rubber ear from the magic box, with a small tear. JOKE told in two halves across midnight: "What did one eye say to the other eye?" LIE: the lists "How to remember Omar".
CAST: BEN, OMAR (new neighbour since 1 December), ROSIE (14), MOM; silent: three chess players, eighty guests.
DIFFERENT FROM island: no survival, nobody bossed around; the clever thing he builds is a fake memory of his best friend.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 08:12 the power at work, funny; the rule; the promise
("c01", "c01_n1", "N", "There's a boy in your kitchen. You've never seen him before. Pick a card, he says."),
("c01", "c01_b1", "BEN", "Seven of clubs. It's in your left sock."),
("c01", "c01_o1", "OMAR", "I haven't done the trick yet."),
("c01", "c01_n2", "N", "You have an infinite IQ. You can work out anything. The pack is one card short, and his sock has corners."),
("c01", "c01_n3", "N", "But every night, at midnight, you forget. Not just the day. Everything since the first of December."),
("c01", "c01_n4", "N", "So you shake his hand and say, nice to meet you. He smiles. It's the thirty-first time you've met him."),
("c01", "c01_n5", "N", "And tonight, at midnight, you're going to forget him in front of eighty people."),

# c02 08:20 how a day begins
("c02", "c02_n1", "N", "Your sister gives you your phone. There's a video on it, from yesterday. It's you. You're wearing a towel."),
("c02", "c02_b1", "BEN", "Hi. Don't panic. And put some clothes on."),
("c02", "c02_n2", "N", "You look down. You're wearing a towel."),
("c02", "c02_n3", "N", "Nobody knows how it started. On the first of December, you got an endless brain. And a very short memory."),
("c02", "c02_n4", "N", "You still know Mom. You know Rosie. You know everything up to the end of November. But Omar moved in next door on the first."),
("c02", "c02_n5", "N", "So he's always new."),
("c02", "c02_r1", "ROSIE", "He's your best friend. Give it a minute."),
("c02", "c02_n6", "N", "You give it one second. There's jam on his sleeve, and a coin behind his ear. And he bites his lip before a joke."),
("c02", "c02_n7", "N", "Now you know him better than his teachers do. You think that's the same as remembering him."),
("c02", "c02_n8", "N", "He takes a small rubber ear out of his magic box. It has a little tear in it. You hold it, and he whispers into it."),
("c02", "c02_n9", "N", "And the milk comes out of your nose."),
("c02", "c02_o1", "OMAR", "Thirty-one out of thirty-one."),
("c02", "c02_n10", "N", "Then he runs home to get his coat. And on your phone, you find a second video. It's called: don't show Omar."),

# c03 09:00-14:00 at first amazing
("c03", "c03_n1", "N", "But it's the last day of the year. And it's going to be amazing."),
("c03", "c03_n2", "N", "At nine, there's a snowball fight. You throw one. It hits a sign, a bin, a bus stop, and then all four of them."),
("c03", "c03_n3", "N", "At ten, you go shopping with Mom. You tell the cashier the price before she starts. You also tell her that she's getting a cold."),
("c03", "c03_n4", "N", "At eleven, three old men are waiting for you in the park, with three chessboards. They look angry."),
("c03", "c03_n5", "N", "You've never seen them before. You've beaten them thirty times."),
("c03", "c03_n6", "N", "And everywhere you go, Omar goes too. He carries the snacks. He tells you who everybody is, before you have to ask."),
("c03", "c03_o1", "OMAR", "That's Mister Lee. You like him. You don't like his dog."),
("c03", "c03_n7", "N", "The dog looks at you. It remembers."),
("c03", "c03_n8", "N", "Tonight is the big party in the town hall. Omar is doing his magic show, and you're helping. It goes right through midnight."),
("c03", "c03_n9", "N", "You ask him why he picked midnight, of all times. He bites his lip."),
("c03", "c03_o2", "OMAR", "I want to start a joke this year, and finish it next year. With you."),

# c04 15:00 THE TURN — the list
("c04", "c04_n1", "N", "That's when you watch the second video. It's you again. This time, you're whispering."),
("c04", "c04_b1", "BEN", "He's waiting for you to remember something. You won't. So here's a list."),
("c04", "c04_n2", "N", "When he bites his lip, start laughing. When he drops a card, say: like on the roof. Don't ask what happened on the roof."),
("c04", "c04_n3", "N", "He'll think it's coming back. He'll be so happy. And tomorrow, you won't even know that you lied."),
("c04", "c04_n4", "N", "There are twenty-one lists. Every evening, for three weeks, you've made a new one for the next day. You're very thorough."),
("c04", "c04_n5", "N", "You can work out anything. But you can't work out why you feel sick."),
("c04", "c04_n6", "N", "Then Omar drops a card. And for one second, he looks at you. And he waits."),
("c04", "c04_b2", "BEN", "Like on the roof."),
("c04", "c04_n7", "N", "The whole pack falls out of his hands."),
("c04", "c04_o1", "OMAR", "You remember the roof?"),
("c04", "c04_n8", "N", "He tells Rosie. He tells Mom. He tells Mister Lee's dog. And you stand there, and you smile."),

# c05 22:15 the price
("c05", "c05_n1", "N", "At ten in the evening, the hall is full. Omar is wearing his dad's suit. He's told everybody that you're getting better."),
("c05", "c05_n2", "N", "You take a photo of him. You give him the phone, so he can see it. And he swipes one picture too far."),
("c05", "c05_n3", "N", "You could grab it. You've got three whole seconds. That's plenty of time, for you. You don't move."),
("c05", "c05_n4", "N", "He watches one list. Then the next one. He's very quiet."),
("c05", "c05_o1", "OMAR", "The roof was on here?"),
("c05", "c05_n5", "N", "You nod."),
("c05", "c05_o2", "OMAR", "Last week, you remembered my birthday. I ran all the way home to tell my mum."),
("c05", "c05_n6", "N", "In four seconds, you think of nine thousand ways to say sorry. They're all correct. None of them is any good."),
("c05", "c05_o3", "OMAR", "I can be friends with somebody who forgets me. But not with somebody who pretends."),
("c05", "c05_n7", "N", "He picks up his magic box. And he crosses your name off the poster."),

# c06 23:10 low point — thirty-one mornings
("c06", "c06_n1", "N", "You sit on the back stairs. It's ten past eleven. In fifty minutes, you won't even be sad."),
("c06", "c06_n2", "N", "You could just wait. That would be the clever thing to do."),
("c06", "c06_n3", "N", "But Rosie sits down next to you. She's filmed every single morning. She's never shown you before."),
("c06", "c06_n4", "N", "Day one. A boy at the door, with a cake. Hi, I'm Omar. Day two. Hi, I'm Omar."),
("c06", "c06_n5", "N", "Day nine. He practises it in front of the door. Day fourteen. He has a fever, so he shouts it through the window. Hi! I'm Omar!"),
("c06", "c06_n6", "N", "Day twenty. You don't shake his hand. You close the door. He stands there in the snow for a bit. Then he rings again."),
("c06", "c06_n7", "N", "He knew. Every morning, he knew that you'd look at him like a stranger. And he came anyway. Thirty-one times."),
("c06", "c06_n8", "N", "You take your phone. You delete all the lists. Then you write four words on your hand."),

# c07 23:54 CLIMAX
("c07", "c07_n1", "N", "Three minutes to midnight. Omar is alone on the stage. His hands are shaking. The cards go everywhere."),
("c07", "c07_o1", "OMAR", "I need a volunteer."),
("c07", "c07_n2", "N", "Eighty people look at their shoes. And you put your hand up."),
("c07", "c07_n3", "N", "Omar doesn't say a word. But he pulls out the chair."),
("c07", "c07_n4", "N", "You switch off the microphone. This isn't for them. You have two minutes left."),
("c07", "c07_b1", "BEN", "I lied about the roof. And your birthday. I don't remember one single day. I'm sorry."),
("c07", "c07_b2", "BEN", "I've only known you since breakfast. And you're still my best friend."),
("c07", "c07_n5", "N", "Omar bites his lip. Behind him, the big clock jumps. And eighty people start to count."),
("c07", "c07_n6", "N", "Ten. Nine. You look at his face, as hard as you can. The coin. The lip. The jam."),
("c07", "c07_o2", "OMAR", "What did one eye say to the other eye?"),
("c07", "c07_n7", "N", "Three. Two. One."),
("c07", "c07_n8", "N", "A second ago, it was November. Now you're on a stage, and there's gold paper falling on your head."),
("c07", "c07_n9", "N", "And in front of you, there's a boy. You've never seen him before."),
("c07", "c07_n10", "N", "You need one second. The poster says Omar. He's been crying. He's waiting for something. You could smile, and say his name. You could do it perfectly."),
("c07", "c07_n11", "N", "Then you see your own hand. Four words, in your own writing. Let him tell you."),
("c07", "c07_b3", "BEN", "Hi. I'm Ben. Who are you?"),
("c07", "c07_n12", "N", "And his whole face changes. Because it's a real question."),
("c07", "c07_o3", "OMAR", "Hi. I'm Omar. What did one eye say to the other eye?"),
("c07", "c07_n13", "N", "You don't know. You really don't. So he holds a small rubber ear up to his mouth."),
("c07", "c07_o4", "OMAR", "Between you and me, something smells."),
("c07", "c07_n14", "N", "And you laugh so hard that you fall off the chair. It isn't on any list."),

# c08 RESOLUTION: the way out was there all the time
("c08", "c08_n1", "N", "The next morning, there's a boy in your kitchen. He takes a deep breath. Hi, he says. I'm..."),
("c08", "c08_b1", "BEN", "Omar. You're standing on my foot."),
("c08", "c08_n2", "N", "It takes you both a second. You met him at one minute past midnight. And one minute past midnight is today."),
("c08", "c08_n3", "N", "You have an infinite IQ, and it took you thirty-one days to work that out."),
("c08", "c08_n4", "N", "So now, your phone rings every night. One minute after midnight."),
("c08", "c08_o1", "OMAR", "Hi. I'm Omar. You're my best friend. Go back to sleep."),
("c08", "c08_n5", "N", "And every morning, you know him. You're both terribly tired. It's worth it."),
("c08", "c08_n6", "N", "Every midnight still takes December, and now January too. The three old men still hate you. So does the dog."),
("c08", "c08_n7", "N", "Then, one night, it's one minute past midnight, and the phone doesn't ring."),
("c08", "c08_n8", "N", "You lie in the dark. You don't know what you're waiting for. Then you see your hand. Call Omar. And a number."),
("c08", "c08_n9", "N", "It rings for a long time. Somebody picks up. He's half asleep. He's forgotten what day it is."),
("c08", "c08_b2", "BEN", "Hi. I'm Ben. What did one eye say to the other eye?"),
("c08", "c08_n10", "N", "So what would you keep? The cleverest brain in the world... or yesterday?"),
]

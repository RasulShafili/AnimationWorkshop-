"""What If You Saved Everyone but They Forgot You Every Time? — script v2 after two critics (opening rule v4, no flashback), 2026-12-28.
Status: PARKED 2026-12-28, the owner wants a training story instead ("ele olmasin"). Do not build.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER (never explained): he is the strongest person alive. PRICE: whoever he saves forgets him completely, the second they are safe.
WHAT STAYS: writing, photos, and what the hands are used to (Mom's triangle toast, the zip up to the chin). Nobody can say why.
SETTING: Highwick, a mountain town with one cable car; first snow.
HEART OBJECTS: the sticker badge HELLO, I'M BEN (c02 -> c07 forty of them); toast in triangles (c02 -> c03 reveal -> c08); Omar's notebook.
RUNNING GAGS: the baker's free bun for new customers; Mr. Lane's homework; the statue without a face; medals as coasters.
CAST: BEN, OMAR, ROSIE (14), MOM (we meet her as "the landlady"), LANE (maths teacher), BAKER, MAYOR; silent: forty people in the cabin.
TURN 40 %: he has to save Omar. MIDPOINT: he hesitates for one second and somebody gets hurt. LOW 68 %: he leaves home. CLIMAX: forty badges.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: a piano over a school yard
("c01", "c01_n1", "N", "A piano is falling on your maths teacher. You catch it. With one hand."),
("c01", "c01_l1", "LANE", "You saved my life! Thank you! Who are you?"),
("c01", "c01_n2", "N", "You've been in his class for three years."),
("c01", "c01_n3", "N", "You're the strongest person alive. And anyone you save forgets you, the second they're safe. Your name, your face, everything."),
("c01", "c01_n4", "N", "He walks away happy. You put the piano down. On the bright side, he's also forgotten your homework."),
("c01", "c01_n5", "N", "That's ninety-six rescues in Highwick. Nine of them are the same baker."),
("c01", "c01_n6", "N", "There are only two people you must never, ever have to save. You'll save the first one on Friday."),

# c02 SETUP: Highwick, badge, Omar, the landlady, Rosie
("c02", "c02_n1", "N", "Highwick has one mountain, one cable car, and a lot of things that fall. You walk under all of them every morning, for a bun."),
("c02", "c02_n2", "N", "So you wear a sticker. Hello, I'm Ben. You buy them in packs of a hundred. It saves time."),
("c02", "c02_k1", "BAKER", "A new face! First bun is free!"),
("c02", "c02_n3", "N", "It's your ninth free bun. He also gives you a map of the town."),
("c02", "c02_n4", "N", "That's Omar, your best friend. You've never had to save him. He's careful. He wears a bicycle helmet to eat soup."),
("c02", "c02_n5", "N", "He writes down every single save, in a green notebook. So that at least one person knows."),
("c02", "c02_o1", "OMAR", "Number ninety-six. Piano. One hand. Show-off."),
("c02", "c02_n6", "N", "And this is Rosie, your little sister. She has never needed saving in her life. She wants to write more on your sticker. You tell her a name is enough."),
("c02", "c02_n7", "N", "You rent the small room at the top of her house. The landlady is lovely. She takes no money, and she cuts your toast in triangles."),
("c02", "c02_m1", "MOM", "I don't know why I do that. You just look like triangles."),
("c02", "c02_n8", "N", "You always eat it slowly."),

# c03 AT FIRST AMAZING: saves, medals, statue; then the reveal
("c03", "c03_n1", "N", "Most days, it's the best job in the world. You catch a bus. You catch a chimney. You catch a cow. Nobody can explain the cow."),
("c03", "c03_n2", "N", "Every time you save the mayor, he gives you your very first medal. You have six. They make nice coasters."),
("c03", "c03_n3", "N", "The town even builds you a statue. The Unknown Hero. The artist asks if you've ever seen him."),
("c03", "c03_b1", "BEN", "He's taller than that."),
("c03", "c03_n4", "N", "And you get quick at goodbyes. You smile, you wave, and you're around the corner before they ask your name."),
("c03", "c03_n5", "N", "Only the evenings are long. Your landlady sets the table for two. One for her, one for Rosie. Then her hands set a third one. She never knows why."),
("c03", "c03_r1", "ROSIE", "It's been a year, Ben. You have to tell her."),
("c03", "c03_n6", "N", "You did tell her. Once. She was so kind about it. She called a doctor."),
("c03", "c03_n7", "N", "It was the lake road, last winter. The ice broke. You pulled the whole car out of the water with your bare hands."),
("c03", "c03_n8", "N", "She was cold. She was safe. She held your face in both hands."),
("c03", "c03_m1", "MOM", "Thank you. Whose little boy are you?"),
("c03", "c03_n9", "N", "Yours, Mom."),

# c04 THE TURN: Omar
("c04", "c04_n1", "N", "Friday. The whole town is hanging lanterns for the First Snow festival. Omar is on the roof of the cable car station."),
("c04", "c04_n2", "N", "He has the helmet. He has two ropes. He has checked the ladder three times. Nobody checked the roof."),
("c04", "c04_n3", "N", "You hear the crack before you see it. Both ropes hold. The piece of roof they're tied to comes down with him."),
("c04", "c04_n4", "N", "You've got two seconds. You spend a whole one just looking at him, while he reaches for you with both hands."),
("c04", "c04_n5", "N", "Because he still knows you."),
("c04", "c04_n6", "N", "And then you catch your best friend."),
("c04", "c04_o1", "OMAR", "Whoa. Thanks, man! Do we... know each other?"),
("c04", "c04_n7", "N", "He reads your sticker. Then he reads his notebook. It's all there, in his own handwriting. He believes every word. He just can't feel it."),
("c04", "c04_o2", "OMAR", "So you're my best friend. Cool. What's your last name?"),
("c04", "c04_n8", "N", "You help him up. You smile. And for once in your life, you aren't quick enough. He sees your face."),

# c05 MIDPOINT: trying again, then he stops
("c05", "c05_n1", "N", "You try to become his friend again. You know his favourite soup, his shoe size and what he's scared of. It turns out that's very creepy."),
("c05", "c05_o1", "OMAR", "How do you know about the ducks?"),
("c05", "c05_n2", "N", "So on Saturday you decide something. If you never save anyone again, nobody will ever forget you again."),
("c05", "c05_n3", "N", "A flowerpot falls. You look at your shoes. A lady jumps, and she's fine. You feel fantastic."),
("c05", "c05_n4", "N", "Then the baker's ladder starts to slip. You reach out. And just for a second, you think: today, he still knows my name. It's a second too long."),
("c05", "c05_n5", "N", "It isn't a long fall. It's just his leg."),
("c05", "c05_k1", "BAKER", "Ben? It is Ben, isn't it? You were here yesterday."),
("c05", "c05_n6", "N", "For the first time in a year, he remembers you. He's lying in the snow with a broken leg, and he's smiling up at you. You smile back."),
("c05", "c05_n7", "N", "It's the worst thing anybody has ever said to you."),

# c06 LOW POINT: Mom and the photos, he leaves
("c06", "c06_n1", "N", "That night, there's a light on in the kitchen. She's sitting on the floor, with all the old photos."),
("c06", "c06_m1", "MOM", "Rosie says this is you. I can see it's you. I remember buying that jumper. Why don't I remember you?"),
("c06", "c06_n2", "N", "You're in every single picture. You're standing right next to her, with the same smile."),
("c06", "c06_m2", "MOM", "I think I lost you. And I can't even remember how to miss you."),
("c06", "c06_n3", "N", "You make her tea. You don't trust your voice. Then you go upstairs and pack."),
("c06", "c06_r1", "ROSIE", "Where are you going?"),
("c06", "c06_b1", "BEN", "Far away. If I'm not near you, I can't save you."),
("c06", "c06_r2", "ROSIE", "That's the stupidest thing a strong person ever said."),
("c06", "c06_n4", "N", "She's right. You go anyway. You leave the stickers on the table. You won't need them where nobody knows you."),
("c06", "c06_n5", "N", "Sunday evening. First snow. The last bus leaves from the top station. You're the only one who isn't here for the lanterns."),
("c06", "c06_n6", "N", "Then the cable car comes up out of the dark. Forty people. The baker, with his leg in plaster. Omar. Your mom. And Rosie, with your stickers in her pocket. She's coming to stop you."),
("c06", "c06_n7", "N", "And something above you goes ping."),

# c07 CLIMAX
("c07", "c07_n1", "N", "The cable is as thick as your arm. It whips past the station. And you jump, and you catch the end."),
("c07", "c07_n2", "N", "Forty people are hanging over the valley. And they're hanging on you."),
("c07", "c07_n3", "N", "You've never held anything this heavy. Your boots slide, all the way to the edge. Then your heels hit the last bit of wall. For now, it holds."),
("c07", "c07_n4", "N", "If you let go, they fall. If you pull them in, they forget you. Your little sister has her nose against the glass. She's the last one who still knows you."),
("c07", "c07_n5", "N", "Rosie has worked it out too. She pushes the little window open."),
("c07", "c07_r1", "ROSIE", "Ben! Don't you dare be quick!"),
("c07", "c07_n6", "N", "She takes out your stickers and a box of pens. Hello, I'm Ben. And under your name, she writes one more word. Then she needs a second sticker."),
("c07", "c07_n7", "N", "Omar opens the green notebook. He stands on a seat, and he reads it to the whole cabin."),
("c07", "c07_o1", "OMAR", "Number one! The bus! Number two! My neighbour's roof! Number three! All of you, sit down, this takes a while!"),
("c07", "c07_n8", "N", "So you hold on. And you listen to forty people find out who you are. They all start writing."),
("c07", "c07_n9", "N", "The baker. Nine times. The mayor. Six. Mister Lane cries so much that he can't read his own sticker."),
("c07", "c07_n10", "N", "Then the wall cracks. There's only the edge now."),
("c07", "c07_r2", "ROSIE", "Okay! We're ready! Save me, Ben! I'll meet you again!"),
("c07", "c07_n11", "N", "So you pull. One step. One more. For your best friend. For your mom. For the most annoying person in the world."),
("c07", "c07_n12", "N", "The cabin bumps against the station. The door opens. And it goes very quiet."),
("c07", "c07_n13", "N", "Forty people look at you, the way you look at a stranger on a train."),
("c07", "c07_n14", "N", "Then they look down at their own hands."),
("c07", "c07_k1", "BAKER", "Hi, Ben."),
("c07", "c07_n15", "N", "Hi, Ben. Hi, Ben. Forty times. Some of them shake your hand twice."),
("c07", "c07_r3", "ROSIE", "It says here you're my brother."),
("c07", "c07_b1", "BEN", "Yeah."),
("c07", "c07_r4", "ROSIE", "It also says you're an idiot. That's definitely my writing."),
("c07", "c07_n16", "N", "Your mom is the last one out. She has no idea who you are. She walks right up to you, and zips your jacket up to your chin."),
("c07", "c07_m1", "MOM", "I don't know why I did that."),
("c07", "c07_b2", "BEN", "I do."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "She'll never get the seventeen years back. So you start again, on day one. With toast. In triangles."),
("c08", "c08_n2", "N", "It took Rosie four minutes to be annoyed with you again. That's a new record."),
("c08", "c08_n3", "N", "Omar reads the green notebook at lunch, like a novel. He says the best friend is the best character."),
("c08", "c08_n4", "N", "The statue finally has a face. The nose is wrong. You say it's perfect."),
("c08", "c08_n5", "N", "And in Highwick, everybody keeps a sticker on the inside of their coat. Just in case."),
("c08", "c08_n6", "N", "Then, on Monday morning, a second piano falls on Mister Lane."),
("c08", "c08_l1", "LANE", "You saved my life! Thank you! Who are..."),
("c08", "c08_n7", "N", "He stops. He opens his coat. He reads it, slowly."),
("c08", "c08_l2", "LANE", "Ben! You owe me eleven pieces of homework."),
("c08", "c08_n8", "N", "And you've never been so happy to be in trouble."),
("c08", "c08_n9", "N", "So would you save the person you love most... if it cost you every memory they have of you?"),
]

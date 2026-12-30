"""What If the Scariest Girl in School Became Your Bodyguard? — script v1, night build 2026-12-31. First film chosen by numbers (research/deep_dec31).
NARRATION: SECOND PERSON ("you" = the boy in the blue hoodie, 17, smallest of his year; NEVER named), present tense, warm, dry small jokes.
RULE used three ways: Greta never says more than THREE words at once (joke -> pain: after three her voice shakes -> climax: she says seventy).
SETTING: Kettle Lake, winter. School on one shore, town on the other; everybody walks over the ice. Turquoise ice, pink dawns, gold lanterns.
CAUSE: he takes a little red flag from the ice because it looks nice (c03). It marked the thin ice by the old mill (c06). His own fault.
HEART OBJECTS: the receipt (4.35 dollars and a tooth); the red flag; the wall in the boiler room (IS ANYBODY HERE? / YES); the cheese sandwich.
CAST: BEN = "you"; GRETA Grimm (17, 1.88 m, long black hair, black coat, big boots); TOBY (7, little brother, one front tooth missing);
ZADIE (17, best friend, notebook of rumours); BROCK (17, takes lunches); OTIS (11, first year); GRANDPA (Greta's, very small, very kind).
Nobody hits anybody. No love story: friends. Nobody falls into the water.
TURN 40 %: Otis gives him his lunch out of fear. LOW 60-70 %: he calls her a rented monster. CLIMAX: 400 people on thin ice are afraid of the one who can save them.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK: the sandwich comes back
("c01", "c01_n1", "N", "The scariest girl in school has just sat down next to you. And she's brought back your sandwich."),
("c01", "c01_g1", "GRETA", "He ate half."),
("c01", "c01_n2", "N", "And he's very, very sorry about that. Brock's hiding behind a salad."),
("c01", "c01_n3", "N", "Four hundred kids have stopped chewing. Because nobody sits next to Greta Grimm. Nobody even says her name. Last week the fire alarm saw her coming, and it stopped."),
("c01", "c01_n4", "N", "You wait for her to leave. She doesn't leave. She looks at everybody who's looking at you, until they aren't."),
("c01", "c01_g2", "GRETA", "I'm your bodyguard."),
("c01", "c01_b1", "BEN", "My what?"),
("c01", "c01_g3", "GRETA", "Thirty days. Eat."),
("c01", "c01_n5", "N", "Now, you didn't hire her. You've got two dollars and a bus card. So somebody else did."),
("c01", "c01_n6", "N", "And on day thirty, four hundred people will be standing on very thin ice. And every one of them is going to run away from the only person who can save them."),

# c02 WHY HE NEEDS HER, AND WHAT THEY SAY ABOUT HER
("c02", "c02_n1", "N", "To be fair, you do need a bodyguard. You're the smallest boy in your year. Brock eats your lunch every single day. He says it's his hobby."),
("c02", "c02_n2", "N", "So most days, you hide in the boiler room, under the stairs. It's warm, and nobody ever comes. Except once. Somebody wrote on the wall: is anybody here?"),
("c02", "c02_n3", "N", "You wrote: yes. And that was the best talk you had all winter."),
("c02", "c02_n4", "N", "After lunch, Greta walks you to class. She carries your bag with one finger. The corridor opens in front of her like a zip."),
("c02", "c02_n5", "N", "Your best friend Zadie collects the stories about Greta Grimm. She's got a notebook. She's got forty-seven."),
("c02", "c02_z1", "ZADIE", "Number nine. She pulled the door off a locker. With one hand!"),
("c02", "c02_n6", "N", "Number twelve. She made Mr. Webb cry, in front of everybody. Number twenty. She stared at a snowman until it melted. It was April, but still."),
("c02", "c02_z2", "ZADIE", "And number one. Every morning at five, she walks out on the frozen lake. Alone. With an axe."),
("c02", "c02_n7", "N", "You both look at Greta. She's holding your pencil case. It's the one with the ducks."),

# c03 AT FIRST IT'S AMAZING
("c03", "c03_n1", "N", "And at first, it's amazing. On day two, nobody throws a ball at you in gym. The other team just hands it over."),
("c03", "c03_n2", "N", "On day three, your maths teacher gives you a B. You haven't written anything yet."),
("c03", "c03_n3", "N", "On day four, Brock brings you a sandwich. He's cut the crusts off."),
("c03", "c03_n4", "N", "And you start to count her words. One word. Two words. Three. Never four. You ask her how she is, what she likes, where she lives."),
("c03", "c03_g1", "GRETA", "Fine. Soup. There."),
("c03", "c03_n5", "N", "Then she walks you home. In Kettle Lake, the school's on one side of the lake, and the town's on the other. In winter, everybody just walks across."),
("c03", "c03_n6", "N", "Here and there, a little red flag sticks out of the ice. Nobody knows who puts them there. You find one by the old mill, and you take it. It'll look great over your bed."),
("c03", "c03_n7", "N", "Remember that flag."),
("c03", "c03_n8", "N", "At home, your little brother opens the door. Toby's seven. He's got one front tooth missing, and he's not afraid of anything. He looks up. And up. And up."),
("c03", "c03_t1", "TOBY", "Hello! I've never seen you before!"),
("c03", "c03_g2", "GRETA", "Hello, stranger."),
("c03", "c03_t2", "TOBY", "Do you want to see my lantern?"),
("c03", "c03_n9", "N", "He winks at her. With both eyes, because he can't do just one. Then he takes her hand and pulls her inside. And for one second, the scariest girl in school looks scared."),
("c03", "c03_n10", "N", "It's a lantern for Lantern Night. That's when the whole town walks over the ice in the dark. It's on day thirty. Toby wants to go in front this year. With you."),
("c03", "c03_t3", "TOBY", "You promised. You can't be sick again."),

# c04 BIGGER, AND THE TURN
("c04", "c04_n1", "N", "You said thank you on day one. You said it on day five, too. By day ten, you've stopped."),
("c04", "c04_n2", "N", "Because now you've got Brock's table. The one by the window, with the sun. You don't have to ask for things any more. You only have to look at Greta."),
("c04", "c04_n3", "N", "Somebody carries your tray. Somebody ties your shoe. People laugh at your jokes before you've finished them."),
("c04", "c04_n4", "N", "You tell a boy that he's got a nice hat. And he gives you the hat."),
("c04", "c04_z1", "ZADIE", "You've got eleven hats."),
("c04", "c04_b1", "BEN", "They're presents!"),
("c04", "c04_z2", "ZADIE", "Nobody gives presents with that face."),
("c04", "c04_n5", "N", "You don't hear her. You've got two hats on. And you don't see that under the table, Greta's hands are shaking."),
("c04", "c04_n6", "N", "Then it's day sixteen. A very small boy stops at your table. His name's Otis. It's his first year. He puts his lunch down in front of you. You didn't ask him. You didn't even look at him."),
("c04", "c04_o1", "OTIS", "I ate a bit. I'm sorry."),
("c04", "c04_n7", "N", "And he runs. Four hundred kids have stopped chewing. And this time, nobody's looking at Greta. They're looking at you."),
("c04", "c04_n8", "N", "You're at Brock's table, in Brock's chair, with somebody's sandwich. It's cheese. And do you want to know the worst part? You're hungry. So you eat it."),
("c04", "c04_n9", "N", "Zadie picks up her tray. She doesn't say anything funny. She just goes."),

# c05 COST: the receipt, and the fourth word
("c05", "c05_n1", "N", "Day twenty-three. Greta takes off her coat, and a piece of paper falls out. Brock's faster than you are. He climbs up on a chair, and he reads it to the whole school."),
("c05", "c05_k1", "BROCK", "One bodyguard. Thirty days. Paid: four dollars, thirty-five cents. And a tooth!"),
("c05", "c05_n2", "N", "It's written in big, square letters. And at the bottom, very crooked, there's a name. Toby."),
("c05", "c05_n3", "N", "It was your little brother. He's seven, and he bought you a friend. And four hundred people are laughing so hard that the spoons are ringing."),
("c05", "c05_n4", "N", "Your ears are burning. You could laugh too. You could say, yes, that's my brother, isn't he great? But you look at Greta, and you say this."),
("c05", "c05_b1", "BEN", "I don't need you. You're just a monster somebody rented."),
("c05", "c05_n5", "N", "And it's quiet. Greta opens her mouth. One word. Two. Three. And then, for the first time, a fourth."),
("c05", "c05_g1", "GRETA", "I thought we were..."),
("c05", "c05_n6", "N", "And the fourth word breaks in the middle. Like a cup."),
("c05", "c05_n7", "N", "So that's why it's always three. After three, her voice starts to shake. She isn't angry. She's never been angry. The scariest girl in school is scared of everybody."),
("c05", "c05_n8", "N", "She takes four dollars and thirty-five cents out of her pocket. She counts it onto the table. And then, very carefully, the tooth. She never spent it."),

# c06 LOW: Toby, the wall, the grandfather, the flag
("c06", "c06_n1", "N", "Toby's waiting at the window with two cups of cocoa. One of them's very big."),
("c06", "c06_t1", "TOBY", "Where's Greta?"),
("c06", "c06_b1", "BEN", "Why did you do it?"),
("c06", "c06_t2", "TOBY", "You always said you weren't hungry. But I heard your tummy."),
("c06", "c06_n2", "N", "He'd asked the kids at the bus stop who the strongest person was. Then he walked up to her, all alone. He asked if she was a giant, and if she wanted a job. She told him that nobody had ever asked her for anything. They only ran."),
("c06", "c06_n3", "N", "The next day, nobody sits next to you. So you go back to the boiler room. And there's the wall. Is anybody here? Yes. And under that, there's a new line."),
("c06", "c06_n4", "N", "Not any more."),
("c06", "c06_n5", "N", "You know those letters. Big and square. They're on the receipt. It was her. All winter long, she ate her lunch down here too, one hour before you. And she was just as alone as you were."),
("c06", "c06_n6", "N", "It takes you until day thirty to be brave enough. Toby leaves for Lantern Night without you. And you walk out to the last house on the shore."),
("c06", "c06_n7", "N", "The door opens. It's the smallest, kindest old man you've ever seen."),
("c06", "c06_p1", "GRANDPA", "Ah. You must be Thirty Days."),
("c06", "c06_n8", "N", "Greta isn't home. But he makes you tea, and he tells you things. The locker? There was a little boy locked inside. Mr. Webb? He cried because she'd found his dog."),
("c06", "c06_b2", "BEN", "And the axe?"),
("c06", "c06_p2", "GRANDPA", "She knocks on the ice, and she listens. Every morning, before you children walk on it."),
("c06", "c06_n9", "N", "Good ice is as thick as a brick. But by the old mill, there's a warm stream, and there it's as thin as a slice of toast. So wherever it's thin, she puts a little red flag."),
("c06", "c06_n10", "N", "There's a map on his wall, with every flag. And one of them's by the old mill. Nobody goes there all winter. Only on Lantern Night. She always checks it one last time that morning. But this year, you told her that nobody needs her."),
("c06", "c06_n11", "N", "And you know exactly where that flag is. It's over your bed. You look out of the window. Four hundred lanterns are walking out onto the ice. And the first one, the very small one, is Toby's."),

# c07 CLIMAX: she needs more than three words
("c07", "c07_n1", "N", "You run. And there she is, behind the last tree, where nobody can see her. She watches the lanterns every year. From there."),
("c07", "c07_b1", "BEN", "The flag at the mill! I took it!"),
("c07", "c07_n2", "N", "You've seen Greta Grimm look at Brock. You've never seen her look like this."),
("c07", "c07_g1", "GRETA", "Thin ice! Toby!"),
("c07", "c07_n3", "N", "And then you hear it. It sounds like a whip, under the floor of the world. A crack runs over the ice, right between Toby's boots."),
("c07", "c07_n4", "N", "The band stops. And out of the dark comes Greta Grimm. In a black coat. With an axe. So they all do what they always do. They run."),
("c07", "c07_n5", "N", "Four hundred people, all to the same spot. And slowly, the ice starts to go down under them. Like a bed."),
("c07", "c07_g2", "GRETA", "Please stand still!"),
("c07", "c07_n6", "N", "It's three words, and nobody hears them. She drops the axe. She needs more than three. She needs a hundred. And four hundred faces are looking at her, and her hands are shaking."),
("c07", "c07_n7", "N", "You can't say it for her. You don't know the ice. But there's one thing you can do. You go and stand next to her. You're about as high as her elbow."),
("c07", "c07_b2", "BEN", "I'm her bodyguard! Listen to her!"),
("c07", "c07_n8", "N", "And Greta breathes in. One. Two. Three. And she doesn't stop."),
("c07", "c07_g3", "GRETA", "Please, don't run! My name is Greta. I'm scared too. I'm scared all the time. But I've walked on this ice every morning for six years, and I know every piece of it. So lie down. On your bellies, like seals. Leave the lanterns. And slide back, slowly, the way you came. I'll stay right here, until every one of you is home."),
("c07", "c07_n9", "N", "Nobody's laughing. And then four hundred people lie down on their bellies. The headmaster. The man with the tuba. Brock. And they start to slide home, like seals."),
("c07", "c07_n10", "N", "Then Zadie points. One little lantern isn't moving. Toby's on the far side of the crack, on a piece of ice as big as a kitchen table. And it's floating away."),
("c07", "c07_n11", "N", "Greta's too heavy. Brock's too heavy. But you're the smallest boy in your year. And for the first time in your life, that's good news."),
("c07", "c07_n12", "N", "So you go. Flat on your belly. Greta holds your foot. Brock holds Greta's. Zadie holds Brock's. And behind Zadie, there's half the school."),
("c07", "c07_t1", "TOBY", "You came to Lantern Night!"),
("c07", "c07_b3", "BEN", "I promised. Jump!"),
("c07", "c07_n13", "N", "He jumps. And four hundred people pull. Behind you, the ice turns over, and Toby's lantern goes down. You can see it for a long time. A little gold light, going down, and down, and down."),
("c07", "c07_n14", "N", "They pull you all the way to the shore. And there, Greta picks you both up, one under each arm, and she doesn't put you down for a long time. It's one minute to midnight. It's still day thirty."),
("c07", "c07_g4", "GRETA", "Thirty days. Done."),

# c08 NOW
("c08", "c08_n1", "N", "Now, at five in the morning, there are forty people out on the lake. Greta knocks, and everybody listens. Brock carries the flags. He says it's his new hobby."),
("c08", "c08_n2", "N", "You gave back eleven hats, and you said sorry eleven times. Then you put the red flag back on the ice. Yourself. And you thought, that's everybody. It wasn't."),
("c08", "c08_n3", "N", "Zadie's crossed out forty-six stories. She only kept number one."),
("c08", "c08_z1", "ZADIE", "Every morning at five, she walks out on the frozen lake. For us."),
("c08", "c08_n4", "N", "Greta's table is the longest one in the cafeteria now. On Tuesday, she told everybody a story about soup. It took forty minutes. It wasn't a good story. Nobody left."),
("c08", "c08_n5", "N", "And Toby's made a new receipt."),
("c08", "c08_t1", "TOBY", "One friend. No end date. Paid: another tooth."),
("c08", "c08_n6", "N", "Then one day, you go down to the boiler room to get a chair. And there's a new line on the wall, very low down, in very small letters. Is anybody here?"),
("c08", "c08_n7", "N", "Otis is sitting behind the boiler, with his lunch under his sweater. He's hiding it. From you. So you sit down next to him."),
("c08", "c08_b1", "BEN", "I'm your bodyguard. Thirty days."),
("c08", "c08_n8", "N", "And you give him your sandwich. The whole one."),
("c08", "c08_n9", "N", "So, if the scariest girl in school sat down next to you, would you share your lunch with her?"),
]

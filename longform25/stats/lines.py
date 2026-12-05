"""What If You Could See Everyone's Stats? — Infinite-IQ house style (reaction engine). Started 2026-12-05.
Topic from the outlier scan ("see everyone's X", 975k–3M views on small channels); our own story, cast and rules.
Rules of the power: above every head floats a glass game panel — LEVEL, HP, STRENGTH, IQ, LUCK and one SECRET line.
When someone is about to get hurt, their panel flashes red: DANGER. Looking DEEP (into things, not people) costs Jay his own HP.
Ladder (escalate every beat): subway cold open → gamer kid, power surge → mom's panel at breakfast → school full of stats →
Brock's secret (hungry) → janitor = Olympic champion → city talent scout, viral → world tour → famous, Zia forgotten →
mom's HP 38% → hospital in time → bridge festival, 3,000 red panels, nobody believes → deep look, bridge's own panel HP 4% →
crowd off, cable snaps, Jay collapses → payoff → cliffhanger: new girl with NO panel ("you've only seen level one").
No romance (Zia = best friend, inventor). Cast: JAY (you, 13, light skin), ZIA (best friend, brown skin), BROCK (big kid),
MOM, KAI (old janitor), ENGINEER, NEWS (anchor), NOVA (new girl, last scene).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open — subway
("c01", "c01_n1", "N", "Rush hour. Three thousand people are packed into the subway station. And above every single head, you can see a little glass panel."),
("c01", "c01_n2", "N", "Name. Level. Health. Strength. Luck. Like everyone is a character in a video game. Only you can see it."),
("c01", "c01_n3", "N", "Then, at the far end of the platform, forty panels turn red at the same time. Forty people. Same word. Danger."),
("c01", "c01_jay1", "JAY", "Everybody move! Get away from the wall! Now!"),
("c01", "c01_n4", "N", "They stare at you like you're crazy. But they move. Four seconds later, a giant metal sign rips off the ceiling and smashes into the floor where they were standing."),
("c01", "c01_n5", "N", "Forty panels turn green again. Nobody knows how you knew. Three weeks ago, you couldn't even see your own homework. So how did you get here?"),
# c02 origin
("c02", "c02_n1", "N", "Your name is Jay. You are thirteen. In games, you are a legend. In real life, you are level one."),
("c02", "c02_n2", "N", "Friday night. A massive storm. You are playing with your headset on, way past midnight, when lightning hits the power line outside your window."),
("c02", "c02_n3", "N", "A blue spark jumps through the cable, into the headset, straight into your head. Everything goes white."),
("c02", "c02_n4", "N", "Saturday morning. You wake up on the floor. You walk into the kitchen. And above your mom's head, there is a panel."),
("c02", "c02_n5", "N", "Your mom. Level forty one. Health ninety two percent. Strength thirty. Secret: ate your chocolate bar last night."),
("c02", "c02_n6", "N", "You tell yourself it's a dream. But the dog next door has a panel too. Level three. Secret: dug up the neighbor's flowers."),
("c02", "c02_jay2", "JAY", "Mom. Did you eat my chocolate?"),
("c02", "c02_mom1", "MOM", "What? No! I mean. Maybe. How do you even know that?"),
# c03 school
("c03", "c03_n1", "N", "Monday. School. Hundreds of panels everywhere. Teachers, kids, even the lunch lady. It feels like walking into the biggest game ever made."),
("c03", "c03_n2", "N", "Your math teacher. Level fifty five. Secret: used to play guitar in a rock band. The principal. Secret: afraid of hamsters."),
("c03", "c03_n3", "N", "And your best friend Zia. Intelligence ninety seven. Luck twelve. Secret: wants to build a robot, but thinks everyone will laugh."),
("c03", "c03_zia1", "ZIA", "Why are you looking at the air above my head? Is there a bug? Jay, is there a bug?"),
("c03", "c03_jay3", "JAY", "No bug. Zia, you should enter the science fair. With your robot."),
("c03", "c03_zia2", "ZIA", "How do you know about my robot? I never told anyone about my robot."),
# c04 Brock
("c04", "c04_n1", "N", "Then Brock walks in. The biggest kid in school. Strength eighty eight. And yours? Strength nine."),
("c04", "c04_brock1", "BROCK", "Hey, gamer boy. Give me your lunch. Same as every day."),
("c04", "c04_n2", "N", "But today, you can read the rest of his panel. Health sixty percent. Secret: hasn't eaten anything since yesterday morning. There's no food at home."),
("c04", "c04_n3", "N", "Brock isn't mean because he is strong. He is mean because he is hungry. So you don't run. You give him your lunch. And then you give him Zia's lunch too."),
("c04", "c04_brock2", "BROCK", "Why are you being nice to me? Nobody is nice to me."),
("c04", "c04_n5", "N", "The next morning, his panel has changed. Health ninety. Secret: told his little sister about the nice kid with the sandwiches."),
("c04", "c04_n4", "N", "From that day, nobody touches you. Because the strongest kid in school now walks next to you in every hallway."),
# c05 janitor
("c05", "c05_n1", "N", "After school, the old janitor is mopping the gym. Everybody ignores him. But his panel is the brightest thing you have ever seen."),
("c05", "c05_n2", "N", "Kai. Level eighty nine. Secret: won two Olympic gold medals in running. Lost everything after an injury. Nobody remembers his name."),
("c05", "c05_jay4", "JAY", "Mister Kai? Could you teach our running team? They lose every single race."),
("c05", "c05_kai1", "KAI", "Me? Kid, I'm just the guy with the mop. Who told you I could run?"),
("c05", "c05_n3", "N", "Two months later, your school wins the city championship for the first time in forty years. And Kai is standing next to the trophy, crying."),
# c06 talent scout
("c06", "c06_n1", "N", "Now you understand. You can see what people are good at. Even when they can't see it themselves."),
("c06", "c06_n2", "N", "A woman sweeping the street. Singing ninety nine. You film her singing on a bench. Ten million views in two days. A week later, she is on a real stage."),
("c06", "c06_n3", "N", "A man sleeping at the train station. Intelligence one hundred fifty six. Secret: used to design bridges. You help him write one email. He gets his old job back."),
("c06", "c06_n4", "N", "Your channel explodes. People line up outside your house, in the rain, just to ask you one question. What am I good at?"),
("c06", "c06_jay5", "JAY", "Everybody is good at something. Most people just never find out what."),
("c06", "c06_news1", "NEWS", "They call him the boy who sees talent. Thirteen year old Jay has already changed more than one hundred lives."),
# c07 world
("c07", "c07_n1", "N", "Then it gets even bigger. A soccer club flies you to Brazil. In a tiny village, you find a nine year old girl. Speed ninety eight. She plays barefoot."),
("c07", "c07_n2", "N", "In Tokyo, a boy who cleans tables at a noodle shop has memory one hundred. In the desert, a farmer has the luck of a lottery winner. And he really wins."),
("c07", "c07_n2b", "N", "In India, an old woman who sells tea has strength ninety five. When a motorbike falls on a boy, she lifts it off him with both hands, like it's made of paper."),
("c07", "c07_n3", "N", "Presidents want to meet you. Companies offer you millions to look at their workers. Airports ask you to stand at the gates and watch for red panels."),
("c07", "c07_n4", "N", "You catch a smuggler in the first hour. Danger seventy. Secret: there's something in the suitcase that shouldn't be there. Security finds it in ten seconds."),
# c08 cost
("c08", "c08_n1", "N", "But there is one panel you stopped reading. Zia's. You haven't talked to her in five weeks."),
("c08", "c08_n2", "N", "When you finally come home, her panel has a new secret. Thinks Jay forgot about her."),
("c08", "c08_n2b", "N", "And you understand something. You have been reading everyone's panels. But you forgot to read the people."),
("c08", "c08_zia3", "ZIA", "I won the science fair, by the way. With the robot. You told me to do it, and then you weren't even there."),
("c08", "c08_jay5", "JAY", "Zia, I'm sorry. Everything got so big, so fast."),
("c08", "c08_n3", "N", "And when you look into the mirror, for the first time, you see your own panel. Level fourteen. Health seventy one percent. Secret: lonely."),
# c09 mom
("c09", "c09_n1", "N", "That night, your mom brings you dinner. And you freeze. Her health is not ninety two anymore. It's thirty eight. And it's blinking."),
("c09", "c09_n2", "N", "Secret: has chest pain every day. Didn't want to worry you."),
("c09", "c09_jay6", "JAY", "Mom. We're going to the hospital. Right now. Please don't ask me how I know."),
("c09", "c09_n3", "N", "The doctors find a blocked artery in her heart. One more week, they say, and it would have been too late. Two days after the surgery, her health is back to ninety."),
("c09", "c09_mom2", "MOM", "My little gamer. You saw what nobody else could see."),
# c10 bridge
("c10", "c10_n1", "N", "Then comes the summer festival. Three thousand people on the old city bridge, waiting for the fireworks."),
("c10", "c10_n2", "N", "You are walking across with Zia and Brock, when it happens again. One red panel. Then ten. Then hundreds. Then all of them. Three thousand people. Danger."),
("c10", "c10_jay7", "JAY", "Something is wrong with the bridge. We have to get everyone off. Right now!"),
("c10", "c10_engineer1", "ENGINEER", "Kid, I checked this bridge myself last month. It's perfectly safe. Go enjoy the fireworks."),
("c10", "c10_n4", "N", "You run to a police officer. Then to the mayor. They see a thirteen year old with a phone, and they laugh."),
("c10", "c10_n3", "N", "Nobody listens. The fireworks start in eight minutes. And you have no idea what's about to break."),
# c11 deep look
("c11", "c11_n1", "N", "So you try something you have never tried. You don't look at the people. You look at the bridge."),
("c11", "c11_n2", "N", "Your head starts burning. Your own health drops. Seventy. Sixty. Fifty. And then, slowly, a giant panel appears above the bridge itself."),
("c11", "c11_n3", "N", "Old City Bridge. Level one hundred twenty. Health four percent. Weak point: cable number nine."),
("c11", "c11_zia4", "ZIA", "Jay, your nose is bleeding. Stop looking!"),
("c11", "c11_jay8", "JAY", "Brock. Climb on the stage. Shout cable nine. Zia, take the microphone. Make them run!"),
("c11", "c11_brock3", "BROCK", "Everybody off the bridge! Move! Move! Move!"),
("c11", "c11_zia6", "ZIA", "Attention everyone! This is not a joke! Leave the bridge now! Go, go, go!"),
("c11", "c11_n4", "N", "The biggest kid in school has the loudest voice in the city. People start running. Two thousand. Two thousand five hundred. The last family steps onto the street."),
("c11", "c11_n5", "N", "And cable number nine snaps like a guitar string. The middle of the bridge drops into the river. Empty. Not one person on it."),
("c11", "c11_n6", "N", "Three thousand panels turn green. And yours turns gray."),
# c12 payoff
("c12", "c12_n1", "N", "You wake up in the hospital. Mom is holding your hand. Brock brought you a sandwich. Zia brought her robot to guard the door."),
("c12", "c12_n1b", "N", "Brock's little sister draws you a picture. Mister Kai sends a video from the stadium, waving his gold medal."),
("c12", "c12_zia5", "ZIA", "Don't ever do that again. And also, you're kind of a hero. But mostly don't do that again."),
("c12", "c12_n2", "N", "You look at her panel. Her secret has changed. Proud of her best friend."),
("c12", "c12_n3", "N", "And your own panel? Level fifteen. Health one hundred. Secret: not lonely anymore."),
# c13 cliffhanger
("c13", "c13_n1", "N", "One week later, back at school, a new girl walks into your class. You look up at her panel. And there is nothing there. No name. No level. Nothing."),
("c13", "c13_n2", "N", "She sits down next to you, leans over, and whispers."),
("c13", "c13_nova1", "NOVA", "Stop staring, Jay. I can see yours too. And you've only seen level one."),
("c13", "c13_n4", "N", "Who is she? What is level two? And what would your panel say? Tell us in the comments. And subscribe, so you don't miss part two."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "JAY": dict(ref="jay.wav", exag=.65), "ZIA": dict(ref="zia.wav", exag=.65),
          "BROCK": dict(ref="brock.wav", exag=.75), "MOM": dict(ref="mom.wav", exag=.75), "KAI": dict(ref="kai.wav", exag=.55, fx="old"),
          "ENGINEER": dict(ref="doctor.wav", exag=.55), "NEWS": dict(ref="news.wav", exag=.5), "NOVA": dict(ref="nova.wav", exag=.55)}

LINE_TEMPO = {}

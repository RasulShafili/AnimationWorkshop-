"""What If Everyone Fell Asleep Except You? — longform25 engine, Infinite-IQ house style. Started 2026-12-07. Script v1.
Topic: owner pick 2026-12-07 (outliers: "Only Person Left on Earth" 207k 6.8x; no cartoon what-if on a sleeping world).
RULES OF THE WORLD (keep consistent in every shot):
 1. At 7:02 PM a low HUM comes out of every speaker on Earth (phones, TVs, radios, car radios, shop speakers) through the emergency
    alert system. Every PERSON who hears it falls asleep where they stand (slumps gently, no injuries shown). Animals are not affected.
 2. Sleepers can't be woken while the hum plays. Lights, machines, autopilots keep running. Clocks keep going.
 3. LEO was gaming with noise-cancelling headphones → awake. Headphones battery = his timer (100% → 0%). Taking them off = instant yawn.
 4. NORA is deaf (hearing aids out) → immune. She talks with Leo by typing big text on her phone; her VO lines = her typed text.
 5. Deadline: planes in the sky on autopilot (fuel ~4 h). Source: the national Emergency Broadcast Tower on the hill.
Cast: LEO (you, 13, light skin, yellow hoodie, big white headphones), NORA (12, brown skin, curly hair, purple jacket, phone in hand,
friend only, no romance), PICKLE (Leo's small orange dog), MOM, DAD, little sister IVY (asleep at dinner), NEWS anchor (asleep, then awake).
Climax: tower — headphones die, Leo falls asleep; Nora pulls the hum cable, wakes him; they send one alert = every alarm on Earth rings.
Cliffhanger: the hum slowed down 100x hides a voice: "Test one complete."
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open — the sleeping world
("c01", "c01_n1", "N", "Eight billion people. All asleep. At the same second. A taxi driver asleep at a green light. A chef asleep with his face in a cake. Ninety thousand football fans asleep in the stands, in the middle of a World Cup final."),
("c01", "c01_n2", "N", "Above the clouds, nine thousand planes are flying on autopilot. Every pilot is snoring. And in less than one hour, they all run out of fuel."),
("c01", "c01_n3", "N", "Down in the city, one kid is running through the sleeping crowd, with a small orange dog under his arm and big white headphones on his head. The headphones say three percent battery."),
("c01", "c01_leo1", "LEO", "Come on, come on, stay alive. Just ten more minutes!"),
("c01", "c01_n4", "N", "That kid is you. And when those headphones die, so does the last chance to wake up the world. So how did you end up here? Let's go back two hours."),
# c02 7:02 PM
("c02", "c02_n1", "N", "Your name is Leo. It's a normal Tuesday evening. Mom is making mashed potatoes, your little sister Ivy is drawing on the table, and you are in your room, gaming, with your noise cancelling headphones on full."),
("c02", "c02_n2", "N", "At seven oh two, every phone in the house lights up at once. The TV switches to a grey screen. And all of them start to play the same low sound. A hum."),
("c02", "c02_n3", "N", "You don't hear it. You're winning. You only come downstairs because dinner is late, and the house is too quiet."),
("c02", "c02_n4", "N", "Mom is asleep standing up, leaning on the fridge. Ivy is asleep with her face in the mashed potatoes. Dad is asleep on the stairs, holding one sock."),
("c02", "c02_leo2", "LEO", "Guys? This is not funny. Mom? Mom! Wake up!"),
("c02", "c02_n5", "N", "You shake her. You shout. Nothing. Only Pickle, your dog, is wide awake, barking at the humming TV."),
# c03 the headphones
("c03", "c03_n1", "N", "You run outside for help. The whole street is asleep. The mail man is asleep on the grass. A man is asleep in his car, with the engine running and the radio humming."),
("c03", "c03_n2", "N", "And when you pull your headphones down to listen, your eyes start to close. Your knees go soft. The street spins. You slap them back on, and you are wide awake again."),
("c03", "c03_leo3", "LEO", "It's the sound. The sound is putting everyone to sleep. And these things are the only reason I'm not."),
("c03", "c03_n3", "N", "You check the battery. Eighty four percent. That's your clock now."),
# c04 the fun part
("c04", "c04_n1", "N", "And for the first hour, it's honestly the best night of your life."),
("c04", "c04_n2", "N", "You ride your bike down the middle of the highway. The ice cream shop is open, the owner is asleep on the counter, and you build a sundae taller than your head. You leave him a note. Sorry. I owe you twelve dollars."),
("c04", "c04_n3", "N", "At the toy store, you build a pillow fort out of eighty teddy bears. At the stadium downtown, you walk onto the pitch of a game in front of ninety thousand sleeping fans, and score the only goal of the night."),
("c04", "c04_leo4", "LEO", "And Leo scores! The crowd goes absolutely silent!"),
("c04", "c04_n4", "N", "Then you look at the big screen above the stadium. It's showing the news. And the news anchor is asleep on his desk."),
# c05 the world
("c05", "c05_n1", "N", "Behind his snoring head, there's a live map. London, asleep. Tokyo, asleep. New York, asleep. Every city on Earth went quiet at the exact same minute."),
("c05", "c05_n2", "N", "And at the bottom of the screen, a red line is moving. Flights in the air, nine thousand two hundred. Average fuel left, two hours."),
("c05", "c05_n3", "N", "You stop laughing. Somewhere above you, there are planes full of sleeping families, flying in straight lines, until they can't."),
("c05", "c05_n4", "N", "And it's not only the planes. A pot is burning on a stove in an apartment above you. A sleeping nurse lies next to a beeping machine. You are thirteen, and the whole world needs somebody awake."),
# c06 Nora
("c06", "c06_n1", "N", "Then Pickle starts barking at the window of the bus station. Inside, a girl in a purple jacket is pushing a sleeping security guard, and shouting his name."),
("c06", "c06_n2", "N", "Her name is Nora. She's twelve. She was born deaf, and tonight her hearing aids were in her pocket. The hum never reached her."),
("c06", "c06_nora1", "NORA", "Finally! I thought I was the only one. Can you read? Good. I type fast."),
("c06", "c06_n3", "N", "She shows you her phone. She has been tracking the hum for an hour. The sound is the same in every country, at the same second. It's coming through the emergency alert system. And the whole network has one master switch. Here, in our city."),
("c06", "c06_nora2", "NORA", "The Emergency Broadcast Tower. On the hill, across the river. Turn it off there, and maybe people wake up."),
("c06", "c06_n4", "N", "You look at the hill. It's ten kilometers away. Your battery says sixty one percent."),
# c07 the city
("c07", "c07_n1", "N", "The bridge is blocked by a wall of stopped cars, so you take a fire truck. You can't drive. Nora can't drive. But it has a ladder, and the ladder reaches the next roof."),
("c07", "c07_n2", "N", "You cross the river on the roof of a train that stopped halfway, while the driver snores inside. You fill your backpack with sandwiches from a sleeping street seller, and leave another note."),
("c07", "c07_n3", "N", "Then you reach the zoo. The keepers are asleep. The animals are not. And the gate is wide open."),
("c07", "c07_n4", "N", "A giraffe is eating the leaves off the bus stop. Penguins are waddling down Main Street. And a very big, very awake lion is sitting in the middle of the road, looking at Pickle."),
("c07", "c07_leo5", "LEO", "Nobody move. Pickle. Pickle, no. Pickle!"),
("c07", "c07_n5", "N", "Pickle runs. The lion runs after Pickle. You run after the lion. And Nora runs after you, typing while she runs."),
("c07", "c07_n6", "N", "You all end up in an ice cream truck, with the doors shut and a lion licking the window. Nora throws out a whole box of frozen fish sticks. The lion forgets you exist."),
# c08 the tower
("c08", "c08_n1", "N", "The tower is a giant grey needle, with red lights blinking on top. The hum here is so loud that the windows shake. The front door needs a key card, and the guard who has it is asleep inside the glass."),
("c08", "c08_n2", "N", "Pickle squeezes through the dog flap. Thirty seconds later, he comes back with the key card in his mouth. Best boy in the world."),
("c08", "c08_n3", "N", "Inside, the control room is full of screens. Every one of them shows the same word. Broadcasting. And under it, a map of the whole planet, glowing grey."),
("c08", "c08_n4", "N", "Then your headphones beep. Five percent. Then four. You look for the off button, but there are three hundred buttons, and none of them say hum."),
("c08", "c08_n5", "N", "Three percent. Two. One. The music in your ears stops. And the hum rushes in like warm water."),
("c08", "c08_leo6", "LEO", "Nora. The red cable. I think it's the red..."),
("c08", "c08_n6", "N", "And you fall asleep on the floor of the control room, with your hand still pointing."),
# c09 Nora
("c09", "c09_n1", "N", "Now Nora is alone. She can't hear the hum, so she can't tell which machine is making it. But she can feel it. She puts her hands on the walls, the desks, the cabinets, until she finds the one that is shaking the most."),
("c09", "c09_n2", "N", "Behind it, there's a fat red cable. She pulls with both hands. It doesn't move. She puts her feet on the wall, and pulls again."),
("c09", "c09_n3", "N", "The cable rips out. The screens go black. And for the first time in two hours, the whole world is silent."),
("c09", "c09_n4", "N", "But nobody wakes up. Eight billion people are still asleep. Just normal sleep now. Deep, heavy, tired sleep. And the planes have forty minutes of fuel."),
("c09", "c09_n5", "N", "Nora pours a whole bottle of cold water on your face. You wake up screaming. It works on you. Now it has to work on everyone."),
("c09", "c09_nora3", "NORA", "Same system. One alert. To every phone on Earth. What's the most annoying sound you know?"),
("c09", "c09_leo7", "LEO", "My alarm clock. Every Monday. It's the worst sound ever made."),
# c10 the alarm
("c10", "c10_n1", "N", "You plug your phone into the giant machine. You set the alert. Every country. Every phone. Every TV. Every speaker. Volume, maximum. And you press send."),
("c10", "c10_n2", "N", "At nine fourteen PM, eight billion phones start ringing at the same time. Car radios scream. Stadium speakers blast. Every TV on Earth plays the worst alarm clock ever made."),
("c10", "c10_n3", "N", "Above the ocean, a pilot jumps so hard he hits his head on the ceiling. He grabs the controls. Nine thousand planes turn back to the airports."),
("c10", "c10_n4", "N", "The nurse wakes up and fixes the machine. The neighbor wakes up to smoke and turns off the stove. Ninety thousand fans wake up and find out the score is one to nothing. For nobody."),
("c10", "c10_n5", "N", "And at home, Ivy lifts her face out of the mashed potatoes, and asks why dinner is cold."),
# c11 after
("c11", "c11_n1", "N", "Nobody believes you at first. Then the police find a lion asleep in an ice cream truck, and a lot of little notes that say, sorry, I owe you."),
("c11", "c11_n2", "N", "The next morning, you and Nora are on every news channel. The kid with the headphones and the girl who felt the sound. Every airport in the world sends her flowers. Pickle gets a medal and eats it."),
("c11", "c11_nora4", "NORA", "Next time the world falls asleep, charge your headphones."),
("c11", "c11_n3", "N", "But one thing doesn't make sense. Nobody ever finds out who sent the hum. So that night, Nora slows the recording down one hundred times."),
("c11", "c11_n4", "N", "And deep inside the hum, there is a voice. Calm. Slow. Speaking to someone. Three words. Test one complete."),
("c11", "c11_n5", "N", "If the whole world fell asleep and only you were awake, what would you do first? Tell me in the comments. And subscribe, because someone out there is planning test two."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "LEO": dict(ref="max.wav", exag=.65), "NORA": dict(ref="zia.wav", exag=.6),
          "NEWS": dict(ref="news.wav", exag=.5)}

LINE_TEMPO = {}

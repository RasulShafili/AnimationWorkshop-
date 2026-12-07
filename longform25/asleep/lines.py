"""What If Everyone Fell Asleep Except You? — longform25 engine, Infinite-IQ house style. Started 2026-12-07. Script v2
(owner on v1: "hekayəni maraqlı etmək lazımdır" → added Dad on a plane, a villain heist, payoffs, a twist).
RULES OF THE WORLD (keep consistent in every shot):
 1. At 7:02 PM a low HUM comes out of every speaker on Earth (phones, TVs, radios, car radios, shop speakers) through the emergency
    alert network. Every PERSON who hears it falls asleep where they stand (slumps gently, no injuries). Animals are not affected.
 2. Sleepers can't be woken while the hum plays. Lights, machines, autopilots keep running.
 3. LEO: noise-cancelling headphones → awake. Battery = his timer. Taking them off = instant yawn, knees soft.
 4. NORA is deaf (hearing aids out) → immune. Talks to Leo by typing big text on her phone; her VO lines = her typed text.
 5. CRANE + 6 men: bright ORANGE earplugs → awake on purpose. Pull an earplug out = asleep in 1 second.
 6. Network master switch = Emergency Broadcast Tower on the hill (Crane's company runs it). Hum cable = fat red cable.
 7. Dad is a pilot: Flight 714 to London, over the ocean, fuel ~2 h at 8:10 PM.
Cast: LEO (you, 13, light skin, yellow hoodie, big white headphones), NORA (12, brown skin, curly hair, purple jacket, phone; friend only),
PICKLE (small orange dog), MOM, IVY (little sister), DAD (pilot uniform), VICTOR CRANE (50s, grey suit, silver hair, orange earplugs),
his men (black jackets, orange earplugs), LION (zoo), NEWS anchor, police.
Twist: Crane didn't make the hum — he only knew when it was coming. Slowed 100x, the hum says: "Test one complete."
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open
("c01", "c01_n1", "N", "Eight billion people. All asleep. At the same second. A taxi driver asleep at a green light. A chef asleep with his face in a cake. Ninety thousand football fans asleep in the stands, in the middle of a World Cup final."),
("c01", "c01_n2", "N", "Above the ocean, a plane is flying on autopilot. Three hundred passengers are asleep. So is the pilot. He has forty minutes of fuel left. And he is your dad."),
("c01", "c01_n3", "N", "Down in the city, one kid is running through the sleeping crowd, with a small orange dog under his arm and big white headphones on his head. The headphones say three percent."),
("c01", "c01_leo1", "LEO", "Come on, come on, stay alive. Just ten more minutes!"),
("c01", "c01_n4", "N", "That kid is you. You think you are the only person awake on Earth. You are wrong. Somebody else is awake too. And he has been waiting for this night for years."),
# c02 7:02 PM
("c02", "c02_n1", "N", "Two hours earlier. Your name is Leo. This afternoon, your dad took off for London, and he promised to bring you back a real English football shirt."),
("c02", "c02_n2", "N", "Mom is making mashed potatoes. Your little sister Ivy is drawing on the table. And you are in your room, gaming, with your noise cancelling headphones on full."),
("c02", "c02_n3", "N", "At seven oh two, every phone in the house lights up at once. The TV turns grey. And all of them start to play the same low sound. A hum. You don't hear it. You're winning."),
("c02", "c02_n4", "N", "Twenty minutes later you come downstairs, because dinner is late. Mom is asleep standing up, leaning on the fridge. Ivy is asleep with her face in the mashed potatoes."),
("c02", "c02_leo2", "LEO", "Mom? This is not funny. Mom! Wake up!"),
("c02", "c02_n5", "N", "You shake her. You shout. Nothing. Only Pickle, your dog, is wide awake, barking at the humming TV."),
# c03 the headphones
("c03", "c03_n1", "N", "You run outside. The whole street is asleep. The mail man is asleep on the grass. A man is asleep in his car, with the radio humming."),
("c03", "c03_n2", "N", "When you pull your headphones down to listen, your eyes start to close. Your knees go soft. You slap them back on, and you are wide awake again."),
("c03", "c03_leo3", "LEO", "It's the sound. The sound is putting everyone to sleep. And these things are the only reason I'm not."),
("c03", "c03_n3", "N", "You check the battery. Eighty four percent. That's your clock now."),
# c04 the fun hour
("c04", "c04_n1", "N", "And for one hour, it's the best night of your life. You ride your bike down the middle of the highway. You build an ice cream sundae taller than your head, and leave the sleeping owner a note. Sorry. I owe you twelve dollars."),
("c04", "c04_n2", "N", "You walk onto the pitch of the World Cup final, in front of ninety thousand sleeping fans, and score the only goal of the night."),
("c04", "c04_leo4", "LEO", "And Leo scores! The crowd goes absolutely silent!"),
("c04", "c04_n3", "N", "Then you look up at the giant screen. The news is on. The anchor is asleep on his desk. And behind him there is a live map. London, asleep. Tokyo, asleep. Every city on Earth went quiet at the same minute."),
# c05 dad
("c05", "c05_n1", "N", "At the bottom of the screen, a red line is moving. Planes in the air, nine thousand. Every pilot asleep. And your stomach drops. Dad."),
("c05", "c05_n2", "N", "You open the flight app. Flight seven one four. Over the middle of the ocean, flying in a straight line. Fuel left, one hour forty five."),
("c05", "c05_n3", "N", "You call his phone. It rings and rings. Then the video call picks up, with the sound off. And there is your dad, asleep in the cockpit, his head on his chest."),
("c05", "c05_leo5", "LEO", "Dad. Dad, please wake up. Dad!"),
("c05", "c05_n4", "N", "Nothing. You are thirteen. Your battery says seventy percent. And the only way to save your dad is to wake up the entire planet."),
# c06 the heist
("c06", "c06_n1", "N", "On the way home, you see something impossible. A car is moving. An armored truck rolls down Main Street, slowly driving around the sleeping people. And it stops in front of the city bank."),
("c06", "c06_n2", "N", "Six men in black jackets jump out. Every one of them has bright orange plugs in his ears. They walk into the bank like they own it, and they start carrying out gold bars."),
("c06", "c06_n3", "N", "Then a man in a grey suit steps out of a black car. Victor Crane. You know his face. His company runs every phone tower in the country."),
("c06", "c06_crane1", "CRANE", "Six hours, gentlemen. The whole world asleep, and not one door locked. Banks first. Then the museum. Then the airport vault."),
("c06", "c06_n4", "N", "So the hum wasn't an accident. Somebody turned it on. And Pickle picks that exact moment to sneeze."),
("c06", "c06_crane2", "CRANE", "Well, well. A boy who's awake. Get him."),
# c07 Nora
("c07", "c07_n1", "N", "You run. Two of Crane's men run after you. You cut through the market, jump a sleeping fruit seller, and you are about to get caught, when a hand grabs your hood and pulls you into the bus station."),
("c07", "c07_n2", "N", "It's a girl in a purple jacket. Her name is Nora. She's twelve. She was born deaf, and tonight her hearing aids were in her pocket. The hum never reached her."),
("c07", "c07_nora1", "NORA", "Shh. Don't talk, I can't hear you anyway. I type fast. Read this."),
("c07", "c07_n3", "N", "She has been following Crane's trucks for an hour. The hum comes through the emergency alert network. And the master switch is in one place. The Emergency Broadcast Tower, on the hill across the river. Crane's tower."),
("c07", "c07_nora2", "NORA", "We turn it off, the world wakes up, and Crane gets caught with a truck full of gold. Deal?"),
("c07", "c07_n4", "N", "You look at the hill. Ten kilometers away. Your battery says sixty one percent. Your dad's plane has one hour and fifteen minutes."),
# c08 the city
("c08", "c08_n1", "N", "Crane's men have blocked the bridge with their trucks, so you take a fire truck. You can't drive. Nora can't drive. But it has a ladder, and the ladder reaches the next roof."),
("c08", "c08_n2", "N", "You cross the river on the roof of a train that stopped halfway, while the driver snores inside. Then you reach the zoo. The keepers are asleep. The animals are not. And the gate is wide open."),
("c08", "c08_n3", "N", "A giraffe is eating the leaves off a bus stop. Penguins are waddling down the road. And a very big, very awake lion is looking at Pickle."),
("c08", "c08_leo6", "LEO", "Nobody move. Pickle. Pickle, no. Pickle!"),
("c08", "c08_n4", "N", "Pickle runs. The lion runs after Pickle. You run after the lion. You all end up in an ice cream truck, with a lion licking the window. Nora throws out a box of frozen fish sticks, and the lion forgets you exist."),
("c08", "c08_n5", "N", "Nora looks at the fish sticks. Then at the lion. Then at the tower on the hill. And she smiles, the way people smile right before a very bad idea."),
# c09 the tower
("c09", "c09_n1", "N", "The tower is a giant grey needle with red lights on top. Four of Crane's men guard the door, and Crane's black car is parked right outside."),
("c09", "c09_n2", "N", "Then the guards see something. A trail of fish sticks, leading right to their feet. And at the other end of it, a lion. The guards scream and run down the hill. The lion follows the snacks."),
("c09", "c09_n3", "N", "Inside, the control room is full of screens, all saying the same word. Broadcasting. And standing in front of them, Victor Crane."),
("c09", "c09_crane3", "CRANE", "Clever kids. But you're too late. Look at your headphones, boy. How long do you have? A minute? I have all night."),
("c09", "c09_n4", "N", "He's right. Your headphones beep. Two percent. And you understand something. Crane can only stay awake because of two little orange plugs."),
("c09", "c09_n5", "N", "You run straight at him. He grabs your arm, but you reach up, and pull one plug out of his ear. His eyes roll back. And Victor Crane falls asleep, face down on his own control desk."),
("c09", "c09_n6", "N", "One percent. Zero. The music in your ears stops, and the hum rushes in like warm water."),
("c09", "c09_leo7", "LEO", "Nora. The red cable..."),
("c09", "c09_n7", "N", "And you fall asleep on the floor, with your hand still pointing."),
# c10 Nora alone
("c10", "c10_n1", "N", "Now Nora is alone. She can't hear the hum, so she can't tell which machine is making it. But she can feel it. She puts her hands on the walls, the desks, the cabinets, until she finds the one that shakes the most."),
("c10", "c10_n2", "N", "Behind it is a fat red cable. She pulls. It doesn't move. She puts her feet on the wall, and pulls with everything she has. The cable rips out. And for the first time in two hours, the world is silent."),
("c10", "c10_n3", "N", "But nobody wakes up. It's normal sleep now. Deep, heavy sleep. And flight seven one four has thirty five minutes of fuel."),
("c10", "c10_n4", "N", "Nora pours a bottle of cold water on your face. You wake up screaming. It works on you. Now it has to work on everyone."),
("c10", "c10_nora3", "NORA", "Same network. One alert. Every phone on Earth. What's the most annoying sound you know?"),
("c10", "c10_leo8", "LEO", "My alarm clock. Every Monday. The worst sound ever made."),
# c11 the alarm
("c11", "c11_n1", "N", "You plug your phone into the giant machine. Every country. Every phone. Every TV. Volume, maximum. You press send. And eight billion phones start ringing at once."),
("c11", "c11_n2", "N", "Above the ocean, your dad jumps so hard he hits his head on the ceiling. He sees the fuel light. He grabs the controls, and turns the plane toward the nearest runway."),
("c11", "c11_n3", "N", "Ninety thousand fans wake up and find out the score is one to nothing. For nobody. Ivy lifts her face out of the mashed potatoes, and asks why dinner is cold."),
("c11", "c11_n4", "N", "And Victor Crane wakes up with his face on the desk, a policeman on each side, and six of his men handcuffed next to a truck full of gold."),
# c12 after
("c12", "c12_n1", "N", "Thirty minutes later, flight seven one four lands on a small island with two minutes of fuel left. Your dad calls you from the runway. He is crying. You're crying. Pickle is barking at the phone."),
("c12", "c12_n2", "N", "The next day, you and Nora are on every news channel in the world. The kid with the headphones, and the girl who felt the sound. Pickle gets a medal, and eats it."),
("c12", "c12_nora4", "NORA", "Next time the world falls asleep, charge your headphones."),
("c12", "c12_n3", "N", "But one thing doesn't make sense. In the police car, they ask Crane how he built the hum. And he laughs."),
("c12", "c12_crane4", "CRANE", "Built it? I didn't build it. I just found out when it was coming. Somebody else sent that sound. And they'll send it again."),
("c12", "c12_n4", "N", "That night, Nora slows the recording down one hundred times. And deep inside the hum, there is a voice. Calm. Slow. Three words. Test one complete."),
("c12", "c12_n5", "N", "If the whole world fell asleep and only you were awake, what would you do first? Tell me in the comments. And subscribe, because someone out there is planning test two."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "LEO": dict(ref="max.wav", exag=.65), "NORA": dict(ref="zia.wav", exag=.6),
          "CRANE": dict(ref="doctor.wav", exag=.6), "NEWS": dict(ref="news.wav", exag=.5)}

LINE_TEMPO = {}

"""What If You Had Unlimited Aura? — v2 (owner 2026-11-29: v1 'very boring' → exaggeration from start to end, the world keeps
transforming, escalation every ~10 s: bedroom → street → city → world → stadium → space → planet tilts → aura split to 8 billion).
v1 kept in lines_v1.py.  L = [(chapter, id, speaker, text)]"""
L = [
# c01 hook
("c01", "c01_n1", "N", "What if you woke up with so much aura that the moon moved out of your way?"),
("c01", "c01_n2", "N", "You open your eyes. Outside your window, the sun rises two hours early, just to see you better. Every bird on the street lands on your windowsill, and bows."),
("c01", "c01_n3", "N", "Above your head, a number nobody else can see. Aura. Infinity. And it is still going up."),
# c02 the house transforms
("c02", "c02_n1", "N", "You walk into the bathroom. The mirror takes one look at you and cracks. Not from fear. From respect."),
("c02", "c02_n2", "N", "You turn on the shower. The water flows around you, because even water knows it is not cool enough to touch you."),
("c02", "c02_n3", "N", "In the kitchen, your cereal arranges itself into a picture of your face. The milk pours itself. The toaster plays a drum roll."),
("c02", "c02_n3b", "N", "Your dad walks in, takes one look at you, and quietly hands you the keys to his car. You are fourteen. You cannot drive. He does not care."),
("c02", "c02_mom1", "MOM", "Why is the kitchen glowing? And why is the cat bowing?"),
("c02", "c02_n4", "N", "Your little sister drops her spoon. It does not fall. It floats in the air, waiting for your permission."),
# c03 the street transforms
("c03", "c03_n1", "N", "You step outside, and the whole street changes. Every traffic light turns green. Cars park themselves on both sides, like a guard of honor."),
("c03", "c03_n1b", "N", "A dog chasing a cat stops in the middle of the road. The cat stops too. They both sit down and watch you walk by, like it is a parade."),
("c03", "c03_n2", "N", "Pigeons fly over your head in a perfect V. Then they rearrange themselves, and spell your name in the sky."),
("c03", "c03_n3", "N", "A stone statue in the park turns its head to watch you walk by. Nobody can explain it. The statue cannot explain it either."),
("c03", "c03_n4", "N", "Then it starts to rain. It rains on the whole city, except for one perfect circle around you."),
("c03", "c03_jay1", "JAY", "Bro. Bro! Why is it sunny only on you?"),
("c03", "c03_max1", "MAX", "Is it?"),
# c04 the school transforms
("c04", "c04_n1", "N", "At school, the hallway turns into a red carpet. Not a little one. A real one, with photographers. Nobody knows who called them."),
("c04", "c04_n2", "N", "The lockers swing open one by one as you walk past, like they are clapping. The fire alarm goes off, but only to play your entrance music."),
("c04", "c04_n3", "N", "In math class, you get every single answer wrong. So the teacher changes the answers."),
("c04", "c04_n3b", "N", "At lunch, the cafeteria lady serves your food on a golden plate she brought from home. The other kids get plastic trays. Nobody complains."),
("c04", "c04_n4", "N", "By lunch, the school has a new name. Max Academy. The principal wrote it on the front door himself, with a marker, while crying."),
# c05 the world transforms
("c05", "c05_n1", "N", "By the evening, the whole world feels it. In Paris, the Eiffel Tower leans a little bit toward your house."),
("c05", "c05_n2", "N", "In Egypt, the Sphinx turns around. In New York, every giant screen shows your face, and nobody paid for any of them."),
("c05", "c05_n2b", "N", "In Australia, ten thousand kangaroos start hopping toward your house. Nobody told them where you live. They just know."),
("c05", "c05_news1", "NEWS", "Breaking news. Scientists say the Earth is now spinning slower, so it can keep facing one teenager."),
("c05", "c05_n3", "N", "Astronauts on the space station report a purple light shining from one small bedroom on Earth. It is you. You are brushing your teeth."),
# c06 the rival
("c06", "c06_n1", "N", "Not everyone is happy. Kai was the coolest person on the planet until Tuesday. Now he is not even the coolest person on his street."),
("c06", "c06_n2", "N", "Kai trains for a week. He practices his slow walk in front of a mirror for nine hours a day. He buys a leather jacket made out of other leather jackets."),
("c06", "c06_kai1", "KAI", "Aura duel. Saturday. The biggest stadium in the country. The whole world watching."),
# c07 the stadium duel
("c07", "c07_n1", "N", "Saturday. One hundred thousand people in the stands. Two billion watching online. Kai arrives in a helicopter, with fireworks, smoke and a marching band."),
("c07", "c07_n2", "N", "He jumps out of the helicopter. No parachute. He lands on one knee, and the whole stadium shakes. Plus one million aura."),
("c07", "c07_n3", "N", "Your turn. You walk to the middle of the field. You sit down. And you tie your shoe."),
("c07", "c07_n3b", "N", "The stadium goes so quiet you can hear a shoelace. Two billion people lean closer to their screens."),
("c07", "c07_n4", "N", "Every firework in the sky stops in the air and turns into a star. The clouds move together and form your face. The helicopter lands by itself and turns off its engine, out of respect."),
("c07", "c07_n5", "N", "Kai's aura counter hits zero. Then it goes negative. Minus one billion. His sunglasses take themselves off and walk away."),
# c08 space
("c07", "c07_kai2", "KAI", "That is not fair! You did not even do anything!"),
("c08", "c08_n1", "N", "And that is when the sky goes dark. A ship the size of a city stops above the stadium. Somebody up there noticed."),
("c08", "c08_alien1", "ALIEN", "Earthling. Your aura has been detected across forty galaxies. Only one being in the universe may hold this much aura."),
("c08", "c08_n2", "N", "A beam of light lifts you off the ground, up through the clouds, out of the sky, into space. In front of you, the alien king. Seven eyes. Every one of them wearing sunglasses."),
("c08", "c08_alien2", "ALIEN", "Aura duel. The winner keeps the universe."),
("c08", "c08_n3", "N", "The alien spins a black hole on one finger. Planets line up behind him like backup dancers. Plus one trillion aura."),
("c08", "c08_n4", "N", "And you? You have no idea what to do. So you just float there, and you wave at your mom's house."),
("c08", "c08_max1", "MAX", "Hi, Mom!"),
("c08", "c08_n5", "N", "Somewhere on Earth, your mom waves back. The alien king starts crying. Seven eyes, seven rivers of tears. He gives you his crown and flies away forever."),
# c09 the cost
("c09", "c09_n1", "N", "You come back a hero of the universe. And that is when it gets weird."),
("c09", "c09_n2", "N", "Nobody talks to you normally anymore. Your mom asks for your autograph. Your sister calls you sir. Your own reflection steps out of the mirror to find someone cooler, looks around, and comes back."),
("c09", "c09_n2b", "N", "You try to buy an ice cream. The shop gives you the shop. You try to pay for the bus. The bus driver gives you the bus."),
("c09", "c09_n3", "N", "And Jay, your best friend since kindergarten, cannot even get close. Ten thousand fans, three news crews and a marching band are always between you and him."),
("c09", "c09_jay2", "JAY", "I miss when you were just Max. Now you're like a planet."),
("c09", "c09_n4", "N", "That night, the news shows something terrible. The whole Earth is slowly tilting toward your house. Oceans move. Mountains lean. The planet is bending just to look at you. And if it keeps going, it breaks."),
# c10 giving it away
("c10", "c10_n1", "N", "There is only one way to fix it. You cannot keep infinite aura. Nobody can."),
("c10", "c10_n1b", "N", "Jay pushes through ten thousand fans to reach you. He is the only person on Earth who still talks to you like a normal human."),
("c10", "c10_jay1", "JAY", "Bro, the planet is breaking. Do something dumb. Like, really dumb."),
("c10", "c10_n2", "N", "So you climb onto the roof, and you do the least cool thing anyone has ever done. You sneeze. On purpose. Badly. Into your hand."),
("c10", "c10_n3", "N", "Your aura explodes into eight billion tiny pieces of light. They fly over every city, every village and every ocean, and land on every single person on Earth."),
("c10", "c10_n4", "N", "A grandma in Brazil is suddenly amazing at dancing. A kid in Japan ties his shoe and his whole class claps. A dog in Canada gets a standing ovation for sitting."),
("c10", "c10_n5", "N", "The Earth slowly turns back. The moon goes back where it belongs. The sun says sorry and sets on time. And your counter falls all the way down to zero."),
# c11 ending
("c11", "c11_n1", "N", "The next morning, the sun rises at the normal time. The mirror does not crack. The cereal is just cereal. It is the best morning of your life."),
("c11", "c11_n2", "N", "At the school gate, Jay is waiting. You bump fists. Nobody films it. It is perfect."),
("c11", "c11_jay3", "JAY", "Welcome back, Max."),
("c11", "c11_n3", "N", "And then, very quietly, you hear a violin. You turn around. Your little sister is tying her shoe, and the moon is moving out of her way."),
("c11", "c11_n4", "N", "If you had infinite aura for one day, what is the first thing you would make the world do? Tell me in the comments. And subscribe, because this is not the last time the moon moves."),
]

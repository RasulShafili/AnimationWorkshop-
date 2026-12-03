"""What If You Had Infinite IQ During an Alien Invasion? — reference style (aura engine). Owner 2026-11-30: inventions + discoveries,
a girl falls in love with him slowly, very much. Ladder: cold open (10 minutes left) → ordinary genius life → ships arrive → discovery 1
(they navigate by sound) → silence dome → catch a drone, learn their language (with Nora's violin) → army bunker → invention montage →
discovery 2 (they are refugees) → the cost (calculating everything) / rooftop → the 10 minutes → speaking to the mothership → peace + confession.
Owner correction: NOT a love story — action first; Nora just quietly likes him, he is busy doing his job (no kiss, no hand-holding).
Cast: YOU (Eli), NORA, MOM, GENERAL (Hayes), VRAX (alien commander), SAM (best friend).  L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open
("c01", "c01_n1", "N", "Day three of the alien invasion. Ships the size of cities are floating over every capital on Earth. Every army has already tried. Every army has already lost."),
("c01", "c01_n2", "N", "And you are sixteen, standing on the roof of your school, holding a machine you built out of a microwave, a bicycle and your grandma's hearing aid."),
("c01", "c01_gen1", "GENERAL", "Kid, you have ten minutes. Then we fire everything we have."),
("c01", "c01_n3", "N", "Next to you, a girl with a violin is shaking. Three days ago, she hated you. Now she is the only person on Earth who believes you. So how did you get here?"),
# c02 before
("c02", "c02_n1", "N", "One week earlier. You have infinite IQ. You solved your first math test at age four. You solved the teacher's tax problems at age five. By ten, you were bored of everything."),
("c02", "c02_n2", "N", "So you hide it. You get a B on purpose. You lose at chess on purpose. You laugh at jokes you calculated three seconds before they were told."),
("c02", "c02_n3", "N", "Only one person notices. Nora. The second smartest person in your school. She finishes every test in nine minutes. You always finish in eight. She hates that."),
("c02", "c02_nora1", "NORA", "One day I'm going to find out how you do it. And then I'm going to beat you."),
# c03 the ships arrive
("c03", "c03_n1", "N", "Then, on a normal Tuesday, the sky turns dark at lunchtime. Phones die. Car alarms scream. Above the city, something enormous slides out of the clouds."),
("c03", "c03_n2", "N", "Everyone looks up at the ship. You look down, at the shadows. They move in perfect circles. And you hear a sound nobody else notices. A low hum. Seventeen beats per second."),
("c03", "c03_n3", "N", "A flock of birds flies straight toward the ship. The ship turns away from them. Not from the jets. Not from the missiles. From the birds."),
("c03", "c03_n4", "N", "And that is your first discovery. The ships can't see. They navigate by sound, like bats. The birds are just too loud for them."),
# c04 the silence dome
("c04", "c04_n1", "N", "So you go home and empty the garage. Two old speakers. A fan. Your dad's car battery. Your mom's noise cancelling headphones, which she will never see again."),
("c04", "c04_n2", "N", "By midnight, you have built a dome of silence. It swallows every sound on your street. Dogs bark without a sound. Your neighbor drops a pan, and nothing happens."),
("c04", "c04_n3", "N", "The alien drones fly over the whole city, scanning every house. They fly straight over your street, and they see nothing. To them, your street does not exist."),
("c04", "c04_nora2", "NORA", "Okay. Explain. Right now. How is my street silent?"),
("c04", "c04_n4", "N", "Nora is standing at your garage door in her pajamas, holding a flashlight like a weapon. She is not impressed. She is suspicious. That is a start."),
# c05 the drone and the language
("c05", "c05_n1", "N", "The next morning, a small drone gets lost inside your dome. You catch it with a vacuum cleaner. It is the size of a football, and it is very angry."),
("c05", "c05_n2", "N", "You open it up. There are no words inside. No numbers. The alien computer runs on music. Every command is a little melody."),
("c05", "c05_n3", "N", "You can learn any language in an hour. But you can't sing. So you need someone who can play anything by ear. Someone like the girl who has played violin since she was three."),
("c05", "c05_nora3", "NORA", "Let me get this straight. You need my help? You?"),
("c05", "c05_n4", "N", "She plays the drone's melody back to it. The drone stops struggling. It plays a melody back. You both stare at each other. And for the first time, Nora smiles at you. Just a little. Then she remembers she hates you."),
("c05", "c05_n5", "N", "That night, your phone finds a new WiFi network. Its name is just three musical notes. No password. Apparently, aliens don't believe in passwords."),
("c05", "c05_n6", "N", "You connect, and your brain does the rest. In one hour, you have downloaded their whole internet. Star maps. Engine blueprints. And about nine thousand videos of alien pets falling off things. Some things are the same everywhere."),
("c05", "c05_n7", "N", "Hidden behind all of it, one locked folder from the mothership. You can't open it yet. But you know one thing. Whatever is inside, they are very scared of someone seeing it."),
# c06 the army
("c06", "c06_n1", "N", "A satellite notices the one street on Earth the aliens can't see. By noon, three black helicopters land in your front yard. Your mom is still in her bathrobe."),
("c06", "c06_n2", "N", "They take you to a bunker under a mountain. Generals with too many medals tell you to sit down and stay quiet. Their radar has been broken for three days. You fix it with a paperclip. In four seconds."),
("c06", "c06_gen2", "GENERAL", "Who are you, son?"),
("c06", "c06_n3", "N", "And then the door opens, and Nora walks in with a fake badge that says assistant. She is holding her violin. Nobody knows how she got past forty soldiers. You calculate it. She did it by being polite."),
# c07 the inventions
("c07", "c07_n1", "N", "The next forty eight hours are the best of your life. You build a translator that turns alien music into English, using a karaoke machine."),
("c07", "c07_n2", "N", "You build a coat that bends light around itself, so whoever wears it becomes almost invisible. Nora wears it to steal the general's cookies."),
("c07", "c07_n3", "N", "You turn a fridge magnet and a car engine into a tractor beam. Your first test pulls a jeep across the parking lot. Your second test pulls the general's helmet off his head. Nobody laughs. Nora laughs."),
("c07", "c07_n4", "N", "On the second night, twenty alien drones find the bunker. Soldiers start shooting at the ceiling. You climb onto the roof with the tractor beam and grab three drones out of the air."),
("c07", "c07_n5", "N", "You swing them like a hammer into the other seventeen. Metal rains on the mountain. Nora watches you from the door, and quietly decides you are kind of cool. You don't notice. You are already fixing the beam."),
# c08 the second discovery
("c08", "c08_n1", "N", "And then you finally crack the locked folder from the mothership. Everyone in the bunker gets ready to hear a war plan."),
("c08", "c08_n2", "N", "It's not a war plan. It's a lullaby. A mother singing to her kid, on a ship that has been flying for three hundred years."),
("c08", "c08_n3", "N", "That's your second discovery. The aliens are not conquerors. Their star died. They are refugees. Thousands of families, looking for one thing. Water."),
("c08", "c08_n4", "N", "But their commander, Vrax, doesn't trust anyone. Every human who has ever spoken to them has fired a missile first. And he has decided to stop waiting."),
# c09 the infiltration
("c09", "c09_n1", "N", "To talk to the mothership, you need its map. And the only copy is inside an alien scout ship that landed in a stadium downtown, guarded by something three meters tall."),
("c09", "c09_n2", "N", "So you and Nora put on the invisible coats and walk straight through the front door. You can hear the guard breathing. Your brain calculates every step. Two hundred and twelve steps. No mistakes."),
("c09", "c09_n3", "N", "You plug the karaoke translator into their computer. The map downloads. Ninety percent. Ninety five. And then Nora sneezes."),
("c09", "c09_nora4", "NORA", "Sorry! Sorry, sorry, sorry!"),
("c09", "c09_n4", "N", "Every alarm in the ship goes off. The guard turns around. You grab Nora's arm, aim the tractor beam at a passing truck, and it pulls you both out of the ship at eighty kilometers per hour. Nora screams the whole way. You hold on to the map."),
# c10 the ten minutes
("c10", "c10_n1", "N", "Then the alarms go off. Vrax has given Earth one last message. Ten minutes. Then the ships fire on every city at once."),
("c10", "c10_n2", "N", "The generals want to fire every missile on the planet. You know that if they do, the aliens fire back. Nobody wins. Everybody loses."),
("c10", "c10_n3", "N", "So you grab your machine. The microwave, the bicycle, the hearing aid. It can send one message straight into the mothership. But it needs music. Perfect music. The kind you can't make."),
("c10", "c10_gen3", "GENERAL", "Kid, you have ten minutes. Then we fire everything we have."),
("c10", "c10_n4", "N", "Which brings us back to the roof. Nora is shaking so hard she can barely hold her bow. There is no time to calm her down. You hand her the music, and you aim the machine at the sky."),
("c10", "c10_eli1", "ELI", "Play it exactly like the first time. I'll handle the rest."),
# c11 the message
("c11", "c11_n1", "N", "She plays. Your machine turns her violin into a beam of light so bright the whole city sees it. The song goes straight into the mothership."),
("c11", "c11_n2", "N", "It's the lullaby. The same one the alien mother sang. And at the end, a few new notes, that you wrote. They mean, we have oceans. There is enough water for everyone."),
("c11", "c11_n3", "N", "Nine minutes. Nothing. Ten minutes. The giant ship starts to hum. Every soldier on Earth puts a finger on a trigger."),
("c11", "c11_vrax1", "VRAX", "Who taught a human to sing like us?"),
("c11", "c11_n4", "N", "And then, one by one, the lights on every ship in the sky go out. Not to attack. To land. Softly. On the ocean."),
# c12 peace
("c12", "c12_n1", "N", "One month later, there are alien kids at your school. They are terrible at football and amazing at music class. The general comes to visit, and asks you to fix his car radio."),
("c12", "c12_n2", "N", "Nora finds you after class. She finished the math test in seven minutes. She beat you, for the first time ever. She waits for you to say something."),
("c12", "c12_nora5", "NORA", "So? Aren't you going to say anything?"),
("c12", "c12_n3", "N", "You don't hear her. You are already drawing your next invention on the back of the test. Nora sighs, sits down next to you, and starts helping. Some things don't need to be calculated."),
# c13 CTA
("c13", "c13_n1", "N", "If you had infinite IQ, what is the first thing you would invent? Tell me in the comments. And subscribe, because the aliens are not the only ones who heard that song."),
]

"""What If Nobody Could Say NO to You? — island/rankzero look, Miko-style narration. Script v1, 2026-12-23.
Status: SCRIPT ONLY, waiting for the owner's OK (topic chosen by the owner 2026-12-23).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER: when Ben ASKS, people say yes, and then they have to do it. Only questions count, orders don't.
RULE 2 (planted with the pizza): the first yes wins. A yes without an ending never stops.
LOCK / WAY OUT, possible from the start: "Will you say no to me?" She has to say yes, so she has to say no. The first no ends it.
HEART OBJECT: the No Book (c02 plant 638, c04 thrown away, c05 Rosie dries it, c07 line 639, c08 framed + 640).
RUNNING GAGS: pizza man and the pizza tower; Omar's armbands (he can't swim); Mr. Pike's push-ups.
CAST: BEN, OMAR, ROSIE (14), PIZZA man, BAKER Mrs. Bell, MIA; silent: Mr. Pike, TV host, harbour master.
TURN 40 %: the baker who couldn't close. MIDPOINT: "Are we okay?" "Yes." LOW 70 %: a whole town that has to smile.
CLIMAX: his best friend can't leave the rock, because he said yes. One no sets everybody free. Then a yes that is real.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN (v2, 2026-12-23 evening) — the power at work: police car, fire engine, football team; then the harbour at night, Omar at the red pole
("c01", "c01_n1", "N", "You ask a policeman if you could borrow his car. He says yes. Then he looks down at his own mouth."),
("c01", "c01_n2", "N", "You ask the firemen for one little turn at the wheel. They say yes. The penguin rings the bell."),
("c01", "c01_n3", "N", "Everyone in town says yes to you now. Even when they don't want to. It's the best week of your life."),
("c01", "c01_n4", "N", "And it ends here. Your best friend is in the sea, and he can't leave. Because he said yes to you."),
("c01", "c01_n5", "N", "Tonight, you'd give everything you own to hear one tiny word. The word you've hated all your life."),
("c01", "c01_n6", "N", "Nine days earlier, you hear it before breakfast."),

# c02 SETUP — the boy everybody says no to
("c02", "c02_r1", "ROSIE", "No."),
("c02", "c02_n1", "N", "You only asked for the milk."),
("c02", "c02_n2", "N", "People say no to you. They always have. The bus driver says it before you open your mouth."),
("c02", "c02_n3", "N", "The football team said no. The chess club said no. The chess club has two members."),
("c02", "c02_n4", "N", "So you write them all down in a book. The No Book. You're at number six hundred and thirty-eight."),
("c02", "c02_o1", "OMAR", "You should ask for smaller things. Ask me for a crisp."),
("c02", "c02_n5", "N", "That's Omar. He's your best friend, and he's the only person who isn't in the book."),
("c02", "c02_n6", "N", "Every day after school, you two go fishing on the big rock in the harbour. Omar can't swim. He wears armbands. To fish."),
("c02", "c02_n7", "N", "And there's Mia. She sits by the window. There's an empty line in the book, and it has her name on it."),
("c02", "c02_n8", "N", "Then you turn seventeen. One cake. One candle. And you wish that somebody, just once, would say yes."),
("c02", "c02_n9", "N", "The candle goes out. Then, for one second, so does every light in town."),

# c03 AT FIRST AMAZING — yes
("c03", "c03_b1", "BEN", "Can I have the last piece?"),
("c03", "c03_r1", "ROSIE", "Yes. Wait. Why did I say yes?"),
("c03", "c03_n1", "N", "On the bus, you ask if you could skip all the stops. You're at school in four minutes. So are eleven confused nurses."),
("c03", "c03_n2", "N", "In sport, you ask Mister Pike if he could do the push-ups for once. He says yes. He looks surprised."),
("c03", "c03_n3", "N", "It has to be a question. Orders do nothing. But ask, and they say yes. And then they have to do it."),
("c03", "c03_b2", "BEN", "Could you bring us a pizza every day?"),
("c03", "c03_p1", "PIZZA", "Yes!"),
("c03", "c03_n4", "N", "Remember that one."),
("c03", "c03_n5", "N", "By Wednesday, you're captain of the football team. You're also president of the chess club. It has three members now."),
("c03", "c03_n6", "N", "The cinema plays your favourite film. The zoo lends you a penguin. Omar calls him Kevin."),
("c03", "c03_n7", "N", "You never ask Omar for anything. That's the deal. He made you shake hands on it."),
("c03", "c03_o1", "OMAR", "I want my yes to be mine."),
("c03", "c03_n8", "N", "But the pizza keeps coming. Every hour now. You ask the man if he could please stop."),
("c03", "c03_p2", "PIZZA", "Yes! See you at six!"),
("c03", "c03_n9", "N", "That's the second rule. The first yes wins. You can't take it back. It only stops when it's finished."),
("c03", "c03_n10", "N", "And 'every day' is never finished. The tower in the kitchen has reached the lamp."),

# c04 THE TURN — the baker
("c04", "c04_n1", "N", "On Friday, you're hungry, and the bakery is closing. Missus Bell already has her coat on."),
("c04", "c04_b1", "BEN", "Could you stay open until I come back?"),
("c04", "c04_n2", "N", "She says yes. Then somebody lets you drive a fire engine. And you forget."),
("c04", "c04_n3", "N", "It's Sunday night when you walk past. The light is still on."),
("c04", "c04_n4", "N", "There are nine hundred rolls on the floor. Missus Bell is holding on to the counter. She hasn't slept for two days."),
("c04", "c04_w1", "BAKER", "Ah, there you are. The usual?"),
("c04", "c04_n5", "N", "And because you've come back, her knees let go. You catch her. She weighs almost nothing. She's asleep before she lands."),
("c04", "c04_n6", "N", "She isn't even angry. In the morning, she sends you a cake. That's worse."),
("c04", "c04_n7", "N", "Then you remember Mister Pike. He's still in the sports hall. He's on push-up forty thousand."),
("c04", "c04_o1", "OMAR", "Give it back, Ben. Whatever it is."),
("c04", "c04_n8", "N", "You could try. But you think about six hundred and thirty-eight little lines. You drop the No Book in the bin."),
("c04", "c04_n9", "N", "Somebody takes it out again. You don't see who."),

# c05 MIDPOINT — a yes is worth nothing
("c05", "c05_n1", "N", "On Monday, Mia laughs at your joke about the penguin. A real laugh. You didn't ask for it."),
("c05", "c05_n2", "N", "There's a dance on Saturday. You open your mouth. And then you understand."),
("c05", "c05_n3", "N", "You can never ask her. Not ever. Because she'd say yes."),
("c05", "c05_n4", "N", "Now you hear it everywhere. Am I a good captain? Yes. Is this seat free? Yes. He gets up and stands."),
("c05", "c05_n5", "N", "That night, you ask Rosie if she's proud of you."),
("c05", "c05_r1", "ROSIE", "Yes."),
("c05", "c05_n6", "N", "She puts her hand over her mouth. She wanted to say something else. You'll never know what."),
("c05", "c05_n7", "N", "So you go to the one person who would tell you. But you're scared. And you break the deal."),
("c05", "c05_b1", "BEN", "Are we still friends?"),
("c05", "c05_o1", "OMAR", "Yes."),
("c05", "c05_n8", "N", "He says it so fast. He looks at you as if you'd hit him."),
("c05", "c05_o2", "OMAR", "I would have said it anyway. Now you'll never know."),
("c05", "c05_n9", "N", "Then your phone rings. It's television. Live tonight, for the whole town. The car is already here."),
("c05", "c05_b2", "BEN", "Will you stay right here? No matter what?"),
("c05", "c05_n10", "N", "It's only a small question. You don't even turn round to hear the answer."),

# c06 COST WAVE 2 + LOW POINT — everybody is happy
("c06", "c06_n1", "N", "The studio is warm and bright. They give you a gold chair. You think about Missus Bell, and Rosie's hand, and Omar's face."),
("c06", "c06_n2", "N", "And you want to fix it. All of it. With one good question. So you look into the camera."),
("c06", "c06_b1", "BEN", "Could everybody just be happy?"),
("c06", "c06_n3", "N", "And in every house, in every street, the whole town says yes."),
("c06", "c06_n4", "N", "It's beautiful. For about a minute."),
("c06", "c06_n5", "N", "Then a light falls on the cameraman's foot. He's smiling. There are tears running down his face, and he's smiling."),
("c06", "c06_n6", "N", "You run outside. A little boy has lost his mum. He's smiling. A shop is on fire. The owner is waving at it."),
("c06", "c06_n7", "N", "Nobody shouts. Nobody calls for help. Why would they? They're happy."),
("c06", "c06_n8", "N", "And you never said until when."),
("c06", "c06_n9", "N", "At home, there's pizza up to the ceiling. Rosie sits on the stairs. She's smiling, and she's shaking. She has your No Book."),
("c06", "c06_n10", "N", "She dried every page with her hairdryer. She asks you only one thing."),
("c06", "c06_r1", "ROSIE", "Ben? Where's Omar?"),
("c06", "c06_n11", "N", "You left him at four. It's nine o'clock now. And tonight is the highest tide of the year."),

# c07 CLIMAX
("c07", "c07_n1", "N", "You hear him before you see him. He has a whistle in his emergency kit. He's been blowing it for two hours."),
("c07", "c07_n2", "N", "And people came. Three hundred of them. They're standing on the wall, waving at him."),
("c07", "c07_n3", "N", "You take the little rowing boat. The waves throw it back twice. Then you get one hand on his jacket, and you pull."),
("c07", "c07_n4", "N", "His arms are locked around the pole. He's trying to let go. He can't."),
("c07", "c07_o1", "OMAR", "No matter what. You said no matter what."),
("c07", "c07_n5", "N", "Will you let go? Yes, he says. Will you come with me? Yes. Yes. And nothing moves. The first yes wins."),
("c07", "c07_n6", "N", "And that's how you got here. The water is at his chin. One armband is gone."),
("c07", "c07_n7", "N", "Then a book hits you on the head. Rosie is at the end of the wall. She has a very good arm."),
("c07", "c07_n8", "N", "It's open at the last page. Six hundred and thirty-nine. She's written her own name there. And after it, nothing."),
("c07", "c07_n9", "N", "She can't refuse you. Nobody can. Unless you ask for it."),
("c07", "c07_b1", "BEN", "Rosie! Will you say no to me?"),
("c07", "c07_r1", "ROSIE", "Yes!"),
("c07", "c07_n10", "N", "And a yes has to be done. She fights for it with her whole face. That word has been stuck for nine days."),
("c07", "c07_r2", "ROSIE", "No!"),
("c07", "c07_n11", "N", "It's the most beautiful thing anybody has ever said to you."),
("c07", "c07_n12", "N", "Three hundred smiles go out. Then somebody screams. Then everybody runs. Ropes. Lights. Boats."),
("c07", "c07_n13", "N", "And Omar's arms come off the pole. He's free. So the next wave takes him."),
("c07", "c07_n14", "N", "You hang over the side, and you hold out your hand. And now you don't know what he'll say."),
("c07", "c07_b2", "BEN", "Will you take my hand?"),
("c07", "c07_o2", "OMAR", "No! You forgot me!"),
("c07", "c07_n15", "N", "It's true. You don't argue. You just keep your hand there."),
("c07", "c07_b3", "BEN", "I did. I'm sorry."),
("c07", "c07_o3", "OMAR", "Ask me again."),
("c07", "c07_b4", "BEN", "Will you?"),
("c07", "c07_n16", "N", "He looks at you for one whole wave. Then he takes it."),
("c07", "c07_o4", "OMAR", "Yes. And that one's mine."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "The next morning, the whole town is in a terrible mood. It's wonderful."),
("c08", "c08_n2", "N", "Missus Bell closes at five. Exactly at five. She pulls the blind down right in front of your nose."),
("c08", "c08_n3", "N", "Mister Pike can't lift his arms, but he can open a tin with his chest."),
("c08", "c08_n4", "N", "You eat cold pizza for eleven weeks. Kevin goes back to the zoo. Omar visits him on Sundays."),
("c08", "c08_n5", "N", "And number six hundred and thirty-nine has a frame now. It hangs in the kitchen. Rosie signed it."),
("c08", "c08_n6", "N", "There's still one empty line, with one name on it. You've never been so scared of a question."),
("c08", "c08_b1", "BEN", "Do you want to go to the dance with me?"),
("c08", "c08_m1", "MIA", "No."),
("c08", "c08_n7", "N", "You write it down. Six hundred and forty."),
("c08", "c08_m2", "MIA", "I hate dancing. Do you want an ice cream?"),
("c08", "c08_n8", "N", "And in the morning, at breakfast, you ask your sister for the milk."),
("c08", "c08_r1", "ROSIE", "No."),
("c08", "c08_n9", "N", "She's already passing it to you."),
("c08", "c08_n10", "N", "So if nobody could ever say no to you... how would you know who really means yes?"),
]

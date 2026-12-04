"""What If You Woke Up When Your Parents Were Kids? — Infinite-IQ house style (frozen engine). Started 2026-12-04.
Ladder (owner 2026-12-04: you become your parents' classmates; dad = wild adventurer, fights, discoveries, extreme games; mom = most popular girl):
cold open (bike race vs the breaking dam) → 2026 boring strict accountant dad → 1996 capsule tape → wake in 1996, class 9B → Danny backflips into a trash can,
Rosa + fan club → quarry cliff jump → Hill Kids gang, Dead Man's Hill race → Rosa runs the school, 2026 dance → war-tunnel map → crack inside the dam = this
Saturday (brother Mike died that night) → mayor laughs, phone 1% photo → radio + fireworks evacuation, Brock saves Danny → everyone home incl. Mike →
record the tape (closed loop) → 2026: uncle Mike alive, dad takes you to the quarry → cliffhanger: mom's tape, 1981.
Light romance only at the end (owner 2026-12-04): hug after the flood, desk move, 'who is your mom?' — no kiss. Cast: SAM (you, 14), DANNY (dad at 14), ROSA (mom at 14), DAD (Dan, 44), BROCK (Hill Kids leader), MAYOR, MIKE (Danny's big brother, no lines).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open
("c01", "c01_n1", "N", "Nineteen ninety six. Midnight. You are riding a bike down a hill at sixty kilometers an hour, in the rain, behind a fourteen year old boy who is screaming with joy."),
("c01", "c01_n2", "N", "Behind you, the old dam is cracking. In front of you, a whole town is asleep. And the boy on the bike in front of you is your father."),
("c01", "c01_danny1", "DANNY", "Sam, faster! If we don't beat the water, nobody wakes up!"),
("c01", "c01_sam1", "SAM", "Dad, you're crazy!"),
("c01", "c01_n3", "N", "Thirty years before you were born, your dad was the craziest kid in town. And you are in his class. So how did you get here?"),
# c02 2026
("c02", "c02_n1", "N", "Twenty twenty six. You are fourteen. Your name is Sam. And your dad has one sentence for everything. When I was your age."),
("c02", "c02_dad1", "DAD", "When I was your age, I did my homework, I went to bed at nine, and I never got in trouble. Not once. Phone. On the table. Now."),
("c02", "c02_n2", "N", "Your dad is an accountant. He wears the same grey sweater every day. He thinks skateboards are dangerous, and roller coasters are illegal. You are pretty sure he was born forty years old."),
("c02", "c02_sam2", "SAM", "You were never a kid! You've never done one cool thing in your whole life!"),
("c02", "c02_n3", "N", "You slam the door and climb into the attic, the one place in the house where he never goes."),
# c03 the capsule
("c03", "c03_n1", "N", "In the dark corner, there is a rusty metal box. School time capsule. Class of ninety six. Inside, a broken skateboard, a photo of three kids covered in mud, a Walkman, and one cassette tape."),
("c03", "c03_n2", "N", "Someone wrote on the tape in black marker. For Sam. Play me when you think he's boring."),
("c03", "c03_n3", "N", "That's your name. On a tape that is thirty years old. You put on the headphones and press play. A boy laughs. And then your own voice says, see you in ninety six. The attic spins. Everything goes black."),
# c04 1996
("c04", "c04_n1", "N", "You wake up on wet grass. A football field. Your school. But the gym is brand new, the cars are boxy, and every single person has the same haircut."),
("c04", "c04_n2", "N", "No signal. No internet. A burger costs one dollar, and when you try to pay with your phone, the man looks at you like you just offered him a rock. The newspaper says September nineteen ninety six."),
("c04", "c04_n3", "N", "A teacher grabs your arm. You must be the new kid. You're late. And she pushes you into class nine B."),
# c05 the classmates
("c05", "c05_n1", "N", "The door opens, and the first thing you see is a boy standing on his desk, doing a backflip, and landing in a trash can. The whole class is screaming. The teacher is screaming louder."),
("c05", "c05_n2", "N", "Band-aid on his nose. Torn jeans. A skateboard under his chair. And the name on his notebook says Danny Cole. Your dad."),
("c05", "c05_danny2", "DANNY", "Hey, new kid! Nice shoes. They look like spaceships. You wanna see something crazy after school?"),
("c05", "c05_n3", "N", "And by the window sits the most popular girl in school. Rosa. Every kid wants to sit next to her. Every teacher loves her. She has a fan club. Actually. A real fan club. With badges."),
("c05", "c05_n4", "N", "That's your mom. Your mom, who makes you wear a jacket when it's twenty degrees outside."),
("c05", "c05_rosa1", "ROSA", "Danny Cole, if you break one more desk, I'm telling the principal. Again."),
# c06 first adventure
("c06", "c06_n1", "N", "After school, Danny takes you to the old quarry outside town. A drop of fifteen meters into green water. A sign that says Danger. Do not jump."),
("c06", "c06_n2", "N", "Danny jumps. Of course he does. Then he waits for you at the bottom, laughing. You jump too. It is the scariest, best thing you have ever done."),
("c06", "c06_n3", "N", "Your dad, the man who checks the weather three times before he walks to the car, just did a cannonball off a cliff."),
("c06", "c06_danny3", "DANNY", "My dad says I'm going to end up in the hospital. He's right. Seven times so far. Wanna see the scars?"),
# c07 the gang war
("c07", "c07_n1", "N", "Every day with Danny is a new adventure. Racing bikes through the forest. Climbing the water tower to paint your names on top. Building a raft out of old doors and sinking it in the river."),
("c07", "c07_n2", "N", "And then there are the Hill Kids. A gang of older boys led by Brock, who own the best skate spot in town, and say nobody from the valley can use it."),
("c07", "c07_brock1", "BROCK", "Valley rats don't skate here. Go back to your mud, Cole."),
("c07", "c07_n3", "N", "So Danny does what Danny does. He challenges Brock. One race. Down Dead Man's Hill. Winner takes the skate park forever."),
("c07", "c07_n4", "N", "The whole school comes to watch. Even Rosa. Danny is winning, until his wheel breaks at the bottom. He flies into a bush. Brock laughs. But Danny gets up, bleeding and smiling, and asks for a rematch."),
("c07", "c07_n5", "N", "That's when you know. Your dad was not born forty years old. Something happened to him."),
# c08 the popular girl
("c08", "c08_n1", "N", "Meanwhile, Rosa runs the whole school. Class president. Star of the school play. Captain of the volleyball team. She even has her own show on the school radio, every morning at eight."),
("c08", "c08_n2", "N", "You use your secret weapon. Twenty twenty six. You teach her one dance from your phone videos. By Friday, her whole fan club does it. By Monday, the whole town does it. Even the principal."),
("c08", "c08_rosa2", "ROSA", "Okay, new kid. You're weird, but you're cool. Where did you even learn that?"),
("c08", "c08_sam3", "SAM", "Let's just say, from the future."),
("c08", "c08_n3", "N", "Now the three of you are always together. The wild boy, the popular girl, and the new kid with the spaceship shoes. People call you the Valley Three."),
# c09 the discovery
("c09", "c09_n1", "N", "One weekend, Danny finds a map in his grandpa's garage. An old tunnel under the town, built during the war, that goes all the way to the dam."),
("c09", "c09_danny4", "DANNY", "Nobody has been down there in fifty years. Flashlights, ropes, sandwiches. We go tonight."),
("c09", "c09_n2", "N", "So you go. Through a rusty door. Down a hundred steps. Past rats, and old helmets, and a room full of maps on the walls. Rosa is screaming. Danny is having the best night of his life."),
("c09", "c09_n3", "N", "At the end of the tunnel, you are inside the dam. And the wall is wet. Water is coming through a crack as long as a bus. Dripping. Hissing. Growing."),
("c09", "c09_n4", "N", "And suddenly you remember. Your dad told this story once, only once, when he thought you were asleep. The night the dam broke. September twenty eighth, nineteen ninety six. That's this Saturday."),
# c10 nobody believes
("c10", "c10_n1", "N", "Eleven people never came home that night. And one of them, you remember now, was Danny's big brother, Mike. After that night, Danny never jumped off anything again."),
("c10", "c10_sam4", "SAM", "Mayor, the dam is going to break on Saturday. We saw the crack. You have to move everyone away from the river!"),
("c10", "c10_mayor1", "MAYOR", "Kids in a war tunnel at night? I should call your parents. That dam has stood for eighty years. Go home."),
("c10", "c10_n2", "N", "Nobody listens to three kids. Not in nineteen ninety six. So you show your friends the only proof you have. Your phone. One percent battery. One photo. A newspaper from the future. River takes the town."),
("c10", "c10_danny5", "DANNY", "That's my brother's name. On the list. Who are you, Sam?"),
("c10", "c10_n3", "N", "You tell them the truth. And they believe you. Because they saw the crack. And because you have Danny's nose."),
# c11 the night
("c11", "c11_n1", "N", "Saturday night. Rain like the sky is falling. No phones. No alerts. Half the town is asleep in the low streets by the river."),
("c11", "c11_n2", "N", "So the Valley Three make a plan. Rosa breaks into the school radio station and puts the town radio on her show. Danny and you take your bikes and every firework he has been hiding since summer."),
("c11", "c11_rosa3", "ROSA", "This is Rosa, live. This is not a joke. The dam is breaking. If you hear this, get up and go to the hill. Go now!"),
("c11", "c11_n3", "N", "You and Danny race down the street, launching fireworks over every roof. Lights turn on. Doors open. Families run up the hill in their pajamas."),
("c11", "c11_n4", "N", "And at midnight, the dam breaks. A wall of water, ten meters high. You and Danny ride up the hill with the river right behind your wheels."),
("c11", "c11_n5", "N", "Danny's bike hits a rock. He falls. The water is right there. And a hand grabs him. Brock. The bully from the hill. He pulls Danny onto his pickup truck, and drives you all to safety."),
("c11", "c11_n6", "N", "In the morning, the valley is a lake. But on the hill, everyone is standing together. Eleven people who never came home, came home. Including Mike."),
("c11", "c11_n7", "N", "Rosa runs through the crowd, finds Danny, and hugs him so hard he almost falls over again. For the first time in her life, the most popular girl in school has nothing to say."),
# c12 the cost and the tape
("c12", "c12_n1", "N", "The town calls you heroes. Rosa's radio show becomes famous. And Danny and Brock build the new skate park together."),
("c12", "c12_n1b", "N", "And on Monday, Rosa moves her desk next to Danny's. Her whole fan club is furious. Danny pretends not to notice. His ears are bright red."),
("c12", "c12_n2", "N", "But your phone is dead now. Your time here is almost up. Today they bury the class time capsule, and you know exactly what has to go inside. You and Danny record the tape together."),
("c12", "c12_danny6", "DANNY", "So in the future, I'm your dad. Wait. Then who is your mom?"),
("c12", "c12_n2b", "N", "You don't say anything. You just look across the field at Rosa. Danny looks too. Then he turns as red as a fire truck."),
("c12", "c12_danny7", "DANNY", "No way. No way! Okay. Am I at least still cool? Do I still jump off cliffs?"),
("c12", "c12_sam5", "SAM", "No. You're careful. You're boring. You never let me do anything. But now I know why. You're scared of losing someone again."),
("c12", "c12_n3", "N", "Danny is quiet for a long time. Then he writes on the tape. For Sam. Play me when you think he's boring. You put on the headphones. And everything goes black."),
# c13 2026
("c13", "c13_n1", "N", "You wake up in the attic. Twenty twenty six. Downstairs, someone is laughing. Your uncle Mike. You have never met an uncle Mike. Now he is sitting at your dinner table."),
("c13", "c13_n2", "N", "There are new photos on the wall. Three kids covered in mud. A skate park with your dad's name on it. And your mom, holding a radio award."),
("c13", "c13_dad2", "DAD", "Hey, spaceship shoes. Get your helmet. We're going to the quarry. I've been waiting thirty years to show you my backflip."),
("c13", "c13_n3", "N", "And then your mom hands you a second tape from the box. Her handwriting. For Sam. My turn. Nineteen eighty one. So, if you woke up in your parents' class, would you be friends with them? Tell us in the comments."),
]
if __name__ == "__main__":
    w = sum(len(t.split()) for *_, t in L); print(len(L), "lines,", w, "words, ~", round(w / 160, 1), "min")
VOICES = {"N": dict(ref="narrator.wav", exag=.6), "SAM": dict(ref="max.wav", exag=.65), "DANNY": dict(ref="danny.wav", exag=.65),
          "ROSA": dict(ref="zia.wav", exag=.7), "DAD": dict(ref="kai.wav", exag=.55),
          "BROCK": dict(ref="brock.wav", exag=.75), "MAYOR": dict(ref="news.wav", exag=.5)}

LINE_TEMPO = {}

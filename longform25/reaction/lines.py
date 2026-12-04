"""What If Your Reaction Time Was 10x Faster? — Infinite-IQ house style (parentskid engine). Started 2026-12-04.
Topic from the 2026-12-04 long-form outlier scan (Ifverse 4.7M on a 42k median); our own story and cast.
Rule of the story: your BRAIN is 10x faster, your BODY is not — every win comes from timing and thinking, never from super strength.
Ladder: cold open (rolling bus, frozen raindrops) → clumsiest kid in school → lightning at the bus stop → slow-motion kitchen → dodgeball
vs Tyler → viral video → 160 km/h pitch, coach → city hero (flowerpot, stroller) → TV, esports record, racing team, Dr. Reyes → cost
(days feel 10x longer, friends feel slow, 100x = nosebleed) → fight with Omar → Sky Loop rail crack, nobody believes him → emergency stop,
last car breaks off, Omar hangs 20 m up → 100x catch → hospital, friendship payoff → cliffhanger: the storm returns, Omar holds the sign.
No romance (Lena films the viral clip, quietly kind). Cast: MAX (you, 14, light skin), OMAR (best friend), TYLER (star athlete), LENA,
MOM, COACH, DOCTOR (Dr. Reyes), NEWS (anchor).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open
("c01", "c01_n1", "N", "A school bus with no brakes is rolling down the hill at fifty kilometers an hour. A little girl is standing in the middle of the road. Everyone is screaming."),
("c01", "c01_n2", "N", "Except you. Because for you, the bus is barely moving. The rain is hanging in the air like glass beads. You walk between the drops, take the girl's hand, and step onto the sidewalk."),
("c01", "c01_n3", "N", "A normal person needs a quarter of a second to react. You need two hundredths. Your reaction time is ten times faster than anyone on Earth."),
("c01", "c01_max1", "MAX", "Okay. That was close. Even for me."),
("c01", "c01_n4", "N", "One month ago, you were the clumsiest kid in your whole school. So how did you get here?"),
# c02 clumsy
("c02", "c02_n1", "N", "Your name is Max. You are fourteen. And you have dropped your phone so many times, the screen looks like a spider web."),
("c02", "c02_n2", "N", "In dodgeball you are always hit first. In basketball the ball hits your face. Last week you tripped on a cable and pulled down the whole science fair."),
("c02", "c02_tyler1", "TYLER", "Hey, butterfingers! Catch!"),
("c02", "c02_n3", "N", "That's Tyler. Best athlete in school, captain of everything. You did not catch. You never catch."),
("c02", "c02_omar1", "OMAR", "Forget him, man. You're the best gamer I know. Well. When the controller doesn't fall off your lap."),
("c02", "c02_n4", "N", "That's Omar, your best friend since kindergarten. The only person who never laughs at you."),
# c03 lightning
("c03", "c03_n1", "N", "Friday. A huge storm. You are waiting at the bus stop, alone, holding on to the metal sign so the wind doesn't push you over."),
("c03", "c03_n2", "N", "Then the sky turns white. A lightning bolt hits the sign. And everything goes silent."),
("c03", "c03_n3", "N", "You wake up in the hospital. The doctors say you are lucky to be alive. Not a single burn. Only a strange pattern on your hand, like the branches of a tree."),
# c04 slow world
("c04", "c04_n1", "N", "The next morning, something is wrong. A fly buzzes past your face, and you can count every flap of its wings."),
("c04", "c04_n2", "N", "In the kitchen, your mom drops a plate. You catch it. Then the fork. Then the egg that is still flying out of the pan. All before she finishes saying, oh no."),
("c04", "c04_mom1", "MOM", "Max? How did you do that? You can't even catch a bus!"),
("c04", "c04_n3", "N", "Your brain is working ten times faster than before. Your body is not. Your legs are the same. Your arms are the same. But now you always know exactly where to put them."),
("c04", "c04_n4", "N", "And there is a problem nobody warned you about. If your brain is ten times faster, then a forty five minute math class lasts seven and a half hours."),
("c04", "c04_max2", "MAX", "Please. Please just finish the sentence."),
# c05 dodgeball
("c05", "c05_n1", "N", "Gym class. Dodgeball. Tyler's team against yours. Tyler throws first, as hard as he can, straight at your face."),
("c05", "c05_n2", "N", "You catch it. Slowly. With one hand. The whole gym goes quiet."),
("c05", "c05_tyler2", "TYLER", "Lucky shot. Everybody, get him!"),
("c05", "c05_n3", "N", "Six balls at once. To you, they look like balloons floating in the air. You step left, you duck, you catch one, you throw it back. Then another. Then another."),
("c05", "c05_n4", "N", "Ninety seconds later, you are the last kid standing. Alone. Against Tyler. You let him throw one more time, catch it behind your back, and tap him on the shoulder with it."),
("c05", "c05_n5", "N", "Lena from your class filmed everything. By dinner, the video has two million views. The title says, clumsiest kid in school becomes a ninja overnight."),
# c06 skills
("c06", "c06_n1", "N", "Now everyone wants to test you. Omar pulls out the hardest video game he owns. You finish it on the highest level, without getting hit once."),
("c06", "c06_omar2", "OMAR", "Bro. That boss took me eight months. You did it in twelve minutes."),
("c06", "c06_n2", "N", "At the batting cage, the machine throws at one hundred sixty kilometers an hour. Professional players miss half of them. For you, the ball comes like a lazy soap bubble. You hit every single one."),
("c06", "c06_coach1", "COACH", "Kid, I've coached for thirty years. I've never seen eyes like yours. Come to the trials on Saturday."),
("c06", "c06_n3", "N", "But there is a price. Your brain is burning energy like a race car. You are hungry all the time. Five sandwiches for lunch. And every evening, a headache, like your brain is too big for your head."),
# c07 city hero
("c07", "c07_n1", "N", "Saturday morning, on the way to the trials, a flower pot slides off a balcony on the fourth floor. Right above an old man."),
("c07", "c07_n2", "N", "For everyone else, it's a blink. For you, you have time to see it, to think, to choose. You pull the old man one step back. The pot explodes on the sidewalk where he was standing."),
("c07", "c07_n3", "N", "Two streets later, a stroller rolls off the sidewalk, toward a car that can't stop in time. You don't run faster than the car. You just start running before anyone else even sees it."),
("c07", "c07_n4", "N", "You grab the handle, the car brakes, the baby laughs. Somebody filmed that too."),
("c07", "c07_news1", "NEWS", "They are calling him the fastest kid alive. Fourteen year old Max saved three lives this week, and scientists want to know how."),
# c08 famous
("c08", "c08_n1", "N", "Then everything gets very big, very fast. Morning shows. A racing team invites you to their simulator, and you beat their best driver by four seconds."),
("c08", "c08_n2", "N", "An esports team offers you one million dollars to play for them. Shoe companies want your face on billboards. Kids at school ask for your autograph. Even Tyler."),
("c08", "c08_n3", "N", "And a scientist named Doctor Reyes puts you in a machine that flashes lights at you, faster and faster."),
("c08", "c08_doctor1", "DOCTOR", "Normal people react in two hundred fifty milliseconds. You react in twenty five. And Max, when you are scared, your brain goes even deeper. Maybe a hundred times."),
("c08", "c08_doctor2", "DOCTOR", "But listen to me. Every time you go that deep, it costs you. Your brain gets very hot. Don't do it unless a life depends on it."),
# c09 the cost
("c09", "c09_n1", "N", "And slowly, the gift starts to feel like a trap. For you, every day lasts ten days. Every boring lesson is a week. Every night waiting to fall asleep feels endless."),
("c09", "c09_n2", "N", "When people talk, you already know the end of their sentence. You start finishing them. Out loud. Everyone hates it."),
("c09", "c09_n3", "N", "Omar is the one who suffers most. In your games, you are always waiting for him. At lunch, you are always on the phone with the racing team. You forget his birthday."),
("c09", "c09_omar3", "OMAR", "You know what, Max? You used to be slow, and I was always waiting for you. I never complained. Now you're the one who can't wait one second for me."),
("c09", "c09_max3", "MAX", "Omar, wait. That's not what I meant."),
("c09", "c09_n4", "N", "But he's already gone. And for you, the silence after the door closes lasts a very, very long time."),
# c10 the warning
("c10", "c10_n1", "N", "Two weeks later, the whole class goes to the opening of the new theme park. The biggest attraction is the Sky Loop. Forty meters high. Omar sits in the last car, next to Lena. He doesn't look at you."),
("c10", "c10_n2", "N", "And while you wait in line, you notice something nobody else can see. Every time a train goes past, one bolt on the top of the track shakes. A tiny bit more each time."),
("c10", "c10_n3", "N", "You count. It moves every lap. Your brain does the math before you even want it to. Two more laps. Maybe three. Then it breaks."),
("c10", "c10_max4", "MAX", "Stop the ride! The track is broken! Please, stop the ride!"),
("c10", "c10_tyler3", "TYLER", "Relax, superstar. It's brand new. You just want everybody to look at you again."),
("c10", "c10_n4", "N", "The operator laughs. The train starts climbing. And your best friend is in the last car."),
# c11 the rescue
("c11", "c11_n1", "N", "You run to the control booth. The emergency stop is a big red button behind a glass cover. You break the glass and hit it."),
("c11", "c11_n2", "N", "The train stops at the very top of the lift hill, just before the drop. It works. Then the jolt goes through the train, and the last car breaks off."),
("c11", "c11_n3", "N", "It rolls back down, and the safety teeth catch it with a loud clack. But Omar is thrown out of his seat. Now he is hanging from the edge of the track, twenty meters above the ground."),
("c11", "c11_omar4", "OMAR", "Max! I can't hold on!"),
("c11", "c11_n4", "N", "You climb the maintenance ladder. Your arms are burning. You are not stronger than anyone else. And then his fingers slip."),
("c11", "c11_n5", "N", "And you go deeper than ever before. A hundred times. The world stops. His hand is falling, a few centimeters every second. You can see every thread of his hoodie."),
("c11", "c11_n6", "N", "You don't have super strength. You have time. Time to pick the exact moment, the exact angle. You lean out, hook your foot around the ladder, and grab his wrist."),
("c11", "c11_n7", "N", "Time comes back. Blood from your nose. Omar's full weight on your arm. And below you, the sound of a fire truck ladder rising toward you. Then everything goes black."),
# c12 hospital
("c12", "c12_n1", "N", "You wake up in the same hospital as after the lightning. Omar is sitting next to your bed. He has been there all night."),
("c12", "c12_omar5", "OMAR", "You could have died, man. Doctor Reyes said your brain was hotter than a fever. Why did you do that?"),
("c12", "c12_max5", "MAX", "Because you waited for me for ten years. I could wait for you two seconds."),
("c12", "c12_n2", "N", "Doctor Reyes says your brain needs rest. No hundred times. Not for a long time. And from now on, when you talk to your friends, you'll let them finish their sentences."),
("c12", "c12_n3", "N", "The theme park closes the Sky Loop for repairs. The operator sends a letter. And Tyler comes to the hospital with a basketball signed by the whole team."),
("c12", "c12_tyler4", "TYLER", "Hey. Butterfingers. Thanks."),
# c13 cliffhanger
("c13", "c13_n1", "N", "One week later. You and Omar are playing games again. You lose on purpose. Sometimes. He knows."),
("c13", "c13_n2", "N", "Then the weather report comes on. A storm exactly like the one that hit you is coming back on Friday. And Omar looks at you with a very strange smile."),
("c13", "c13_omar6", "OMAR", "Same bus stop. Same sign. Friday night. You coming?"),
("c13", "c13_n3", "N", "What would you do with ten times faster reactions? Tell us in the comments. And subscribe, because next time, Omar is holding the sign."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "MAX": dict(ref="max.wav", exag=.65), "OMAR": dict(ref="danny.wav", exag=.65),
          "TYLER": dict(ref="brock.wav", exag=.75), "MOM": dict(ref="mom.wav", exag=.75), "COACH": dict(ref="kai.wav", exag=.6),
          "DOCTOR": dict(ref="doctor.wav", exag=.55), "NEWS": dict(ref="news.wav", exag=.5)}

LINE_TEMPO = {}

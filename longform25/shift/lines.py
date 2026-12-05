"""What If You Could Shapeshift Into Anything? — Infinite-IQ house style (stats engine). Started 2026-12-05. Script v2 (owner: "good but must be more gripping").
Topic from the 2026-12-05 outlier scan ("Shapeshift Into Anything" 464k in 9 days on a 2.5k-sub channel); our own story, cast and rules.
Rules of the power: picture something clearly + clench the fist → the body morphs into it (animals, objects, even water, cloud, fire).
COST: the longer you stay in a form, the more you think like it. Stay too long and you forget you were ever human.
v2 adds: a villain from minute 1 (Dr. Crane watches at the zoo) · a mini-hook at the end of every chapter · a trap + escape as water ·
twist: Crane steals Mimic, becomes a Shifter, robs the city wearing FINN's face → the whole city hunts Finn · shapeshifter duel ·
Crane becomes FIRE, forgets himself, turns into the wildfire heading for Lily's camp · Finn becomes the storm cloud (fire vs rain) ·
drawing of his face brings him back · cliffhanger: Lily gets licked by Mimic, two cats on the bed.
No romance (Maya = best friend). Cast: FINN (you, 12, light skin), MAYA (best friend, brown skin), MOM, LILY (sister, 6),
TANK (big kid), KEEPER (old zookeeper), CRANE (scientist, villain), NEWS (anchor).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open — runaway bus
("c01", "c01_n1", "N", "A city bus is flying down the hill. No brakes. The driver is screaming. And at the bottom of the hill, a little girl is crossing the road with her dog."),
("c01", "c01_n2", "N", "On a lamp post above the street sits a pigeon. That pigeon is you."),
("c01", "c01_n3", "N", "You dive. In the air, your wings turn into legs, and you hit the ground as a cheetah. Seventy miles an hour. You pass the bus."),
("c01", "c01_n4", "N", "Ten meters before the girl, you stop, turn around, and grow. Bigger. Heavier. Six tons. An elephant."),
("c01", "c01_n5", "N", "The bus slams into you. You slide back, back, back. And it stops, one step from the girl's nose."),
("c01", "c01_n6", "N", "Fifty phones are filming. So you turn into a fly, and you are gone."),
("c01", "c01_n7", "N", "This power will save hundreds of lives. It will turn your best friend into a hero, and your worst enemy into a monster. And one day, it will almost erase you forever."),
("c01", "c01_n8", "N", "Thirty days ago, you couldn't even win a game of tag. So how did you get here?"),
# c02 origin — the zoo
("c02", "c02_n1", "N", "Your name is Finn. You are twelve. The smallest kid in your class. And every day, you wish you were anything but you."),
("c02", "c02_n2", "N", "On a school trip to the zoo, you get lost in the old reptile house. In the last glass box sits a chameleon, gray, wrinkled, and very, very old."),
("c02", "c02_keeper1", "KEEPER", "That's Mimic. Two hundred years old, they say. Don't put your hand in there, kid. He doesn't like anybody."),
("c02", "c02_n3", "N", "But the lid is open. Mimic climbs onto your hand, looks right into your eyes, and licks your finger. Then he changes color. Your color."),
("c02", "c02_n4", "N", "You don't notice the man in the white coat, standing in the dark behind the snake tanks. He saw everything. And he is smiling."),
("c02", "c02_n5", "N", "That night, your skin is tingling. You stare at your cat on the bed, and you think, how easy her life must be. You clench your fist."),
("c02", "c02_n6", "N", "Your hands shrink. Your ears slide to the top of your head. Your pajamas fall on the floor, and out of them crawls a little gray cat."),
# c03 chaos at home
("c03", "c03_n1", "N", "Your real cat hisses and jumps out of the window. You try to scream. It comes out as meow."),
("c03", "c03_n2", "N", "It takes you an hour to change back. Then you can't stop. A dog. A parrot. A goldfish, which is a terrible idea, because you are on the carpet."),
("c03", "c03_n3", "N", "You flop to the bathroom, think of yourself as hard as you can, and you're back, lying in the bathtub, soaking wet."),
("c03", "c03_n4", "N", "In the morning, Mom comes into your room. You panic, and turn into the first thing you see. A lamp."),
("c03", "c03_mom1", "MOM", "Finn? Finn, you're late for school! And why do we have two lamps?"),
("c03", "c03_lily1", "LILY", "Hi Finn. Nice lamp. I won't tell Mom. If you give me your dessert. For a month."),
# c04 school
("c04", "c04_n1", "N", "At school, Tank is waiting for you. The biggest kid in seventh grade. He takes your lunch every day, and today he wants your phone too."),
("c04", "c04_tank1", "TANK", "Hey, shrimp. Phone. Now. Or you're going in the trash can again."),
("c04", "c04_n2", "N", "You don't fight. You just think of one animal. Tank grabs you by the shirt, and he is suddenly holding a skunk."),
("c04", "c04_n3", "N", "Tank smells so bad that the principal sends him home for three days. The whole school smells it for a week."),
("c04", "c04_n4", "N", "In gym class, you climb the rope with a monkey's arms. You jump the bar with a kangaroo's legs. Small changes. Nobody notices. Except one person."),
# c05 Maya
("c05", "c05_maya1", "MAYA", "Finn. Your ears were furry for two seconds. And kangaroos don't go to our school. What is going on?"),
("c05", "c05_n1", "N", "Maya. Your best friend since kindergarten. She wants to be a vet, and she knows every animal on the planet. So you show her."),
("c05", "c05_n2", "N", "In the empty field behind the gym, you turn into a horse. Maya's mouth drops open. Then she climbs on your back."),
("c05", "c05_n3", "N", "You gallop. Then you think bigger. Your legs fold into wings. You become an eagle the size of a car, and you fly her over the whole city."),
("c05", "c05_maya2", "MAYA", "This is the best day of my life! Can you go higher? No, wait, don't go higher! Okay, go higher!"),
("c05", "c05_n4", "N", "That night, Maya writes the rules in her notebook. Rule one. Nobody can know. Rule two. Never stay in one shape too long. Because nobody knows what happens if you do."),
("c05", "c05_n5", "N", "You will break both rules. Very soon."),
# c06 hero
("c06", "c06_n1", "N", "Rule one lasts exactly nine days. Then an apartment building catches fire."),
("c06", "c06_n2", "N", "A family is trapped on the sixth floor. The fire truck ladder is too short. So you become a condor with wings twelve meters wide, and you carry them down, one by one."),
("c06", "c06_n3", "N", "A week later, the river floods the old town. A school bus is stuck in the water. You turn into a boat, with a motor that sounds a lot like you yelling."),
("c06", "c06_news1", "NEWS", "Breaking news. A mystery hero is saving lives all over the city. It can turn into anything. People are calling it the Shifter."),
("c06", "c06_n4", "N", "Then you save a cruise ship from the rocks as a blue whale. Thirty meters long. Four thousand people cheering at a whale. The Shifter is on every T shirt in town. Even Tank wears one."),
("c06", "c06_crane1", "CRANE", "Shifter. I am Doctor Crane. I know what you are. Come to my lab, and together we will change the world."),
("c06", "c06_n5", "N", "It's the man from the reptile house. And you say no."),
# c07 trap
("c07", "c07_n1", "N", "Three days later, a call on the news. A child trapped in an old factory by the harbor. You fly in through the window as a hawk. And the doors slam shut behind you."),
("c07", "c07_n2", "N", "There is no child. There's a steel cage dropping from the ceiling, and Doctor Crane on the other side of the bars."),
("c07", "c07_crane2", "CRANE", "A gorilla can't bend these bars. An elephant won't fit. So, little Shifter, what are you going to be now?"),
("c07", "c07_n3", "N", "You think of the one thing no cage can hold. Your body melts into water, splashes on the floor, and pours down the drain."),
("c07", "c07_n4", "N", "You come out in the sea, gasping, human again. You escaped. But on the way out, you saw something on Crane's desk. An empty glass box. And a gray tail."),
("c07", "c07_crane3", "CRANE", "Run, Finn. I don't need you anymore. I have Mimic."),
# c08 cost
("c08", "c08_n1", "N", "You don't sleep for three days. You fly over the city as an eagle, looking for Crane. Six hours without landing. Rule two, broken."),
("c08", "c08_n2", "N", "When you finally land, Maya runs to you. And you look at her, and you don't know her name."),
("c08", "c08_n3", "N", "You open your wings to fly away. The sky feels like home. Then she does the whistle. The one you two made up in kindergarten."),
("c08", "c08_maya3", "MAYA", "Finn! It's me! Your name is Finn, you hate broccoli, and you owe me twelve dollars! Come back!"),
("c08", "c08_n4", "N", "Your feathers fall away. You're on your knees in the grass, shaking. Your name is Finn. You remember. Barely."),
("c08", "c08_n5", "N", "That night, you look in the mirror and can't remember if your eyes were always this color. You have been everything. And you are forgetting who you are."),
# c09 twist — the fake Finn
("c09", "c09_n1", "N", "Then your phone explodes with messages. You're on the news. Not the Shifter. You. Finn."),
("c09", "c09_news2", "NEWS", "Security cameras show this twelve year old boy robbing three banks tonight. He turned into a bear to break the vault. Police are searching for him now."),
("c09", "c09_n2", "N", "It's your face on every camera. But you were home all night. Crane has Mimic's power now. And he is wearing you."),
("c09", "c09_n3", "N", "Police cars stop outside your house. Mom is crying. Your face is on every screen in the city. And the only person who believes you is Maya."),
("c09", "c09_maya4", "MAYA", "He wants you to hide. So we don't hide. We find him."),
("c09", "c09_n4", "N", "And Tank, the kid you turned into a skunk, walks up to your door, pulls off his Shifter T shirt, and says, I saw where the fake you went. The old forest. Let's go."),
# c10 duel
("c10", "c10_n1", "N", "Deep in the forest, Crane is waiting. Wearing your face. Then he drops it, and becomes a grizzly bear."),
("c10", "c10_n2", "N", "You become a wolf. He becomes a lion. You become a rhino, and knock him through three trees. He becomes a snake and wraps around your legs."),
("c10", "c10_n3", "N", "You turn into a hawk and pull up into the sky. He follows as a falcon, faster than you. You crash into the trees, and you're human again, bleeding, out of tricks."),
("c10", "c10_crane4", "CRANE", "Two hundred years of power, wasted on a child. Watch, Finn. This is what a real Shifter becomes."),
("c10", "c10_n4", "N", "And Crane turns into something no living thing should ever become. Fire."),
("c10", "c10_n5", "N", "He laughs, and the laugh becomes a roar of flames. But fire doesn't think. Fire doesn't remember. In ten seconds, there is no Crane left inside. Only hunger."),
("c10", "c10_n6", "N", "The fire races through the forest. Straight toward the summer camp at the lake. Where your little sister Lily is sleeping."),
# c11 cloud
("c11", "c11_lily2", "LILY", "Finn, I'm scared. The sky is all orange. Are you coming?"),
("c11", "c11_n1", "N", "Three hundred kids. The only road is gone. The fire planes are an hour away. The fire is ten minutes away. You need something bigger than anything alive."),
("c11", "c11_maya5", "MAYA", "Finn, no. If you become something with no brain, you might never come back. Look at Crane!"),
("c11", "c11_finn1", "FINN", "Then you bring me back. Promise me, Maya."),
("c11", "c11_n2", "N", "You run to the edge of the hill and jump. You become an eagle, and then you keep growing, wider and wider, until you are not an eagle anymore."),
("c11", "c11_n3", "N", "You are a storm cloud. Two kilometers wide. Dark, heavy, and full of water. Fire against rain."),
("c11", "c11_n4", "N", "Thunder rolls, and the rain comes down. On the trees, on the flames, on three hundred kids standing in the lake. The fire hisses. It shrinks. It screams."),
("c11", "c11_n5", "N", "And in the last burning tree, the flames pull together into a man. Crane falls into the mud, alive, staring at his hands. He doesn't even know his own name."),
("c11", "c11_n6", "N", "But you don't either. A cloud doesn't remember. And slowly, the wind starts pulling you away."),
# c12 coming back
("c12", "c12_n1", "N", "Down at the lake, Maya, Lily and Tank hold up a huge piece of cardboard. On it is a drawing. A boy with messy hair, a crooked smile, and a pigeon on his shoulder."),
("c12", "c12_lily3", "LILY", "Finn! That's you! Come back! You still owe me a month of dessert!"),
("c12", "c12_n2", "N", "Tank whistles your whistle. He learned it from Maya on the way. And somewhere inside the cloud, a thought. That's me. I'm Finn."),
("c12", "c12_n3", "N", "The rain gets thicker in one spot. It pulls together. And a soaking wet twelve year old falls into the lake with a giant splash."),
("c12", "c12_maya6", "MAYA", "You came back. You actually came back. Never do that again. Okay, maybe once more. But never again."),
# c13 payoff
("c13", "c13_n1", "N", "Crane is arrested. Tank's phone filmed everything, and the city finally knows who robbed the banks. Mom hugs you so hard you almost turn into a pancake."),
("c13", "c13_n2", "N", "You don't need to be the biggest thing in the world anymore. The shape you like most is your own. Maya keeps the drawing on your wall, just in case."),
("c13", "c13_n3", "N", "And Mimic? You found him in Crane's lab, and you're taking him back to the zoo tomorrow. Tonight, he sleeps in a box in your room."),
# c14 cliffhanger
("c14", "c14_n1", "N", "In the morning, the box is open. Lily is sitting on the floor, giggling, with Mimic on her hand."),
("c14", "c14_lily4", "LILY", "Finn, look! The lizard licked me! Is that bad?"),
("c14", "c14_n2", "N", "She sneezes. And there are two cats on your bed."),
("c14", "c14_n3", "N", "What would you turn into first? Tell us in the comments. And subscribe, so you don't miss part two."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "FINN": dict(ref="max.wav", exag=.65), "MAYA": dict(ref="zia.wav", exag=.65),
          "MOM": dict(ref="mom.wav", exag=.75), "LILY": dict(ref="lily.wav", exag=.7, fx="kid"), "TANK": dict(ref="brock.wav", exag=.75),
          "KEEPER": dict(ref="kai.wav", exag=.55, fx="old"), "CRANE": dict(ref="doctor.wav", exag=.6), "NEWS": dict(ref="news.wav", exag=.5)}

LINE_TEMPO = {}

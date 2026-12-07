"""What If Your Strength Doubled Every Day? — longform25 engine, Infinite-IQ house style. Started 2026-12-07.
Outlier: "What Happens If Your Muscles Double Every Day?" 1.34M in 6 days on an 8k-sub channel.
RULES OF THE WORLD (keep consistent in every shot):
 1. Owen's 13th birthday wish ("I wish I was stronger") → from the next midnight his strength DOUBLES every midnight.
    Day n = x2^n. Counter on screen: "DAY 5 · x32". Day 10 x1,024 · Day 20 x1,048,576 · Day 25 x33,554,432 · Day 30 x1,073,741,824.
 2. His body gets tougher with it (he never breaks bones), but his WEIGHT stays the same → he breaks what he touches, not himself.
    Cushioned control = "feather mode": slow, open hands, holding his breath.
 3. Big moves need anchoring: at the dam his feet dig into the bedrock.
 4. Day 31 midnight: it stops and resets to normal. Never explained (the wish).
Cast: OWEN (you, 13, light skin, red hoodie, short brown hair), TESS (13, brown skin, braids, green jacket, glasses, notebook/tablet; friend only, the brain),
MIA (7, little sister, pigtails, yellow dress, stuffed bunny), MOM (nurse scrubs), DAD (dam engineer, orange hard hat, hi-vis vest),
DANTE (14, big bully, buzz cut, black tee → becomes a friend), GENERAL HALE (50s, army uniform, grey moustache), soldiers, Coach, crowds, ship crew.
Places: Owen's house (kitchen, bedroom), school (gym, cafeteria, hallway), street/parking lot, news studio, canal + giant cargo ship,
city street (sneeze), desert army base (bunker, test range), Clearwater Dam above the town (canyon, dam top, control room), hilltop at night.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open — day 25, the dam
("c01", "c01_n1", "N", "A dam is cracking. Forty million tons of water are pushing through the concrete, and right below it, a town of twelve thousand people is still asleep."),
("c01", "c01_n2", "N", "Then something falls out of the sky. A thirteen year old kid lands on the canyon wall so hard that the whole mountain shakes. He grabs a piece of the cliff the size of a house, rips it out like a slice of cake, and jams it into the crack."),
("c01", "c01_owen1", "OWEN", "Hold. Just hold. Please hold!"),
("c01", "c01_n3", "N", "That kid is you. Twenty five days ago, you couldn't open a pickle jar. And every single night since then, at midnight, your strength has doubled."),
("c01", "c01_n4", "N", "So what if your strength doubled every day? Day one, you're twice as strong. Day thirty, you're a billion times stronger than any human who ever lived. Let's go back to the start."),
# c02 the wish
("c02", "c02_n1", "N", "Your name is Owen. Today you turn thirteen. There's a cake with thirteen candles, your mom is filming, and your little sister Mia is holding your present behind her back."),
("c02", "c02_mia1", "MIA", "Make a wish! A big one!"),
("c02", "c02_n2", "N", "You look at the pickle jar on the counter, the one you couldn't open this morning, while your dad laughed at you. And you close your eyes. I wish I was stronger. You blow. Every candle goes out."),
("c02", "c02_n3", "N", "At midnight, the clock in your room clicks over to twelve. You don't feel a thing. But the next morning, the pickle jar opens like it was never closed. And you beat your dad at arm wrestling. Twice."),
("c02", "c02_dad1", "DAD", "Okay. Okay! Who's been training in secret?"),
# c03 days 2-4
("c03", "c03_n1", "N", "Day two. Four times stronger. You squeeze the toothpaste, and it paints the whole mirror. Day three. Eight times. You open the car door, and the handle stays in your hand."),
("c03", "c03_n2", "N", "Day four. Sixteen times stronger. You sit down on your bed, a little too fast, and all four legs snap at once. Mom comes running. Mia is laughing so hard she can't breathe."),
("c03", "c03_mom1", "MOM", "Owen. What is going on with you?"),
("c03", "c03_owen2", "OWEN", "I don't know! I think it's getting stronger every night!"),
# c04 day 5 school
("c04", "c04_n1", "N", "Day five. Thirty two times stronger. And you have gym class. The only person who believes you is your best friend Tess, because she wrote down every broken thing in a notebook, and the numbers double. Every. Single. Day."),
("c04", "c04_tess1", "TESS", "Two, four, eight, sixteen. Owen, if this keeps going, by the end of the month, you won't be strong. You'll be a natural disaster."),
("c04", "c04_n2", "N", "Then Dante shows up. Fourteen, the biggest kid in school, and he has taken your lunch money for two years. Today he wants your lunch money and a dodgeball match."),
("c04", "c04_dante1", "DANTE", "Come on, noodle arms. Throw one. I dare you."),
("c04", "c04_n3", "N", "You throw it as softly as you can. The ball goes past Dante's ear, through the gym wall, across the parking lot, and lands on the roof of the school across the street. The whole gym goes quiet."),
# c05 day 7 the car
("c05", "c05_n1", "N", "Day seven. One hundred and twenty eight times stronger. After school, you hear a crash. A car has rolled off its jack in the parking lot, and somebody is trapped under it. It's Dante. His leg is stuck under the wheel."),
("c05", "c05_dante2", "DANTE", "Help! Somebody, help me! I can't get out!"),
("c05", "c05_n2", "N", "Six adults try to lift it. It doesn't move. You walk up, put one hand under the bumper, and lift the whole car over your head, like a box of pizza. Dante crawls out, and he stares at you, with his mouth open."),
("c05", "c05_n3", "N", "Somebody filmed it. By dinner, the video has twenty million views. By breakfast, there are news vans outside your house, and a reporter is asking Mia if her brother is an alien."),
# c06 day 10 the cost
("c06", "c06_n1", "N", "Day ten. One thousand times stronger. And the fun starts to stop. You can't hold a pencil. You can't use a phone. A football team offers you a million dollars, and you can't even sign the paper, because the pen explodes in your hand."),
("c06", "c06_n2", "N", "You eat with a steel spoon that Dad made at work. You sleep on the floor, because beds don't last. And when Mia runs to hug you after school, you have to step back."),
("c06", "c06_mia2", "MIA", "Why can't I hug you anymore?"),
("c06", "c06_owen3", "OWEN", "Because I could hurt you, bunny. Just a little longer, okay? I promise."),
("c06", "c06_n3", "N", "That night, Tess shows you her notebook. She has done the math to the end of the month. Day twenty, a million times stronger. Day thirty, a billion. And nobody knows if it ever stops."),
# c07 day 13 General Hale
("c07", "c07_n1", "N", "Day thirteen. Eight thousand times stronger. At seven in the morning, three army trucks park in front of your house. A man in a uniform knocks on the door very, very politely. General Hale."),
("c07", "c07_hale1", "HALE", "Son, in two weeks you'll be able to knock down a building by sneezing. You can't live in a town anymore. Let us take care of you."),
("c07", "c07_n2", "N", "Mom says no. Dad says no. You say no. You learn to move like a feather, slow, with open hands, holding your breath. It works. For a while."),
("c07", "c07_n3", "N", "Then the biggest cargo ship in the world gets stuck sideways in a canal. Four hundred meters of steel, and a thousand ships waiting behind it. The news says it could take weeks."),
# c08 day 16 the ship + the sneeze
("c08", "c08_n1", "N", "Day sixteen. Sixty five thousand times stronger. You step into the water, put your shoulder against the bow, and push. Slowly. Gently. The ship slides back into the middle of the canal, and every sailor on deck starts screaming and cheering."),
("c08", "c08_n2", "N", "You are a hero on every screen on Earth. And two days later, on your own street, you get a cold."),
("c08", "c08_n3", "N", "Day eighteen. You feel it coming. You try to hold it in. You can't. You sneeze. Every window on the street blows out. Car alarms scream for three blocks. Mr. Patel's fence lands in the next town."),
("c08", "c08_owen4", "OWEN", "I'm sorry! I'm so sorry! I didn't mean to!"),
("c08", "c08_n4", "N", "Nobody is hurt. But that night, you sit on the roof, looking at your town, and you know Hale was right. You call him. He sends a helicopter. You don't sit inside it. You hold onto the outside, so you don't break it."),
# c09 day 20 the desert base
("c09", "c09_n1", "N", "Day twenty. A million times stronger. Your new home is a concrete bunker in the middle of the desert, three hundred miles from your family. The walls are two meters thick. You still leave hand prints in them."),
("c09", "c09_n2", "N", "Every night Tess calls from home. She talks you through her math, and every night, Mia holds her stuffed bunny up to the screen, so the bunny can say goodnight too."),
("c09", "c09_tess2", "TESS", "Day twenty five, you'll be thirty million times stronger. If you jump, you won't land for minutes. Promise me you won't jump."),
("c09", "c09_n3", "N", "But Hale has other plans. He shows you a screen full of targets. Bridges. Bases. Enemy ships."),
("c09", "c09_hale2", "HALE", "One push from you, and no army on Earth can stop us. You'd be the most powerful weapon in history, son."),
("c09", "c09_owen5", "OWEN", "I'm not a weapon. I'm a kid who wants to go home."),
# c10 day 25 the earthquake
("c10", "c10_n1", "N", "Day twenty five. Thirty three million times stronger. At four in the morning, every alarm in the base goes off at once. An earthquake has hit three hundred miles away, right under Clearwater Dam. Right above your town."),
("c10", "c10_n2", "N", "On the screen, a crack is running down the face of the dam. And on top of the dam, in an orange hard hat, is your dad. He's on the night shift."),
("c10", "c10_dad2", "DAD", "Get everyone out of the valley! It's not going to hold! It's not going to hold!"),
("c10", "c10_hale3", "HALE", "Nobody leaves this base! That is an order!"),
("c10", "c10_n3", "N", "You walk outside. You bend your knees. You break your promise to Tess. And you jump."),
# c11 holding the dam
("c11", "c11_n1", "N", "The ground behind you caves in like a bowl. You fly over mountains, over clouds, over sleeping cities. Three hundred miles in four minutes. And you come down on the canyon wall next to the dam."),
("c11", "c11_n2", "N", "Water is already shooting out of the crack like a fire hose. You dig your feet into the bedrock. You rip a slab of the cliff the size of a house, and you push it into the crack. Then you put both hands on the concrete and you push the two halves of the dam back together."),
("c11", "c11_tess3", "TESS", "Owen, the left side! The left side is bigger! I can see it on the news!"),
("c11", "c11_n3", "N", "Down in the valley, sirens are going. And someone is running door to door, banging on every house, carrying a little girl with a stuffed bunny. It's Dante. He's carrying Mia up the hill."),
("c11", "c11_n4", "N", "For forty minutes you hold the dam with your bare hands, while the water pushes back with forty million tons. Until the last car is out of the valley. Until Dad is off the dam. Until the engineers open the spillway and the water level starts to drop."),
("c11", "c11_dad3", "DAD", "You can let go, son. It's over. You can let go now."),
("c11", "c11_n5", "N", "You let go. The dam holds. And the whole valley, standing on the hill in the morning light, starts to clap. Even General Hale, on the news, slowly salutes."),
# c12 day 30 → 31 + cliffhanger
("c12", "c12_n1", "N", "Day thirty. A billion times stronger. You sit alone on top of a mountain, so you can't hurt anyone. Tonight, at midnight, it doubles again. And nobody knows what two billion even means."),
("c12", "c12_mia3", "MIA", "Owen, when can you come home? When can I hug you?"),
("c12", "c12_owen6", "OWEN", "Soon, bunny. I promise. Soon."),
("c12", "c12_n2", "N", "Midnight. You close your eyes and wait for it. Nothing happens. You pick up a rock and squeeze. It doesn't break. You try to lift a boulder. It doesn't move. You're normal. You're just you again."),
("c12", "c12_n3", "N", "By sunrise you're home. Mia runs at you down the driveway, and for the first time in twenty days, you catch her, and you hug her as hard as you want. And then Mom. And then Dad. And then, a little awkwardly, Dante."),
("c12", "c12_n4", "N", "Two weeks later, it's Mia's birthday. Seven candles. She looks at you, closes her eyes, and whispers her wish. I wish I was strong. Just like Owen."),
("c12", "c12_n5", "N", "The next morning, Mia opens the pickle jar with two fingers. The lid flies across the kitchen and sticks in the wall. Day one."),
("c12", "c12_n6", "N", "So tell me in the comments. What would you do on your first day? And if you want to see what happens to Mia in part two, subscribe, because her power doesn't double every day. It doubles every hour."),
]
VOICES = {"N": dict(ref="narrator.wav", exag=.6), "OWEN": dict(ref="max.wav", exag=.65), "TESS": dict(ref="zia.wav", exag=.6),
          "MIA": dict(ref="lily.wav", exag=.7, fx="kid"), "MOM": dict(ref="mom.wav", exag=.6), "DAD": dict(ref="doctor.wav", exag=.6),
          "DANTE": dict(ref="brock.wav", exag=.65), "HALE": dict(ref="hale.wav", exag=.55)}

LINE_TEMPO = {}

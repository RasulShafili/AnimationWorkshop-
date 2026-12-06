"""What If Time Became Money? — longform25 engine, Infinite-IQ house style. Started 2026-12-07. Script v1.
Topic: owner pick 2026-12-07 (research: "In Time" recaps 8.4M/3.9M, WatchData 735k, no cartoon what-if long video). Our own story —
NOT the In Time plot (no arm digits, no time zones, no Robin Hood bank robbery).
RULES OF THE WORLD (keep consistent in every shot):
 1. One morning all money on Earth turns to grey dust. Every person has a gold ring of light on the left wrist = years left to live.
 2. Your body follows your ring: everyone LOOKS like (80 − years left). Fewer years → older; more years → younger. Instant, with a gold shimmer.
 3. Pay by touching wrists (ring-to-ring); shops use Tap Gates. Work earns time (1 hour of work ≈ 1 hour 30 min).
 4. So KIDS are the richest people on Earth, old people the poorest. Prices: coffee 5 min, bus 10 min, pizza 1 hour, phone 2 years, car 6 years.
Cast: MILO (you, 13, light skin, teal hoodie, 67 years), AMIR (best friend, brown skin, joker, cap), JUNE (quiet planner, freckles, glasses — friend only,
no romance), GRANDMA ROSE (79, 1 year 2 months left, ex-nurse), MOM, HALE (old CEO of Minute Bank → buys years and turns 25, gold suit), NEWS.
Climax: Hale's live "Free Year" offer to the whole planet; the kids reverse the Tap Gates; Milo holds the master gate. Cost: Milo keeps 10 years less.
Cliffhanger: a newborn baby's ring shows ∞.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open — the upside-down world
("c01", "c01_n1", "N", "Look at your wrist. That gold ring is not jewelry. It's your life. Every coffee, every bus ride, every slice of pizza is paid in minutes of it."),
("c01", "c01_n2", "N", "A nine year old girl sells thirty years for a new phone. The gold light flows out of her wrist, and in three seconds she is a woman of thirty nine, screaming at her own hands."),
("c01", "c01_n3", "N", "Across the street, an old man in a gold suit buys forty years. His wrinkles melt away. He walks out of the bank twenty five years old, laughing."),
("c01", "c01_hale1", "HALE", "Time isn't a gift, my friends. It's a product. And I am buying."),
("c01", "c01_n4", "N", "On top of his glass tower stands a young man in a teal hoodie. Ten thousand people below are looking up at him. His ring says fifty seven years. Three weeks ago, he was thirteen. In one minute, he is going to give almost all of it away."),
("c01", "c01_n5", "N", "That young man is you. Three weeks ago, money still existed. So how did the whole world end up here?"),
# c02 the morning money died
("c02", "c02_n1", "N", "Your name is Milo. Three weeks ago, you wake up and reach for the five dollars on your desk. It crumbles into grey dust between your fingers."),
("c02", "c02_n2", "N", "In the kitchen, Mom is staring at her wallet. Dust. The TV says it's the same everywhere. Every coin, every bill, every bank account on Earth. Gone in one night."),
("c02", "c02_news1", "NEWS", "Nobody knows how it happened. But every person on the planet woke up with the same thing. A ring of light on the left wrist. Scientists say it's counting."),
("c02", "c02_n3", "N", "You look at yours. Sixty seven years, two months, four days. And the last number is going down. Second by second."),
# c03 kids are rich
("c03", "c03_n1", "N", "At the corner shop, the prices have changed overnight. Milk, three minutes. Bread, two. You tap your wrist on the gate, and it beeps. Your ring drops by five minutes."),
("c03", "c03_n2", "N", "And that's when everyone figures it out. If money is time, then the richest people on Earth are not bankers. They are kids."),
("c03", "c03_amir1", "AMIR", "Milo. I have seventy years. Seventy! I can buy a car! I can't drive, but I can buy one!"),
("c03", "c03_n3", "N", "Your best friend Amir buys pizza for the whole school. Twelve year olds rent limousines to go to class. Grown ups line up at the school gate, asking kids for one minute for the bus."),
("c03", "c03_n4", "N", "It feels amazing. For about four days."),
# c04 grandma
("c04", "c04_n1", "N", "Then you visit Grandma Rose. She was a nurse for forty years. She taught you to ride a bike. And you see her wrist."),
("c04", "c04_n2", "N", "One year. Two months. Her fridge is empty, because milk costs time, and she doesn't have any to spare."),
("c04", "c04_rose1", "ROSE", "Don't look at me like that, sweetheart. I've had a long, beautiful life. Now help me with this jar. My hands are terrible."),
("c04", "c04_n3", "N", "On the way home, you count. Every old person on your street. Mr. Patel, eight months. The man from the bakery, two years. The kids are buying limousines, and the grandparents are buying nothing at all."),
# c05 Minute Bank
("c05", "c05_n1", "N", "One week later, a glass tower opens downtown. The Minute Bank. Its owner is Mister Hale, the oldest, richest man in the city, with only three years left on his ring."),
("c05", "c05_n2", "N", "Hale has a deal for kids. Sell us one year, and get the newest game console. Five years, a phone. Ten years, a motor scooter. The line goes around the block."),
("c05", "c05_hale2", "HALE", "Kids, you have seventy years. You'll never miss one or two. Who wants to be the coolest kid in school today?"),
("c05", "c05_n3", "N", "Amir sells two years for a gaming chair. Nobody notices it at first. His jaw is a bit wider. There's a shadow on his lip. He looks fifteen."),
("c05", "c05_n4", "N", "And every night, the old man in the tower gets a little younger."),
# c06 the rule nobody saw
("c06", "c06_n1", "N", "That's the rule nobody understood. Your body follows your ring. Fewer years, older body. More years, younger body."),
("c06", "c06_n2", "N", "At school, the kids who sold the most are gone. One boy sold twenty years for a sports car. He comes to class with grey hair and a bad back, and his feet don't reach the pedals anymore. They reach too far."),
("c06", "c06_june1", "JUNE", "Hale isn't selling toys. He's buying lives. Look. Every gate in the city sends its time to one place. His tower."),
("c06", "c06_n3", "N", "That's June. She sits behind you in class and never talks. But she spent all week mapping every Tap Gate in the city on a wall full of red string."),
# c07 the price of grandma
("c07", "c07_n1", "N", "Then the phone rings. Grandma Rose has fallen. At the hospital, the doctor shows you her wrist. Three weeks."),
("c07", "c07_n2", "N", "You don't think. You take her hand, and you press your wrist against hers. Ten years. The gold light flows out of you, and her ring jumps to ten years, three weeks."),
("c07", "c07_n3", "N", "Her grey hair turns brown. Her hands stop shaking. And in the mirror, your face is longer. Your voice cracks when you speak. You look twenty three."),
("c07", "c07_rose2", "ROSE", "Milo. What did you do? Oh, my boy. What did you do?"),
("c07", "c07_milo1", "MILO", "Same thing you did for me. Every time I fell off that bike."),
# c08 the plan
("c08", "c08_n1", "N", "Now Hale is twenty five, and he wants more. The news announces it everywhere. Tomorrow at noon, the Free Year."),
("c08", "c08_hale3", "HALE", "Tomorrow, every person on Earth gets one year of free food and free rent. All you do is touch the nearest gate at twelve o'clock. Just one year from each of you. That's all I ask."),
("c08", "c08_june2", "JUNE", "Eight billion people. One year each. That's eight billion years going into one man. He'd never die. And he'd own everyone who's left."),
("c08", "c08_n2", "N", "June found something else. The gates don't only take time. They can send it back. There is one master gate on the roof of the tower. If someone holds it when all the gates are open, the flow reverses."),
("c08", "c08_amir2", "AMIR", "So someone just has to hold a magic metal plate while eight billion years go through them. Cool. Easy. Not me."),
# c09 into the tower
("c09", "c09_n1", "N", "At eleven fifty, the three of you walk into the Minute Bank. Amir with a pizza box and a delivery cap. June with a laptop. You in a suit three sizes too small. You look twenty three. Nobody stops you."),
("c09", "c09_n2", "N", "On the hundredth floor, the vault is a giant glass hourglass. Inside, gold light swirls like a storm. Every year Hale has ever bought, from every kid in the city."),
("c09", "c09_n3", "N", "June plugs her laptop into the wall. Amir blocks the elevator with a vending machine. And you climb the last ladder onto the roof, into the wind."),
("c09", "c09_hale4", "HALE", "You. The boy who gave his grandmother ten years. Do you know how stupid that was? I could make you rich, Milo. I could make you young forever."),
("c09", "c09_milo2", "MILO", "I don't want forever. I want my grandma to see me grow up. The normal way."),
# c10 noon
("c10", "c10_n1", "N", "Twelve o'clock. All over the planet, people reach for the gates. Shops in Tokyo, buses in Cairo, a school in Brazil. Eight billion hands."),
("c10", "c10_n2", "N", "You slam both hands onto the master gate. June hits enter. And the whole tower shakes."),
("c10", "c10_n3", "N", "The gold light comes up through the building, through the roof, through your arms. It burns. Your ring spins. Fifty years. Forty. Thirty. Your hair goes grey. Your back bends. You are an old man, holding on."),
("c10", "c10_june3", "JUNE", "Don't let go! It's turning! Milo, it's turning around!"),
("c10", "c10_n4", "N", "And then the light reverses. The hourglass cracks, and a storm of gold pours out of the tower, across the city, back to every wrist it came from."),
("c10", "c10_n5", "N", "The boy with grey hair is a boy again. Amir's mustache disappears. Grandparents in every street feel the gold come home. And in the middle of the roof, Mister Hale is getting older. Fifty. Seventy. Ninety."),
("c10", "c10_hale5", "HALE", "No. No, no, no. That's mine. All of it was mine."),
# c11 after
("c11", "c11_n1", "N", "When it's over, you are lying on the roof. Your hands are young again. Your ring says fifty seven years. Ten years less than before. The ten you gave to Grandma. The tower kept its promise for that."),
("c11", "c11_n2", "N", "The world doesn't go back to money. But it changes. Kids share minutes at the bus stop. A new law says no one can sell more than one year. And every old person on your street gets five years from the city."),
("c11", "c11_rose3", "ROSE", "Ten years older and still can't tie your shoes. Come here. And then you're taking me dancing."),
("c11", "c11_n3", "N", "Life is good. Until one night, in the hospital where Grandma used to work, a baby is born. The nurse lifts her tiny wrist, and drops the chart."),
("c11", "c11_n4", "N", "The ring doesn't show years. It shows a symbol nobody has ever seen. An eight lying on its side. Infinity."),
("c11", "c11_n5", "N", "If you had sixty years on your wrist, would you sell one of them? And for what? Tell me in the comments. And subscribe, because that baby is going to change everything."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "MILO": dict(ref="max.wav", exag=.65), "JUNE": dict(ref="zia.wav", exag=.6),
          "AMIR": dict(ref="brock.wav", exag=.75), "ROSE": dict(ref="mom.wav", exag=.55, fx="old"), "HALE": dict(ref="doctor.wav", exag=.6),
          "NEWS": dict(ref="news.wav", exag=.5)}

LINE_TEMPO = {}

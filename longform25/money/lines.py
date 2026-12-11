"""What If Your Money Doubled Every Day? — IFNation house format (story-longform). Script v3, 2026-12-10.
Owner 2026-12-10 on v2: "not an AI pile of words" — needs real FILM SCENES, romance, many different emotions; our films are too
NEUTRAL. So v3 = 17 scenes, each with its own emotion, conflict and acting (see the EMO line above each scene; the build
must show these on the faces: cry / shout / laugh / shaking hands / hugging). Dialogue is now ~25 % (film-like).
Romance = innocent 12-year-old crush (Lily, lemonade, "Bold."), no kiss, no dating.
RULES OF THE WORLD (never explained on screen):
 1. Every morning at 6:00 the money Owen owns doubles. The NEW money always comes out of the piggy bank's slot as PENNIES.
 2. Money he gives away or spends stops doubling, but stays in the world (that breaks the prices).
 3. Only Rosie's first penny (pink nail-polish heart) is real. Everything else came out of the pig.
 4. Breaking the pig makes every pig-made coin AND everything paid with them vanish (rent payment, bakery purchase too).
Numbers (day N = 0.01 x 2^(N-1)): d7 $0.64, d14 $81.92, d17 $655, d20 $5,243, d22 $20,972, d24 $83,886 (21 t of pennies),
d30 $5.37M, d33 $42.9M, d35 $172M, d37 $687M, d38 $1.37B, d39 $2.75B (=275 billion pennies). Penny = 2.5 g.
Cast: OWEN (you, 12, BLUE hoodie), KAI (12, best friend, ORANGE hoodie, pickle jar, later a bike bell), ROSIE (6, PINK hoodie,
pigtails, pink-heart penny), MOM (nurse, RED cardigan-hoodie + white hospital ID badge, ponytail, calculator), LILY (12, crush, new girl,
YELLOW-GREEN hoodie (reserve it), long dark braid, lemonade stand), GRANDMA ALVAREZ (81, Lily's grandma, baker, apron, rolling pin),
DEX (bully, grey hoodie), MRS. PRATT (bank lady, glasses, grey bun), TV HOST, NEWS ANCHOR, LAWYER, FIREMEN, CROWD.
Heart objects: Rosie's pink-heart penny (c02 → c14 → c16 → c17) and Lily's lemonade cup (c04 → c15 → c17).
Places: kitchen at night (calculator, Final Notice on the fridge), Owen's bedroom + kitchen below, Elm Street bakery with
Lily's lemonade stand, bank, school cafeteria, Mom's car, garage, talk-show studio, helicopter over Main Street, Main Street
shops, bike shop, grocery checkout, warehouse behind the bowling alley (outside: doors, crowd, TV trucks; inside: penny mountain, pig on top).
Real facts (sources in the description): penny weighs 2.5 g (US Mint, since 1982); 1 cent doubled daily is over $5 million on
day 30 (math); Germany 1923: prices doubled about every 4 days, pay carried in wheelbarrows, kids played with bundles of
banknotes (Hanke & Krus; period photos).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: tension, fear. Night warehouse, walls groaning, the crowd outside.
("c01", "c01_n1", "N", "Five fifty eight in the morning. You're standing on a mountain of pennies. Two hundred and seventy five billion of them. And the walls around you are cracking."),
("c01", "c01_n2", "N", "In two minutes, there will be twice as many. On the other side of those walls, the whole town is waiting. Your mom. Your best friend. The girl you like."),
("c01", "c01_n3", "N", "And your little sister Rosie, holding up one tiny penny with a pink heart on it. Thirty nine days ago, that penny was all you had."),
# c02 HOME — EMO: quiet worry, love. Night kitchen, Mom with hospital badge, calculator, pink Final Notice.
("c02", "c02_n1", "N", "Day one. It's late. Mom is at the kitchen table with a pile of bills and a calculator. She still has her hospital badge on. She types the same numbers three times, like the answer might change."),
("c02", "c02_n2", "N", "You're Owen. You're twelve. You're supposed to be asleep. There's a pink letter on the fridge that says Final Notice. Mom turns it over when she sees you."),
("c02", "c02_mom1", "MOM", "We're fine, baby. Go to bed."),
("c02", "c02_n3", "N", "Your sister Rosie is six. She heard it too. She paints a pink heart on a penny with Mom's nail polish, and drops it into your piggy bank."),
("c02", "c02_rosie1", "ROSIE", "For luck. So we're fine."),
# c03 DISCOVERY — EMO: wonder, giggling joy. Bedroom 6 a.m., flashlight under the blanket.
("c03", "c03_n1", "N", "At six in the morning, something goes clink. You shake the pig. Two pennies. One with a pink heart. One without."),
("c03", "c03_n2", "N", "The next morning, four. Then eight. You wake Rosie up, and you count them under the blanket with a flashlight, whispering, like it's a bank robbery."),
("c03", "c03_rosie2", "ROSIE", "Is it magic?"),
("c03", "c03_owen1", "OWEN", "It's ours."),
("c03", "c03_n3", "N", "Every morning, your money doubles. At first, it's amazing."),
# c04 LILY — EMO: crush, awkward, blushing, her teasing smile, his first big laugh moment. Bakery + lemonade stand, sunny.
("c04", "c04_n1", "N", "Day seven. Sixty four cents. There's a new girl on Elm Street. Lily. She sells lemonade outside her grandma's bakery. Fifty cents a cup."),
("c04", "c04_n2", "N", "You pay in pennies. She counts every single one, slowly, looking right at you the whole time."),
("c04", "c04_lily1", "LILY", "Fifty pennies. Bold."),
("c04", "c04_n3", "N", "Your face goes the color of her lemonade sign. You still don't have a seat on your bike. She notices."),
("c04", "c04_lily2", "LILY", "Where's your seat?"),
("c04", "c04_owen2", "OWEN", "It's a standing bike."),
("c04", "c04_n4", "N", "She laughs. It's the best sound you've heard all year. You keep the cup. You ride home standing up, and you don't feel your legs at all."),
# c05 JOY MONTAGE — EMO: triumph, comedy; Kai's calm pride. Bank, bike shop, cafeteria.
("c05", "c05_n1", "N", "Day fourteen. Eighty two dollars, in pennies, in a laundry basket. The bank lady counts them for forty minutes."),
("c05", "c05_pratt1", "PRATT", "Next time, bring a wheelbarrow."),
("c05", "c05_n2", "N", "You get real bills. They double too. But the new money always comes out as pennies."),
("c05", "c05_n3", "N", "Day seventeen. Six hundred and fifty five dollars. A brand new bike. With a seat. You still ride it standing up past the bakery. Just in case."),
("c05", "c05_n4", "N", "Your best friend Kai has been collecting cans for a whole year to buy his own bike. Two hundred and twelve dollars in a pickle jar. You offer him the rest."),
("c05", "c05_kai1", "KAI", "Nah. Then it's not mine."),
("c05", "c05_n5", "N", "You think he's crazy. Day twenty. Dex, the biggest kid in sixth grade, takes your lunch money every Monday. This Monday, you hand him five thousand dollars."),
("c05", "c05_dex1", "DEX", "Uh. Thanks?"),
("c05", "c05_n6", "N", "He gives you your lunch back. He doesn't know what else to do."),
# c06 THE RENT — EMO: tenderness, Mom crying with relief, Owen's quiet pride. Landlord door at night; Mom's car in the morning.
("c06", "c06_n1", "N", "Day twenty two. Twenty one thousand dollars. That night, you slide an envelope under the landlord's door. No name."),
("c06", "c06_n2", "N", "In the morning, Mom opens a letter in the car. Rent paid in full. She puts her head on the steering wheel and cries. You watch from the window. It's the good kind of crying. You didn't know there were two kinds."),
# c07 THE FLOOR — EMO: shock, Mom's anger + fear (shaking hands), then disbelief, laughing-crying, family hug, happiness peak.
("c07", "c07_n1", "N", "Then it gets bigger. A penny weighs two and a half grams. That's nothing. Until you have eight million of them."),
("c07", "c07_n2", "N", "Day twenty four. Breakfast. A crack. A roar. And your bedroom floor comes through the kitchen ceiling. Your bed. Your desk. Twenty one tons of pennies. Right into Mom's cereal."),
("c07", "c07_mom2", "MOM", "Owen! Where did this come from?"),
("c07", "c07_n3", "N", "She isn't just angry. She's scared. Her hands are shaking. She thinks you stole it. So the next morning at six, you take her to the garage, and you show her."),
("c07", "c07_n4", "N", "The pig coughs, and a fountain of pennies sprays across the floor. Mom sits down right there. She laughs, and laughs, and then she's crying, and then she's hugging you and Rosie so hard your ribs hurt."),
("c07", "c07_mom3", "MOM", "We're okay. We're really okay."),
("c07", "c07_n5", "N", "That night at the store, for the first time ever, Mom doesn't look at a single price. Rosie gets the big cookies. Mom gets the good coffee."),
# c08 FAME — EMO: pride, glamour, fake friends; Lily's soft rejection (hurt, confusion). Studio, cafeteria, bakery step.
("c08", "c08_n1", "N", "Day thirty. Five million dollars. You buy the empty warehouse behind the bowling alley, just for the pig. You pay in cash. Twelve backpacks."),
("c08", "c08_n2", "N", "Somebody films you buying pizza for every school in town. Nine million views. The internet calls you Penny Boy. On a talk show, the host asks how a twelve year old got so rich."),
("c08", "c08_owen3", "OWEN", "Started with one penny."),
("c08", "c08_n3", "N", "The audience laughs. But it's true. One cent, doubled every day for thirty days, is over five million dollars. Not magic. Just math."),
("c08", "c08_n5", "N", "You buy Lily a necklace with a diamond the size of a grape. She looks at it for a long time. Then she puts it back in your hand."),
("c08", "c08_lily3", "LILY", "I liked the pennies better."),
("c08", "c08_n6", "N", "You don't get it. You think it just wasn't expensive enough."),
# c09 THE HELICOPTER — EMO: euphoria (dancing crowd, money snow), then creeping dread (price tags flipping).
("c09", "c09_n1", "N", "Day thirty three. Forty three million dollars. You give away half. By breakfast, it's all back. So you decide to make the whole town rich."),
("c09", "c09_n2", "N", "Saturday. You rent a helicopter and drop twenty million dollars over Main Street. It falls like snow. People scream, and dance, and stuff it into their shirts. You've never felt so big. You don't know it yet, but every price tag in Pinewood is about to change."),
("c09", "c09_n3", "N", "On Monday, the TV store doubles its prices. The gas station doubles its prices. Then they do it again."),
("c09", "c09_n4", "N", "When everybody suddenly has more money, money is worth less. It really happened, in Germany, in nineteen twenty three. Prices doubled about every four days. People carried their pay home in wheelbarrows. Kids built towers out of cash, because cash was cheaper than toys."),
# c10 THE LIE — EMO: Grandma's quiet defeat, Lily's hope then disappointment, Owen's guilt. Bakery at dusk, empty shelves.
("c10", "c10_n1", "N", "Lily's grandma is eighty one. She didn't catch a single bill. She was at her oven, like every morning for fifty years. Now flour costs a fortune. Her bread costs forty dollars, and nobody buys it."),
("c10", "c10_n2", "N", "Lily sits on the step next to a full jug of lemonade. Nobody can afford that either."),
("c10", "c10_lily4", "LILY", "People say it's because of you. Is it?"),
("c10", "c10_owen4", "OWEN", "No."),
("c10", "c10_n3", "N", "It comes out fast. Too fast. She nods, and goes inside. You stand there holding your bike until the streetlights come on."),
# c11 THE FIGHT — EMO: anger, both boys shouting, Kai's eyes wet. Bike shop doorway.
("c11", "c11_n1", "N", "Day thirty five. Kai finally has two hundred and fifty dollars. At the bike shop, his bike now costs two thousand. He buys the bell. Just the bell."),
("c11", "c11_owen5", "OWEN", "I'll buy you ten bikes! Just take it!"),
("c11", "c11_kai2", "KAI", "I don't want ten bikes! I wanted my bike! The one I paid for!"),
("c11", "c11_n2", "N", "He's yelling. Kai never yells. He rings the bell once, right in your face, and walks home. The next day, he sits at a different table."),
# c12 THE VILLAIN — EMO: Owen cold and sure, then Grandma carrying her box, Lily's controlled fury. Bakery morning, new sign.
("c12", "c12_n1", "N", "So you fix it your way. You buy the bakery. You'll sell bread for one dollar, like before. You don't ask Lily's grandma. You just send a lawyer with a check."),
("c12", "c12_n2", "N", "The next morning, there's a new sign on the door. Penny Bread. And Lily's grandma is carrying her rolling pin out in a cardboard box."),
("c12", "c12_lily5", "LILY", "That was hers. Fifty years. You didn't even ask."),
("c12", "c12_n3", "N", "She doesn't cry in front of you. That's worse. So you hire two bodyguards. Now nobody can ask you anything."),
# c13 THE CRUEL LINE — EMO: Mom's tired love, Owen's outburst, instant shame; Rosie's stare. Grocery checkout, then parking lot.
("c13", "c13_n1", "N", "Day thirty seven. Six hundred and eighty seven million dollars. Bread costs a hundred. Mom works double shifts. At the checkout, she puts back the milk. Then the cereal. Then Rosie's cookies."),
("c13", "c13_n2", "N", "You hold out a stack of hundreds."),
("c13", "c13_mom4", "MOM", "I don't want your money. I want my son back."),
("c13", "c13_owen6", "OWEN", "You were the one who was always broke!"),
("c13", "c13_n3", "N", "You hear it as it comes out of your mouth. Mom doesn't say anything. She picks up the bags and walks to the car. Rosie looks at you like she's never seen you before."),
# c14 THE AVALANCHE — EMO: terror, frantic digging, relief. Warehouse dawn, wave of pennies, firemen.
("c14", "c14_n1", "N", "Day thirty eight. One point four billion dollars. At six in the morning, the pig erupts, and the warehouse door bursts open. A wave of pennies rolls into the street and swallows three parked cars."),
("c14", "c14_n2", "N", "Then you hear it. A small voice, from inside the pile. Rosie climbed up there to get her pink heart penny back. Now the pile is on top of her."),
("c14", "c14_n3", "N", "You dig with your bare hands. The firemen dig with shovels. Nine minutes. Then a pink sleeve. Then Rosie, coughing, her fist closed tight."),
("c14", "c14_rosie3", "ROSIE", "It's mine. I want it back."),
("c14", "c14_n4", "N", "Mom carries her home. She doesn't look at you once."),
# c15 ALONE — EMO: loneliness, Owen crying, then cold resolve. Night, top of the pile, one warm lamp.
("c15", "c15_n1", "N", "That night, you sit alone on top of a billion dollars. Your bodyguards quit. Your phone is quiet. In your pocket, there's a paper cup from day seven. You kept it."),
("c15", "c15_n2", "N", "You're the richest kid on Earth. And you cry, alone, on a pile of money nobody wants."),
("c15", "c15_n3", "N", "Then you do the math one more time. Tomorrow at six, the pennies won't fit. The walls will fall, and Main Street will be under forty feet of coins."),
# c16 CLIMAX — EMO: suspense, struggle, Kai's loyalty, silence of 11,000, release, family reunion.
("c16", "c16_n1", "N", "So you make one call. By five, the whole town is on Main Street. Four TV trucks. A news helicopter. On every screen, a clock counting down to six."),
("c16", "c16_anchor1", "ANCHOR", "Penny Boy says he has an announcement. Nobody knows what it is."),
("c16", "c16_n2", "N", "Neither do you. You're just guessing. The pig made all of this. Maybe the pig can take it back."),
("c16", "c16_n3", "N", "You climb the pile with a hammer. It moves under every step, like sand. Halfway up, it slides, and you start to go down with it. A hand grabs your hoodie. It's Kai. He isn't holding anything. He just doesn't let go."),
("c16", "c16_kai3", "KAI", "I've got you. Go."),
("c16", "c16_n4", "N", "Five fifty nine. You reach the top. Outside, eleven thousand people go quiet at once. Mom is at the door. Lily is next to her grandma. And Rosie holds up her penny. The only one the pig didn't make."),
("c16", "c16_n5", "N", "Ten seconds. You lift the hammer."),
("c16", "c16_owen7", "OWEN", "I don't want it."),
("c16", "c16_n6", "N", "The pig breaks. And two hundred and seventy five billion pennies start to disappear. The pile. The money on Main Street. The cash in Dex's pocket. Every coin the pig ever made."),
("c16", "c16_n7", "N", "The mountain sinks under you like sand in an hourglass. You and Kai slide all the way down to the concrete. For a second, nobody moves. Then Rosie runs in, and Mom is right behind her, and nobody is counting anything."),
# c17 AFTER — EMO: warm, bittersweet, humble; romance button; twist smile.
("c17", "c17_n1", "N", "Everything the pig paid for is gone too. The bakery goes back to Lily's grandma. And the pink letter is back on the fridge. But now, when Mom gets out the calculator, you sit next to her."),
("c17", "c17_n2", "N", "You go to the bakery with no lawyer and no check. Just you. You say sorry. Then you ask for a job. Every Saturday, you wash pans. Three dollars a day. She gives you the burnt cookies anyway."),
("c17", "c17_n3", "N", "Kai collects cans all spring. In May, he buys his bike. He rides it to your house and rings the bell. Twice."),
("c17", "c17_n4", "N", "On the first warm day, Lily opens her lemonade stand. You pay in pennies. Real ones. You earned every one."),
("c17", "c17_lily6", "LILY", "Fifty pennies. Bold."),
("c17", "c17_n5", "N", "This time, she doesn't count them."),
("c17", "c17_n6", "N", "That night, Rosie gets her own piggy bank, shaped like a cat. She drops in her pink heart penny."),
("c17", "c17_rosie4", "ROSIE", "For luck."),
("c17", "c17_n7", "N", "The next morning, there are two."),
("c17", "c17_n8", "N", "So would you want your money to double every day?"),
]
VOICES = {"N": dict(ref="narrator.wav", exag=.6), "OWEN": dict(ref="max.wav", exag=.65), "KAI": dict(ref="kai.wav", exag=.6),
          "ROSIE": dict(ref="lily.wav", exag=.7, fx="kid"), "MOM": dict(ref="mom.wav", exag=.6),
          "LILY": dict(ref="zia.wav", exag=.65), "DEX": dict(ref="brock.wav", exag=.65),
          "PRATT": dict(ref="mom.wav", exag=.55, fx="old"), "ANCHOR": dict(ref="news.wav", exag=.6)}

LINE_TEMPO = {}

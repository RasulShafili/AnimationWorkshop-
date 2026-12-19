"""What If You Trained 1,000 Years to Become the Dragon Warrior? — IFNation house format. Script v1, 2026-12-18.
Topic: owner idea 2026-12-18 (fantasy world to stand out from competitors) + evidence: Miko "Simulated 100 YEARS of
Training in 1 Day" 2.29M in 4 days (21.5x). Competitors train in rooms/bunkers; ours = a hidden cherry-blossom valley.
Target ~9:00 (~1,300 words). NARRATION: THIRD PERSON ("Ben"), narrator N.
HOOK (rule v2): mystery SEEN first (17-year-old with a beard to his knees catches every cereal flake with chopsticks,
calls his sister "Rita"), 3 questions + premise by ~0:20, ending promised (the gate opens one last time -> choose a side).
RULES OF THE WORLD (never explained): the old wooden gate behind the garden shed opens on three nights. One night here =
1,000 years there. In the valley Ben stays 17 in the face but his body grows strong and broad (owner 2026-12-18), hair keeps growing, and memories of home fade (names go first).
Cast: BEN (17, BLUE hoodie, hero), ROSIE (14 -> 15, sister, pink hoodie, puff buns), OMAR (17, best friend, green hoodie),
MAYA (17, teal hoodie, karate black belt, innocent crush), MOM, MASTER JUN (v2 2026-12-18 owner: a MAN — short, wise, calm, white eyebrows, small white beard, simple earth-tone robe, a
wooden walking staff, faded red string bracelet with one worn bead — ORIGINAL design, no franchise look),
LEO GRANT (16, karate champion, white gi; his family's dojo on Fifth Street), NEWS (anchor).
Heart object: red string bracelets — Ben's has bead R (from Rosie), Rosie's has bead B. Ben's snaps on the mountain (c06),
Rosie's B bead brings her name back (c07), Jun's faded one = his lost brother (c07), new one R + J (c08).
Mirror: c01 Ben catches every flake, says "Thanks, Rita." -> c08 every flake hits the floor, "Morning, Rosie."
Sets: kitchen, garden + gate + shed (snow, night), the valley (cherry trees, waterfall, lake, floating stone steps,
bamboo, mountain), school hallway + gym + track, downtown tower, TV studio karate mat, Ben's roof, Lantern Festival square,
Leo's dojo. Valley = the new big look of this film: pink + gold, always spring.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — 7:00 a.m., kitchen, snow outside. Ben walks in in the pale-pink valley student robe, broad strong body, with a white beard down to his knees, cherry petals falling
# out of it. Rosie drops the cereal box; Ben catches every flake in the air with chopsticks before it touches the table.
("c01", "c01_n0", "N", "Why does a seventeen-year-old have a beard down to his knees?"),
("c01", "c01_r1", "ROSIE", "Mom! Look at Ben!"),
("c01", "c01_m1", "MOM", "Sweetie... did you sleep at all?"),
("c01", "c01_b1", "BEN", "Yes. One thousand years."),
# Ben smiles at Rosie, warm, sure of himself
("c01", "c01_b2", "BEN", "Thanks, Rita."),
("c01", "c01_r2", "ROSIE", "It's... Rosie."),
("c01", "c01_n1", "N", "Why can't Ben remember his own sister's name?"),
# wide: the garden at night, the old wooden gate behind the shed, pink light, petals blowing out into the snow
("c01", "c01_n2", "N", "Here's the thing. Last night, Ben found a gate in his garden. One night on this side is one thousand years on the other."),
# flash-forward: TV, LIVE badge: a young champion in a white gi holding his wrist, Ben's photo in the corner
("c01", "c01_n3", "N", "Why is the country's best young fighter on the news, with a broken wrist and Ben's photo?"),
# flash-forward: a short old man under a cherry tree leaning on a wooden staff; on his wrist a faded red bracelet like Ben's
("c01", "c01_n4", "N", "Who is the little old man with a bracelet just like his?"),
# the gate, wide open, pink storm pouring out over a town full of lanterns
("c01", "c01_n5", "N", "By the end, the gate opens one last time. And Ben has to choose which side he stays on."),

# c02 THE NIGHT BEFORE — ordinary Ben (jokes), heart object, friend refuses
("c02", "c02_n1", "N", "The night before, Ben was the most normal seventeen-year-old in town. Maybe less."),
# school sports day: egg-and-spoon race, Ben last, the egg rolls past him
("c02", "c02_n2", "N", "He came last in every race. Even egg-and-spoon. The egg won."),
# kitchen: Ben red-faced with a pickle jar; Rosie takes it, opens it one-handed while texting
("c02", "c02_n3", "N", "He couldn't open a pickle jar. Rosie, fourteen, opened it for him. One hand. While texting."),
("c02", "c02_r1", "ROSIE", "You're welcome."),
# school hallway: Maya with a black-belt bag; Ben waves and walks straight into a locker
("c02", "c02_n4", "N", "At school, there's Maya. Black belt in karate. Ben says hi to her and walks straight into a locker."),
("c02", "c02_y1", "MAYA", "Are you okay?"),
("c02", "c02_b1", "BEN", "Locker's fine."),
("c02", "c02_o1", "OMAR", "Sorry. He's new at walking."),
# evening, birthday cake; Rosie ties a red string bracelet on his wrist, shows her matching one
("c02", "c02_n5", "N", "That evening is Ben's birthday. Rosie ties a red string bracelet on his wrist. One bead: R. Hers has one bead: B."),
("c02", "c02_r2", "ROSIE", "So you never forget me. Not that you could."),
("c02", "c02_n6", "N", "Ben promises he will never take it off."),
# midnight, bedroom window: the gate behind the shed glows pink, petals blow into the snow
("c02", "c02_n7", "N", "At midnight, he looks out the window. The old gate behind the shed, the one that never opens, is glowing pink."),
("c02", "c02_n8", "N", "It's December. And cherry petals are blowing out of it into the snow."),
# phone call, Omar in bed
("c02", "c02_o2", "OMAR", "A glowing gate? At midnight? Nope. That's how horror movies start."),
("c02", "c02_n9", "N", "So Ben goes alone. In pyjama pants and his blue hoodie."),

# c03 THE VALLEY — 1,000 years of training (time cuts by year)
("c03", "c03_n1", "N", "On the other side, it's spring. A valley full of cherry trees, a waterfall, and stone steps floating in the air."),
("c03", "c03_n2", "N", "On a rock sits a little old man with a wooden staff. He doesn't look surprised."),
("c03", "c03_h1", "JUN", "Finally. You're late. About three hundred years."),
("c03", "c03_n3", "N", "His name is Master Jun. He has one rule."),
("c03", "c03_h2", "JUN", "Train for strength. Never fight for pride."),
# dojo hut on the cliff: a wall with a hundred pale-pink student robes on pegs; Jun hands one to Ben
("c03", "c03_n3b", "N", "He hands him a pale pink student robe. A hundred more hang on the wall. Ben is the only student."),
("c03", "c03_n4", "N", "Year one. Ben can't climb the floating steps. He falls into the pond about four hundred times."),
("c03", "c03_n5", "N", "Year ten. He catches a falling petal between two fingers. Jun nods once. Best day of his life."),
# sparring on the lake shore: tiny Jun with the staff, Ben flying into the water again and again
("c03", "c03_n5b", "N", "Year twenty. Every morning, Master Jun spars with him. Jun is half his size. Ben loses every fight for eighty years."),
("c03", "c03_n6", "N", "Old stories say: plant a seed and jump over it every day. As it grows, so do you."),
("c03", "c03_n7", "N", "Ben plants bamboo. Some bamboo grows almost a metre in a day. By year fifty, he jumps over a forest."),
("c03", "c03_n8", "N", "Year two hundred. He runs across the lake and his socks stay dry."),
# Ben lifting a boulder on the mountain path; the robe stretched over broad shoulders; old blue hoodie on a branch, tiny now
("c03", "c03_n8b", "N", "Year three hundred. His old blue hoodie won't go past his elbows anymore. Good thing the robe stretches."),
# boulder carry up the floating steps, then two boulders
("c03", "c03_n8c", "N", "Year four hundred. He carries a boulder up the floating steps. Then a bigger one. Then two at once."),
("c03", "c03_n9", "N", "Year five hundred. He splits the waterfall with one hand. It stays split for a whole minute."),
# full-speed staff fight on the floating steps; Ben blocks; Jun smiles; Jun sweeps his legs, splash
("c03", "c03_n9b", "N", "Year seven hundred. For the first time, Ben blocks the staff. Jun smiles. Then he knocks Ben into the lake anyway."),
("c03", "c03_n10", "N", "Hair grows about fifteen centimetres a year. Every spring, Master Jun cuts it with one swing of his staff."),
("c03", "c03_n11", "N", "Year nine hundred. Ben tries to picture home. It's getting blurry. Only the bead on his wrist still says R."),
("c03", "c03_n12", "N", "Year one thousand. Jun forgets to cut his hair. Then he points his staff at the gate."),
# Jun ties a gold sash with a small embroidered dragon on Ben's robe (title = rank, NO dragon in the film)
("c03", "c03_h3", "JUN", "A thousand years. In this valley, that makes you a Dragon Warrior."),
("c03", "c03_h4", "JUN", "Your night is over. The gate opens three times. Two are left."),

# c04 BACK HOME — at first it's amazing -> then it gets bigger
("c04", "c04_n1", "N", "Ben steps into his garden. It's seven in the morning. On this side, he was gone for one night."),
("c04", "c04_n2", "N", "That's how he ends up at breakfast with a beard down to his knees."),
("c04", "c04_n3", "N", "Mom cuts his hair in the backyard. It fills four garbage bags. The neighbour's dog moves into one."),
("c04", "c04_n4", "N", "At first, it's amazing."),
("c04", "c04_n5", "N", "He opens the pickle jar. He wins the hundred metres before the starter's gun stops echoing."),
("c04", "c04_n6", "N", "In gym, twenty dodgeballs fly at him. He catches all twenty. Then he hands them back. Politely."),
("c04", "c04_y1", "MAYA", "Okay. Who trained you?"),
("c04", "c04_b1", "BEN", "An old man with a stick."),
("c04", "c04_n7", "N", "Maya raises an eyebrow. Ben doesn't walk into a single locker all day."),
("c04", "c04_n8", "N", "Then it gets bigger."),
# Main Street: a runaway delivery truck rolls downhill; Ben stops it with one palm, the asphalt cracks under his feet
("c04", "c04_n8b", "N", "On Main Street, a delivery truck loses its brakes. Ben stops it with one hand. The asphalt cracks. His hoodie doesn't."),
("c04", "c04_n9", "N", "Downtown, a window cleaner slips off the twentieth floor. Ben runs up the side of the building and catches him."),
("c04", "c04_n10", "N", "Someone films it. By dinner, it has thirty million views. On his back, people see a little gold dragon. The internet calls him the Dragon Warrior."),
("c04", "c04_tv", "NEWS", "Who is the Dragon Warrior? Tonight, the national champion wants to find out. Live."),

# c05 THE TURN — he fights for pride; a stranger pays
("c05", "c05_n1", "N", "Leo Grant is sixteen. National karate champion. Seven years without a loss."),
("c05", "c05_n2", "N", "His family's little dojo on Fifth Street is everything they own. Tonight, he fights the Dragon Warrior on live TV."),
("c05", "c05_n3", "N", "In Ben's head, Jun's rule whispers. Never fight for pride. Then thirty thousand people start chanting his name."),
("c05", "c05_n4", "N", "Ben steps onto the mat. Leo bows. Ben bows faster. The bell rings."),
("c05", "c05_n5", "N", "Ben only means to block. But a thousand years is a lot of speed. Leo hits the mat, and his wrist bends the wrong way."),
("c05", "c05_n6", "N", "The crowd goes silent. Leo doesn't cry. He just looks at Ben, like he doesn't understand."),
("c05", "c05_tv", "NEWS", "The champion is out of the world championship. His family dojo may have to close."),
("c05", "c05_y1", "MAYA", "Ben. Did you mean to do that?"),
("c05", "c05_b1", "BEN", "He slipped."),
("c05", "c05_n7", "N", "It's the first lie Ben has told in a thousand years. It comes out very easily."),

# c06 COST — wave 1 friend (second trip, forgets Omar), wave 2 family (Rosie's birthday, bracelet gone)
("c06", "c06_n1", "N", "Half the country loves the Dragon Warrior. The other half wants a rematch. Ben stops reading at a million comments."),
("c06", "c06_o1", "OMAR", "Dude. Go see Leo. Say sorry."),
("c06", "c06_b1", "BEN", "I'm not wrong."),
("c06", "c06_n2", "N", "Ben wants to be untouchable. So on the second night, when the gate glows, he goes back."),
("c06", "c06_n3", "N", "Master Jun won't teach a student who fought for pride. He doesn't even look up from his tea."),
("c06", "c06_n4", "N", "So he trains alone on the mountain. Another thousand years. Nobody cuts his hair. Nobody says his name."),
# mountain montage: punches through a frozen waterfall, runs up the peak with a boulder, fights the storm wind on the cliff edge
("c06", "c06_n4b", "N", "He punches through frozen waterfalls. He runs up the peak with a boulder on his back. He fights the storm itself."),
("c06", "c06_n5", "N", "Next morning, Omar is waiting by the gate with two hot chocolates. Ben walks right past him."),
("c06", "c06_o2", "OMAR", "Ben? It's me."),
("c06", "c06_b2", "BEN", "Sorry. Have we met?"),
("c06", "c06_n6", "N", "Omar puts both cups down in the snow and walks home."),
("c06", "c06_n7", "N", "That Saturday is Rosie's fifteenth birthday. She bakes the cake herself. Two candles: a one and a five."),
("c06", "c06_n8", "N", "Ben is on the roof, practising. He doesn't come down. He can't remember why he should."),
("c06", "c06_n9", "N", "Rosie climbs up with a slice of cake. She looks at his wrist. The red bracelet is gone. It snapped somewhere on the mountain."),
("c06", "c06_r1", "ROSIE", "You came back as somebody else."),
("c06", "c06_n10", "N", "She leaves the cake on the roof. By morning, it's frozen solid."),

# c07 LOW POINT (Lantern Festival night, alone) -> CLIMAX (the gate pulls the Lantern Festival, live TV, 30,000 people)
("c07", "c07_n1", "N", "Festival night. The whole town is at the Lantern Festival. Thirty thousand people, live on TV."),
("c07", "c07_n2", "N", "Nobody invited Ben. He stands alone in the garden, in front of the gate. Third night. The last one."),
("c07", "c07_n3", "N", "Here, everyone feels like a stranger. Over there, at least the trees know him. He decides to go through, and stay."),
("c07", "c07_n4", "N", "At midnight, the gate opens wider than ever. And this time, it doesn't just open. It pulls."),
("c07", "c07_n5", "N", "The snow, the fence, the shed, all sliding toward the pink light. Across town, thirty thousand lanterns tilt toward Ben's garden."),
("c07", "c07_tv", "NEWS", "Something is pulling the festival north! Everybody, hold on to something!"),
("c07", "c07_n6", "N", "On the little TV in the shed, Ben sees a girl in a pink hoodie sliding across the square. She grabs a lamp post."),
("c07", "c07_n7", "N", "He doesn't remember her name. But his feet are already running."),
("c07", "c07_n8", "N", "He runs over the lanterns, stops a rolling food cart, pulls a grandpa off the ice, and reaches the lamp post."),
("c07", "c07_n9", "N", "The girl grabs his hand. On her wrist is a red bracelet. One bead: B."),
("c07", "c07_b1", "BEN", "Rosie."),
("c07", "c07_n10", "N", "Two thousand years. And her name comes back in one second."),
("c07", "c07_r1", "ROSIE", "Took you long enough."),
("c07", "c07_n11", "N", "He carries her back to the garden. Master Jun is standing in the gate, on the other side."),
("c07", "c07_h1", "JUN", "It only closes one way. You give back every year you took."),
("c07", "c07_n12", "N", "Then Ben sees his wrist. A faded red bracelet. One bead, worn so smooth the letter is gone."),
("c07", "c07_h2", "JUN", "I had a little brother. I came through this gate long ago. I forgot his name in year six hundred."),
("c07", "c07_h3", "JUN", "That's why I waited for you. So somebody goes home."),
("c07", "c07_n13", "N", "The pull gets stronger. Lanterns rush past them into the valley."),
("c07", "c07_b2", "BEN", "Take them back. All."),
("c07", "c07_n14", "N", "Two thousand years pour out of him like petals. Now he's just Ben. Slow, normal Ben. And the gate is too heavy."),
("c07", "c07_n15", "N", "Then two more pairs of hands grab it. Pink sleeves, and green ones. Omar ran all the way from the festival."),
("c07", "c07_o1", "OMAR", "Hi. I'm Omar. We've met."),
("c07", "c07_n16", "N", "Jun smiles for the first time in a thousand years. Three kids push. The gate closes."),
("c07", "c07_n17", "N", "And on live TV, thirty thousand lanterns float back up into the sky."),

# c08 NOW — resolution montage + mirror
("c08", "c08_n1", "N", "Now, the old gate is just a gate. Ben checks it every night. It never glows."),
("c08", "c08_n2", "N", "Now, Ben comes last in every race again. The egg still wins."),
("c08", "c08_n3", "N", "Now, he tells the truth about the fight, on camera. Every Saturday, he mops the floors at Leo's dojo."),
("c08", "c08_n4", "N", "Leo's wrist heals. In spring, he wins the world championship. Then he teaches Ben karate. The slow way."),
("c08", "c08_n6", "N", "Rosie ties a new bracelet on his wrist. Two beads now: R, and J. For Master Jun."),
("c08", "c08_n7", "N", "And at breakfast, Rosie drops the cereal. Ben tries to catch it. Every single flake hits the floor."),
("c08", "c08_b1", "BEN", "Morning, Rosie."),
("c08", "c08_r1", "ROSIE", "Morning, Ben."),
("c08", "c08_n8", "N", "So would you want to train for a thousand years to become the Dragon Warrior?"),
]

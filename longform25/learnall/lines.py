"""What If You Could Copy Any Power? — IFNation house format. Script v3 (POWERS), Claude 2026-12-19.
(v1 = lines_v1.py, v2 piano = lines_piano.py — owner rejected: "FANTASTIC things, SUPERPOWERS and FORMS".)
NARRATION: THIRD PERSON ("Ben"), narrator N. Target ~1,400 words (~9:45).
HOOK (rule v2): SEEN first — Ben with two wings of white-gold light, sitting on the school roof edge, eating cereal;
a stack of glowing power bars over his head, the last one grey and empty. Questions: Q1 why on the roof with wings
(answered c03 flight), Q2 why one bar always empty (c07 DAD 1 %), Q3 who was on the bus (c07 Rosie), Q4 why won't he
answer his dad (c06). Promise: "the whole city will watch Ben lose every power he has."
RULES OF THE WORLD (never explained): Ben sees or touches a power once; four seconds later it is his. A glowing bar fills
over his head (label + %, soft chime) and his body changes. Bars stack like a halo; counter 1 -> 9. ONE bar is always
grey and empty, no label. It cannot be copied. At the climax it gets its name, DAD, and reaches 1 %; at the end 3 %.
POWERS (fixed, = la_cast forms / la_fx): SPEED (cheetah on TV, gold legs + afterimages), WINGS (pigeons, wings of light),
WALL (gecko, green palms), SPARK (lightning, blue aura), GILLS (goldfish, neck gills + orange fins), STONE (statue),
INVISIBLE (chameleon), FIRE (dragon firework), GIANT (elephant, 3x), FINAL FORM (all) -> OVERLOAD, bars shatter.
Cast: BEN (17, BLUE hoodie, scared of heights), ROSIE (14, sister, pink hoodie, puff buns), OMAR (17, best friend, green
hoodie, soccer ball, refuses the power once), MAYA (17, teal hoodie, camera on lanyard — a FRIEND, no romance), MOM,
DAD (tow-truck driver in the city since the divorce, brown jacket, reading glasses on his head), KYLE (senior bully,
grey letterman jacket, no lines), NEWS (male anchor), MR. PATEL (fruit stand, no lines), bus driver, crowds, news drone.
HEART OBJECT: the half-built red kite Ben and Dad started the week Dad moved out. Dad wrote on the paper:
"WE FINISH IT TOGETHER." Plant c02 (garage) -> c06 Ben's fire burns one wing of it, he lies -> c07 the kite string /
Dad's tow cable -> c08 rebuilt together, flying over the roof in the mirror shot.
MIRROR: c01 roof, wings of light, cereal, ALONE, bars full -> c08 same roof, same angle, no wings, cereal, Dad beside
him, the red kite in the sky, one bar: DAD 3 %.
Sets: Ben's house (kitchen, garage with the kite, roof), school (front + bus stop, classroom with gecko tank, roof),
park with pigeons + playground, main street + Mr. Patel's fruit stand + traffic lights, river + bridge, stadium (Omar's
match), festival square with fireworks, city zoo, news studio, Dad's tow truck.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK 0:00-0:32 — sec 1: school roof edge, sunrise. Ben sits with two huge wings of light, eating cereal from a bowl.
# Over his head: nine glowing bars; the last one grey and empty. Below, students film with phones. Rosie at the bus stop.
("c01", "c01_r1", "ROSIE", "My brother is scared of ladders."),
("c01", "c01_n1", "N", "So why is Ben eating breakfast on the school roof, with wings?"),
# CLOSE on the halo: SPEED, WINGS, SPARK, STONE... and at the end ONE grey bar, empty, no label
("c01", "c01_n2", "N", "Why is one bar over his head always empty?"),
# flash-forward: night storm, a yellow school bus hanging over a broken bridge rail, a small pink sleeve at the window
("c01", "c01_n3", "N", "Who was on the bus that almost fell into the river?"),
# Ben swallows, the wings flare; he drops off the roof and glides over the crowd; phones follow him
("c01", "c01_n4", "N", "Here's the thing. Ben can copy any power. He sees it once, or touches it, and four seconds later it's his."),
# flash-forward: Ben's phone buzzing on a bed: DAD CALLING. His thumb slides to DECLINE
("c01", "c01_n5", "N", "And why won't he answer his dad?"),
# world of screens: news LIVE banner, a counter of viewers; the bars over Ben's head CRACK one by one
("c01", "c01_n6", "N", "By the end, the whole city will watch Ben lose every power he has. Live."),

# c02 TWO WEEKS EARLIER — normal Ben, the kite, the first power 0:32-1:45
# kitchen, morning: Ben trips over the dog's bowl; cereal flies; Rosie catches the bowl without looking up from her phone
("c02", "c02_n1", "N", "Two weeks earlier. Ben is seventeen, and the most average boy in his town."),
("c02", "c02_n2", "N", "He is scared of ladders. He is scared of the top bunk."),
("c02", "c02_r1", "ROSIE", "He sleeps on the bottom bunk. Alone."),
("c02", "c02_n3", "N", "There is no top bunk."),
# garage: on a shelf, a half-built red kite, one wing paper only; on the paper, Dad's handwriting
("c02", "c02_n4", "N", "In the garage hangs half a red kite. Ben and Dad started it the week Dad moved out."),
("c02", "c02_n5", "N", "On the paper, Dad wrote four words: We finish it together. They never did."),
# kitchen: Mom's phone face-up: DAD CALLING; Ben walks past with his cereal
("c02", "c02_m1", "MOM", "It's your dad again."),
("c02", "c02_b1", "BEN", "I'm busy."),
("c02", "c02_n6", "N", "He is busy. Busy eating cereal very slowly."),
("c02", "c02_n6b", "N", "Dad drives a tow truck in the city now. He calls every Sunday. Ben has not picked up in two years."),
# living room TV: nature show, a cheetah sprinting; Ben stares; CHIME — bar SPEED 0 -> 100 %, his legs glow gold
("c02", "c02_n7", "N", "On TV, a cheetah runs. Zero to almost a hundred kilometres an hour in about three seconds."),
("c02", "c02_n8", "N", "Ben watches it once. Something chimes. A glowing bar fills over his head, and his legs start to burn gold."),
# bus stop: the school bus pulls away without him; Ben blinks — gold streak — he is standing at the school gate,
# the bus arrives after him; his cereal spoon still in his mouth; Rosie's buns blown flat
("c02", "c02_n9", "N", "He misses the bus. He gets to school before it anyway."),
("c02", "c02_r2", "ROSIE", "Who are you?"),
("c02", "c02_b2", "BEN", "Still me. Faster."),
# school field: Omar juggling a soccer ball, misses, it bonks his head
("c02", "c02_n10", "N", "He tells only Omar, his best friend since kindergarten."),
("c02", "c02_b3", "BEN", "Touch my hand. Try it."),
("c02", "c02_o1", "OMAR", "Nah. I like being bad at stuff. It's funny."),
("c02", "c02_n11", "N", "Omar kicks the ball. It hits his own face."),
("c02", "c02_o2", "OMAR", "See? Comedy."),

# c03 AT FIRST, IT'S AMAZING — wings, wall, the playground catch 1:45-3:05
# park: a flock of pigeons bursts up; Ben looks; CHIME — WINGS; two huge wings of light unfold from his back
("c03", "c03_n1", "N", "At first, it's amazing. In the park, a flock of pigeons takes off. Ben looks up."),
("c03", "c03_n2", "N", "Chime. Two wings of light open behind him. The boy scared of ladders is now scared of the sky."),
# Ben flaps, wobbles, lands in the pond; ducks stare; second try: a clean take-off, glide over the trees
("c03", "c03_n3", "N", "His first flight lasts one second. It ends in the duck pond."),
("c03", "c03_n4", "N", "His second flight lasts all afternoon."),
# classroom: a gecko in a glass tank walks up the glass; Ben touches the glass; CHIME — WALL; his palms glow green
("c03", "c03_n5", "N", "In biology, a gecko walks up the glass. Its feet have millions of tiny hairs. They grab almost anything."),
("c03", "c03_n6", "N", "Ben touches the tank. Chime. Now his hands grab almost anything too."),
# hallway: Ben walks up the wall and across the ceiling to his locker; Maya (teal hoodie, camera) films, mouth open
("c03", "c03_n7", "N", "He walks to his locker on the ceiling. Maya films the whole thing."),
("c03", "c03_y1", "MAYA", "That's going online. Sorry."),
# playground, afternoon: a little boy slips off the top of the tall climbing frame; Ben a gold streak, wings open,
# he catches him in a clean cradle a metre above the sand; the mom runs in; people film
("c03", "c03_n8", "N", "Then a little boy slips off the top of the climbing frame."),
("c03", "c03_n9", "N", "Speed. Wings. Ben catches him one metre above the sand."),
# Ben races the 8 o'clock train along the track, gold streak, waves at the driver through the window; driver waves back, then faints
("c03", "c03_n9b", "N", "For fun, he races the eight o'clock train to the city. He waves at the driver. The driver waves back. Then faints."),
# phone screens: Maya's video, views 12K -> 900K -> 4M; title "COPY KID"
("c03", "c03_n10", "N", "Maya's video gets four million views by dinner. The internet gives Ben a name. Copy Kid."),
# Kyle (grey letterman jacket) watches the video in the hallway, jaw tight; he crushes a can
("c03", "c03_n11", "N", "Not everybody likes Copy Kid. Kyle, a senior who used to be the most famous boy in school, hates him already."),
("c03", "c03_n12", "N", "Then it gets bigger."),

# c04 BIGGER — the storm, the spark, the blackout = TURN 3:05-4:15
# school roof, dark clouds; Kyle and his friends at the roof door, phones up, daring; lightning flickers
("c04", "c04_n1", "N", "A storm rolls over the town. Kyle and his friends find Ben on the roof, phones up."),
("c04", "c04_n2", "N", "They don't say anything. They just point at the sky. A dare."),
("c04", "c04_b1", "BEN", "Easy."),
# lightning strikes the roof antenna right next to Ben; he looks straight at it; CHIME — SPARK; blue aura, crackling fists
("c04", "c04_n3", "N", "Lightning hits the antenna next to him. It is about five times hotter than the surface of the Sun."),
("c04", "c04_n4", "N", "Ben looks right at it. Chime. Blue sparks crawl up his arms. Kyle drops his phone."),
("c04", "c04_n4b", "N", "Kyle's friends stop filming. For once, nobody laughs."),
# Ben raises a fist and laughs; the spark jumps from his fist into the power lines; the lines glow; a transformer pops
("c04", "c04_n5", "N", "He lifts one fist to show off. The spark jumps into the power lines."),
# wide: the whole town goes dark block by block; traffic lights die on main street
("c04", "c04_n6", "N", "And the whole town goes dark."),
# main street: traffic lights black; a delivery van brakes too late, slides into Mr. Patel's fruit stand;
# oranges roll everywhere; Mr. Patel (fine) stands in the middle of the mess holding one apple
("c04", "c04_n7", "N", "On Main Street, the traffic lights die. A delivery van slides straight into Mr. Patel's fruit stand."),
("c04", "c04_n8", "N", "Nobody is hurt. But forty years of fruit stand are now on the road. Mr. Patel holds the last apple."),
# Ben on the roof, aura flickering out; he looks at his hands
("c04", "c04_n9", "N", "Ben did not touch that van. It still feels like he did."),
# TV news, LIVE badge, lower third "COPY KID: HERO OR HAZARD?"; drone footage of the dark town
("c04", "c04_nw1", "NEWS", "Copy Kid. Hero, or hazard?"),

# c05 COST WAVE 1 — friend; gills, stone, invisible 4:15-5:45
# river: a dog in the current; Ben in a goldfish bowl reflection — he touched Rosie's goldfish bowl that morning;
# GILLS: neck slits, orange fins; he dives, swims under the water and carries the dog out; crowd cheers
("c05", "c05_n1", "N", "So Ben decides to be only a hero. Rosie's goldfish gives him gills. He pulls a dog out of the river."),
# construction site: a steel beam swings off a crane toward a crowd; Ben had touched the stone lion at city hall;
# STONE: grey stone skin; the beam hits his back and breaks in half; dust; he stands
("c05", "c05_n2", "N", "A stone lion at city hall gives him stone skin. A steel beam falls on him and breaks."),
("c05", "c05_n3", "N", "Every day, a new power. Every night, the news. Every hour, his phone."),
# stadium: Omar's tryout match; empty seat in the stands with a sign OMAR'S #1 FAN that Ben made; Omar looks up at it
("c05", "c05_n4", "N", "Saturday is Omar's tryout. Ben promised he would sit in the front row."),
# TV studio, at the same hour: Ben in a talk-show chair, lights, applause sign; he checks the clock and stays
("c05", "c05_n5", "N", "Ben is on TV instead. He checks the clock. He stays."),
# stadium: Omar misses the goal; on the big screen, the TV show with Ben's face; Omar sees it
("c05", "c05_n6", "N", "Omar misses his shot. On the big screen above the field, Copy Kid is waving."),
# park, evening: Omar on a bench; Ben lands next to him, wings folding; Omar doesn't look up
("c05", "c05_o1", "OMAR", "You can copy anything. Except a promise."),
("c05", "c05_b1", "BEN", "I said sorry."),
("c05", "c05_o2", "OMAR", "Copy that, then."),
# pet shop window: a chameleon fades into a leaf; Ben touches the glass; CHIME — INVISIBLE; he shimmers away
("c05", "c05_n7", "N", "In a pet shop window, a chameleon melts into a leaf. Ben touches the glass."),
("c05", "c05_n8", "N", "And for the first time, Ben copies a power just to hide."),

# c06 COST WAVE 2 — family; fire burns the kite; giant; LOW POINT 5:45-7:05
# Ben's house: Ben invisible, eating cereal; the spoon floats; Mom talks to an empty chair
("c06", "c06_n1", "N", "Now Ben goes invisible at home, too. Mom talks to a floating spoon."),
("c06", "c06_m1", "MOM", "I know you're there. Your cereal is loud."),
# festival square at night: a dragon-shaped firework bursts; CHIME — FIRE; Ben breathes a fire cone; crowd roars
("c06", "c06_n2", "N", "At the town festival, a dragon firework explodes over the square. Chime. Ben breathes fire."),
# garage, next day: Ben shows Rosie the fire, a small flame — it catches the red kite; one wing burns
("c06", "c06_n3", "N", "The next day, he shows Rosie in the garage. Just a small one."),
("c06", "c06_n4", "N", "The flame touches the red kite. One wing burns before he can blink."),
# Rosie holds the half-burnt paper; the words WE FINISH IT TOGETHER, the edge black
("c06", "c06_r1", "ROSIE", "Dad made that with you."),
("c06", "c06_b1", "BEN", "It was just old paper."),
("c06", "c06_n5", "N", "It is the first time Ben lies to his sister. She can tell."),
# zoo: Ben touches an elephant's trunk; CHIME — GIANT; he grows three times taller; news drone circles
("c06", "c06_n6", "N", "So he goes bigger. At the zoo, an elephant touches his hand. Ben grows three times taller."),
("c06", "c06_n7", "N", "An elephant's trunk can lift a grown man. Ben lifts a stuck truck out of a ditch with one hand."),
# crowd chants COPY KID; Ben scans the faces — Rosie is not there
("c06", "c06_n7b", "N", "The crowd chants his name. Ben looks for Rosie in the crowd. She isn't there."),
# night, Ben's room: his phone buzzes on the bed, DAD CALLING; he slides DECLINE; eleven missed calls
("c06", "c06_n8", "N", "That night, Dad calls again. Eleven times this month. Ben slides to decline."),
("c06", "c06_n9", "N", "He knows why. If he answers, Dad will ask about the kite."),
# LOW POINT = the HOOK shot from c01 (same angle, sunrise): school roof edge, wings of light, cereal bowl; phones filming below
("c06", "c06_n10", "N", "So every morning now, Ben eats breakfast on the school roof, wings out. Up here, nobody can ask him anything."),
("c06", "c06_n10c", "N", "Nine powers over his head. Nobody to show them to."),
# below the roof, a shop-window TV still shows the news banner HERO OR HAZARD?
("c06", "c06_n10b", "N", "On a TV in a shop window below, the news is still asking the same question. Hero, or hazard?"),
("c06", "c06_n11", "N", "And one grey bar, still empty. He has touched everything. Nothing fills it."),

# c07 CLIMAX — the storm, the bus, the overload, no powers 7:05-8:55
# morning, black storm; news LIVE: river bridge, rain sheets; viewer counter 300K
("c07", "c07_nw1", "NEWS", "Breaking. A school bus has skidded on the river bridge."),
# bridge: the yellow bus nose-out over the broken rail, back wheels on the road, tipping; kids at the windows
("c07", "c07_n1", "N", "The bus hangs over the broken rail, half in the air. In the third window is a pink sleeve."),
("c07", "c07_n2", "N", "Rosie."),
# Ben at home, cereal bowl falls; gold streak out the door
("c07", "c07_b1", "BEN", "Rosie!"),
# TRANSFORM: Ben in the rain on the bridge, every bar lights at once — FINAL FORM: wings, blue aura, stone arms, gold legs
("c07", "c07_n3", "N", "Ben uses everything at once. Speed. Wings. Spark. Stone. Giant. Every bar burns."),
# Ben grabs the bus's back bumper, palms ON it, wings beating; the bus stops tipping; the counter 2.1 MILLION
("c07", "c07_n4", "N", "He grabs the back of the bus and holds it. Two million people are watching live."),
# CLOSE: the bars over his head CRACK, one by one; the light flickers; the form shakes
("c07", "c07_n5", "N", "Then the bars start to crack. Nine powers, all at once, is too much for one boy."),
# OVERLOAD: the bars shatter like glass; wings vanish; Ben is just a boy in a blue hoodie holding a bus he can't hold
("c07", "c07_n6", "N", "They shatter. Every power. Gone. The bus slides another metre."),
# Ben on his knees on the wet road; the bus groans; his phone in his hand, rain on it; DAD (11 missed)
("c07", "c07_n7", "N", "No speed. No wings. And he is still scared of heights."),
("c07", "c07_n8", "N", "He can't copy his way out of this. So he does the one thing he has not done in two years."),
("c07", "c07_b2", "BEN", "Dad. I need you."),
# Dad on the phone, in his tow truck, ALREADY on the bridge road behind the traffic — he'd been calling to say he's coming
("c07", "c07_d1", "DAD", "I'm on the bridge. I was coming to see you."),
# the tow truck pushes through traffic, orange lights; Dad jumps out, pulls the winch cable; hands it to Ben
("c07", "c07_n9", "N", "Dad's tow truck comes through the rain. He pulls out the cable and puts the hook in Ben's hands."),
("c07", "c07_d2", "DAD", "Together. Like the kite."),
# Ben climbs onto the tipping bus, NO powers, shaking, along the roof; he can't reach the tow eye at the front;
# Rosie leans out of the window, takes the hook from him and clips it onto the frame
("c07", "c07_n10", "N", "Ben climbs onto the bus. No wings. His legs shake the whole way. He can't reach the frame."),
# the cable is too short; Ben runs along the wet rail, river roaring below; hands grab the cable behind him: Kyle, Omar, Maya (filming one-handed)
("c07", "c07_n10b", "N", "The cable is too short. Someone behind him grabs it and pushes. Kyle. Then Omar. Then Maya, filming one-handed."),
("c07", "c07_n11", "N", "So Rosie leans out of the window and clips the hook on herself."),
("c07", "c07_r1", "ROSIE", "Got it! Pull!"),
# Dad pulls the winch lever; the cable tightens; the bus rolls back onto the road; kids cheer; Ben falls into Dad's hug
("c07", "c07_n12", "N", "The winch groans. The bus rolls back onto the bridge, slowly. Everybody gets off. Everybody."),
# CLOSE: over Ben's head, ONE bar glows back — the grey one; a label writes itself: DAD; it fills to 1 % with a slow chime
("c07", "c07_n13", "N", "Over Ben's head, one bar comes back. The grey one. It finally has a name. Dad. One percent."),
("c07", "c07_n14", "N", "It is the only power he could never copy. You can only build it, a little at a time."),

# c08 RESOLUTION + MIRROR 8:55-9:45
# main street: a new fruit stand, Ben and Omar painting the sign PATEL'S; Mr. Patel throws them oranges
("c08", "c08_n1", "N", "Now, his powers come back slowly. One a week. Ben uses the first one to rebuild Mr. Patel's stand."),
# stadium: Omar scores in the second tryout; Ben in the front row holding the OMAR'S #1 FAN sign, normal, no powers
("c08", "c08_n2", "N", "He is in the front row for Omar's second tryout. Omar scores. With his foot, this time."),
("c08", "c08_o1", "OMAR", "Still funny. Slightly less bad."),
# phone: Maya's new video, 9 views — Ben and Dad losing the kite in a tree, laughing
("c08", "c08_n2b", "N", "Maya's newest video has nine views. It's Ben and Dad losing the kite in a tree. It's her favourite."),
# garage, Sunday: Ben and Dad at the workbench, new red paper, gluing the burnt wing; Rosie holding the string
("c08", "c08_n3", "N", "Every Sunday, Ben answers on the first ring. He and Dad rebuild the kite. The slow way."),
# MIRROR: same angle as shot 1 — school roof, sunrise; Ben, NO wings, eating cereal; Dad next to him with a coffee;
# the red kite flies high above; Rosie, Omar and Maya wave from below; one bar over Ben's head: DAD 3 %
("c08", "c08_n4", "N", "And on a sunny morning, Ben eats breakfast on the school roof again. No wings. Dad climbed the ladder too."),
("c08", "c08_d1", "DAD", "Still scared of heights?"),
("c08", "c08_b1", "BEN", "Terrified. Stay."),
("c08", "c08_n5", "N", "Above them, the red kite flies. Over Ben's head, the bar says three percent."),
("c08", "c08_n6", "N", "So if you could copy any power, which one would you still build the slow way?"),
]

"""What If You Could Learn Anything Instantly? — IFNation house format. Script v2, 2026-12-19 (v1 = lines_v1.py; v2 = more skill ACTION beats, Maya only a friend).
Topic: research/topics_next.md §3 (Jeremy Bearimy 883k 15.8x; Miko "Simulated 100 YEARS of Training in 1 Day" 2.29M).
Our angle: in-world glowing SKILL BARS over Ben's head (like the stats/aura winners), the cost of skipping the struggle,
and an estranged dad. Target ~8:00-8:30 (~1,300 words).
NARRATION: THIRD PERSON ("Ben"), narrator N.
HOOK RULES (owner 2026-12-16): mystery SEEN first (Ben, who failed piano last week, plays a perfect concerto blindfolded;
a bar over his head fills "PIANO 100%"), ~4 spoken questions, premise by 0:20, ending promised ("two billion people
will watch Ben play the one song he can't learn"). Questions answered late: Q4 crying girl (c04, ~42 %), Q2 boy who
couldn't swim (c05, ~50 %), Q3 Dad's calls (c06, ~66 %), Q1 empty bar (c06, ~70 %), promise (c07, ~84 %). See NOTES.md.
RULES OF THE WORLD (never explained): if Ben touches a skill (a book, a tool, a hand) or watches it once, it is his in
about four seconds. Each skill appears as a glowing bar over his head that fills 0 -> 100 % with a soft chime. Bars stack
like a halo; a small counter shows the total (1 -> 12 -> 50 -> 200 -> 900). ONE bar is always grey and empty, with no
label. It only fills slowly, by practice: at the climax it gets its label (DAD) and reaches 1 %; in the mirror 3 %.
Cast: BEN (17, BLUE hoodie, hero), ROSIE (14, sister, pink hoodie, puff buns), OMAR (17, best friend, green hoodie,
soccer ball), MAYA (17, teal hoodie, camera on lanyard, learning guitar — a FRIEND, no romance), MOM, DAD (lives in the city
since the divorce, brown jacket, reading glasses on his head), MRS. KIM (piano teacher, big glasses), LILY (13, city piano
champion, red bow), COACH, HOST (TV quiz host, silver suit), NEWS (anchor voice), KYLE (senior bully,
grey letterman jacket, no lines), small FRESHMAN boy (gym rope), news DRONE.
ACTION BEATS (owner 2026-12-19: more skill showcase): c02 parkour after the cat, c03 karate catch of Kyle's kick,
c03 gym catch of the falling freshman, c03 cube behind the back + seven balls, c05 crashing news drone landed on his palm.
Heart object: Dad's unfinished song — one handwritten sheet on the piano, "FOR BEN — PART 2 WHEN YOU'RE READY"
(c02 plant; c04 Ben's touch gives no bar; c06 Rosie finds it in the bin; c07 played on world TV; c08 framed, PART 3 begun).
Mirror: c01 blindfolded perfect concerto, bar "PIANO 100%", nobody claps at first -> c08 no blindfold, wrong notes at
Dad's flat, bar "DAD 3%", everybody claps.
Sets: living room with Dad's old upright piano, kitchen, school (classroom, gym/field, music room, hallway), city concert
hall, river pier + lifeguard sign, TV studio "PLANET GENIUS", Dad's small city flat, park path (bike). Effects: skill bars,
chimes, counters, phone screens, camera flashes.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK 0:00-0:35 — sec 1: school recital hall. Ben at a grand piano, BLINDFOLDED, hands flying, perfect concerto.
# Over his head a glowing red bar fills with a chime: "PIANO 100%". Front row: Mrs. Kim's glasses slide off her nose.
("c01", "c01_r1", "ROSIE", "He failed piano. Last week."),
("c01", "c01_k1", "MRS. KIM", "He can't even find middle C."),
("c01", "c01_n1", "N", "So how is Ben playing the hardest piece in the building, blindfolded?"),
# CLOSE on the halo: dozens of glowing bars over Ben's head; at the end, ONE grey bar, empty, no label
("c01", "c01_n2", "N", "Why is one bar always empty?"),
# flash-forward: a river at dusk, a red lifeguard ring floating, small bubbles
("c01", "c01_n3", "N", "What happened to the boy who couldn't swim?"),
# Ben pulls off the blindfold; the hall is silent; then thunder applause; he looks at the empty third-row seat
("c01", "c01_n4", "N", "Here's the thing. Ben can learn anything instantly. He touches it, or watches it once, and the skill is his."),
# flash-forward: Ben's phone buzzing on a desk: DAD CALLING. His thumb slides to DECLINE
("c01", "c01_n5", "N", "Why won't he answer his dad?"),
# flash-forward: a city hallway, a girl in a red bow crying, a trophy at her feet
("c01", "c01_n6", "N", "And who is the girl crying next to a trophy that should be hers?"),
# world map lighting up with screens; a TV studio stage; one old upright piano under a spotlight
("c01", "c01_n7", "N", "By the end, two billion people will watch Ben play. The one song he can't learn."),

# c02 TWO WEEKS EARLIER — the house, the failed lesson, the first bar 0:35-1:45
# living room: Dad's old upright piano, dusty; Ben plonks, Mrs. Kim winces; a cat leaves the room
("c02", "c02_n1", "N", "Two weeks earlier. Ben is seventeen, and he is the worst piano student Mrs. Kim has ever had."),
("c02", "c02_k1", "MRS. KIM", "That was a chord? Or a sneeze?"),
("c02", "c02_n2", "N", "Even the cat leaves the room."),
# CLOSE: a handwritten sheet on the piano stand, coffee ring, "FOR BEN — PART 2 WHEN YOU'RE READY"
("c02", "c02_n3", "N", "On the piano sits one handwritten page. Dad wrote it for Ben, the night before he moved out."),
("c02", "c02_n4", "N", "It stops in the middle. At the bottom, Dad wrote: Part two when you're ready."),
("c02", "c02_n5", "N", "That was two years ago. Ben has never played it. Not one note."),
# kitchen: Mom's phone face-up, DAD CALLING; Ben walks past it with cereal
("c02", "c02_m1", "MOM", "It's Sunday. He always calls Sunday."),
("c02", "c02_b1", "BEN", "I'm busy."),
("c02", "c02_n6", "N", "He is busy. Busy eating cereal very slowly."),
# Rosie (14) hands him Mom's fat cookbook to reach a cookie jar; his fingers touch the cover; CHIME, bar: COOKING 100%
("c02", "c02_n7", "N", "Then Rosie hands him Mom's old cookbook. His fingers touch the cover. Something chimes."),
# Ben flips pancakes behind his back, three in the air; Rosie's puff buns frizz in shock
("c02", "c02_n8", "N", "A glowing bar fills over his head. Four seconds later, Ben is flipping pancakes behind his back."),
("c02", "c02_r1", "ROSIE", "Who are you?"),
# Ben watches a phone video of a plumber once; CHIME, PLUMBING 100%; he fixes the leaking sink with a spoon
("c02", "c02_n9", "N", "He watches one plumbing video. The sink that leaked for a year stops before the video ends."),
("c02", "c02_m2", "MOM", "Who taught you that?"),
("c02", "c02_b2", "BEN", "A guy. Online."),
# Omar's backyard: a cat leaps fence -> shed roof; Ben watches; CHIME PARKOUR 100%; he runs two steps up the fence, kicks off,
# grabs the shed edge, swings up and lands in a crouch next to the cat; the cat stares
("c02", "c02_n10a", "N", "In Omar's backyard, a cat jumps from the fence to the shed roof. Ben watches it once."),
("c02", "c02_n10b", "N", "Chime. He runs up the fence, kicks off, and lands on the roof next to the cat. The cat looks offended."),
# bars stack over his head: 12 skills + the grey one
("c02", "c02_n10", "N", "By Sunday night, Ben has twelve bars. And one more, grey and empty, with no name."),
("c02", "c02_b3", "BEN", "I'll learn your test for you."),
("c02", "c02_o1", "OMAR", "Nah. I like being bad at stuff. It's funny."),
("c02", "c02_n11", "N", "Omar kicks the ball. It hits his own face."),
("c02", "c02_o2", "OMAR", "See? Comedy."),

# c03 SCHOOL — every subject, every sport, Maya 1:45-3:00
# classroom: Ben touches the maths book, CHIME; the teacher's chalk snaps as Ben finishes the board
("c03", "c03_n1", "N", "At school, Ben touches every textbook on his way to his desk. Chime. Chime. Chime."),
("c03", "c03_n2", "N", "By lunch, he corrects the maths teacher. Politely. Twice."),
# gym: Ben watches a basketball clip, swishes from half court; chess club: the champion tips his king in four moves
("c03", "c03_n3", "N", "He watches one basketball clip and swishes it from half court. The chess club champion quits in four moves."),
# bars over his head now in two rows; counter "50"
# cafeteria: KYLE (senior, grey letterman jacket) swings a kick at Omar's tray; Ben glances at the KARATE CLUB poster, CHIME;
# his open hand CATCHES Kyle's shin an inch from the tray; Kyle hops on one leg
("c03", "c03_n3a", "N", "At lunch, a senior named Kyle kicks at Omar's tray. Ben glances at the karate club poster."),
("c03", "c03_n3b", "N", "Chime. He catches Kyle's kick with one hand. An inch from Omar's pudding."),
("c03", "c03_o1", "OMAR", "Dude. You fight now?"),
("c03", "c03_b0", "BEN", "Since the poster."),
("c03", "c03_n3c", "N", "Kyle decides to eat lunch somewhere else."),
# gym: a small freshman at the top of the climbing rope loses his grip; Ben glances at a gymnastics clip on a phone, CHIME;
# he flips across the mat and catches the boy in a cradle, head on Ben's shoulder, and sets him on his feet
("c03", "c03_n3d", "N", "In the gym, a freshman lets go at the top of the rope. Ben glances at one gymnastics clip."),
("c03", "c03_n3e", "N", "He flips across the mats and catches him before the coach can blow the whistle."),
("c03", "c03_n4", "N", "Fifty bars now. They glow over his head like a crown nobody else can see."),
# music room: Maya (a friend) with a guitar, fingertips taped; her camera on the lanyard; she films Ben, curious
("c03", "c03_n5", "N", "In the music room, Maya is practising guitar. She has been practising for a whole year."),
("c03", "c03_y1", "MAYA", "You learned that? How long did it take?"),
("c03", "c03_b1", "BEN", "Four seconds."),
# Maya looks at her taped, sore fingertips; small smile, a little sad
("c03", "c03_n6", "N", "Maya looks at her sore fingertips. Then she smiles anyway."),
("c03", "c03_y2", "MAYA", "Cool. I like my way. It's slower, but it's mine."),
# hallway: kids crowd Ben with skateboards, violins, a Rubik's cube; he solves the cube BEHIND HIS BACK; then juggles seven balls
("c03", "c03_n8", "N", "Then it gets bigger. Kids line up with skateboards, violins, magic tricks."),
("c03", "c03_n8a", "N", "He solves a cube behind his back in nine seconds. He juggles seven balls on the way to class."),
# music room: Mrs. Kim holds out a thick score: her hardest concerto
("c03", "c03_n8b", "N", "Mrs. Kim brings him her hardest concerto."),
("c03", "c03_n9", "N", "And that is how a boy who failed piano plays it blindfolded at the recital."),
# callback to c01: the empty third-row seat; Mom's phone video goes to Dad, marked "seen"
("c03", "c03_n10", "N", "Mom films it for Dad. Ben pretends not to see the empty seat in the third row."),

# c04 THE CITY — TURN: Lily; then Omar 3:00-3:50
# city concert hall poster: CITY YOUNG PIANIST — winner gets a music school scholarship
("c04", "c04_n1", "N", "Next stop, the city. The Young Pianist Prize. The winner gets a place at the best music school."),
# backstage: Lily, red bow, plays perfectly; Ben watches through the curtain, CHIME
("c04", "c04_n2", "N", "Ben watches the favourite, a girl named Lily, play once. Through a gap in the curtain."),
("c04", "c04_n3", "N", "Lily has practised every morning at five a.m. for six years. Ben practised for four seconds."),
# stage: Ben plays Lily's piece, faster, cleaner; judges stand; Lily's face backstage
("c04", "c04_n4", "N", "He plays her piece better than she does. The judges stand up."),
# hallway: Lily on the floor, crying, the silver second-place trophy at her feet; Ben holding the gold one
("c04", "c04_n5", "N", "In the hallway, Lily cries next to the second-place trophy. The scholarship was her only way in."),
("c04", "c04_n6", "N", "Ben holds the gold one. The bar says one hundred percent. His chest says zero."),
# field: soccer tryouts; Omar's special move (the "rainbow flick"); Ben watches, does it twice as well; Coach points at Ben
("c04", "c04_n7", "N", "On Monday, there's one spot left on the school soccer team. Omar has wanted it since he was eight."),
("c04", "c04_n8", "N", "Ben watches Omar's best trick once. Then he does it better. Coach picks Ben."),
("c04", "c04_o1", "OMAR", "Three years, I practised that. You took three seconds."),
("c04", "c04_b1", "BEN", "I didn't mean to."),
# lunch table: Omar's backpack on the seat he always saved for Ben; he moves it, sits at another table
("c04", "c04_n9", "N", "Omar stops saving him a seat."),

# c05 RIVER + WORLD — "Then it gets bigger" 3:50-5:00
# river pier, Saturday; a small girl in a yellow raincoat slips off the edge; the lifeguard tower is empty
("c05", "c05_n1", "N", "Saturday, by the river. A little girl in a yellow raincoat slips off the pier."),
("c05", "c05_n2", "N", "Ben is the closest. But Ben can't swim. He never could."),
# flashback, warm tones: Dad in a pool holding little Ben (8) under the arms; next shot, the same pool, empty, Ben alone
("c05", "c05_n3", "N", "Dad was teaching him, the summer before he left. They never finished that either."),
# Ben spins to the lifeguard sign "HOW TO SAVE A SWIMMER" with drawings; he stares; CHIME; bar SWIM 100%
("c05", "c05_n4", "N", "He stares at the lifeguard sign for one second. Chime. Swimming, one hundred percent."),
# Ben dives; underwater; he hooks the girl's raincoat; they surface; her mom on the pier screaming her name
("c05", "c05_n5", "N", "He dives. The boy who couldn't swim pulls her out before her mom reaches the pier."),
# Maya on the bank, camera up, recording, mouth open
("c05", "c05_n6", "N", "Maya filmed all of it. By morning, it has thirty million views."),
("c05", "c05_w1", "NEWS", "Seventeen-year-old learns to swim in mid-air. And saves a life."),
# the pier next morning, news crews; a camera DRONE spins out of control toward the crowd; Ben watches the pilot's thumbs once,
# CHIME DRONE 100%; he takes the controller, the drone steadies and lands on his open palm
("c05", "c05_n6a", "N", "Next morning, a news drone spins out of control over the crowd. Ben watches the pilot's thumbs once."),
("c05", "c05_n6b", "N", "He takes the controller. The drone lands on his open palm like a pigeon."),
# montage, world: Ben touches a surgeon's training dummy, a pilot simulator, a fire hose; counter flies to 900
("c05", "c05_n7", "N", "Then the world calls. Hospitals. Airlines. Fire stations. Nine hundred bars."),
("c05", "c05_n8", "N", "Ben lands a jumbo jet in a simulator before he can ride a bike with no hands."),
# TV studio poster: PLANET GENIUS LIVE — "Ben plays for the world"; the host shakes his hand
("c05", "c05_h1", "HOST", "Live, for the whole planet. Will you play for us?"),
("c05", "c05_b1", "BEN", "Sure. Anything."),
# his phone in his pocket: DAD — "Saw the river. So proud of you. Can we talk?" — Ben deletes it
("c05", "c05_n9", "N", "That night, Dad texts. So proud of you. Can we talk? Ben deletes it."),

# c06 COST AT HOME + LOW POINT 5:00-6:05
# park path: Rosie with a pink bike, knees with plasters; she asks Ben to hold the seat
("c06", "c06_r1", "ROSIE", "Can you teach me? Hold the seat?"),
("c06", "c06_b1", "BEN", "Just watch a video."),
("c06", "c06_r2", "ROSIE", "I don't want it fast. I want it with you."),
# Rosie pushes the bike home alone; Ben stays, scrolling the comments
("c06", "c06_n1", "N", "Rosie walks the bike home alone. Ben scrolls through two million comments. None of them are from Omar."),
# night, living room: Ben at Dad's piano, finally touching Dad's handwritten page; nothing happens; no chime
("c06", "c06_n2", "N", "Late that night, Ben touches Dad's page. He waits for the chime. Nothing. No bar."),
("c06", "c06_n3", "N", "Nobody has ever played this song. Nobody can show him the rest. It doesn't exist yet."),
# he crumples it, throws it in the bin; Mom in the doorway in a robe
("c06", "c06_b2", "BEN", "Stupid song."),
# kitchen table, two mugs; Mom sits with him; flashback: the recital two years ago, little Ben freezing at the piano, running off stage
("c06", "c06_m1", "MOM", "You know why he wrote it?"),
("c06", "c06_n4", "N", "Two years ago, Ben froze at his first recital. He ran off the stage. Dad found him crying behind the curtains."),
("c06", "c06_n5", "N", "A week later, Dad moved out. Ben decided it was because of him. So he stopped picking up."),
("c06", "c06_m2", "MOM", "He didn't leave because of you. He left a song so you'd come back to it."),
# CLOSE: the halo of 900 bars; the grey empty bar flickers and finally shows its label: DAD
("c06", "c06_n6", "N", "Over Ben's head, the empty bar flickers. For the first time, it has a name. Dad."),
("c06", "c06_n7", "N", "It's the one skill nobody can show him in four seconds. He has to learn it the slow way."),
# Ben's bedroom, dark; his phone; Planet Genius in two days; he types "Dad" and deletes it; outside, Rosie's bike lies on the lawn
("c06", "c06_n8", "N", "Two days before the biggest show on Earth, the boy who can do anything can't type one word."),

# c07 CLIMAX — Planet Genius live 6:05-7:30
# TV studio, giant screens, 2,000,000,000 LIVE counter; Ben in a stage suit, blindfold ready; Mom and Rosie in the front row
("c07", "c07_n1", "N", "Planet Genius. Live in two hundred countries. Two billion people watching."),
("c07", "c07_h1", "HOST", "Ladies and gentlemen, the boy who knows everything!"),
# Ben at the grand piano; the blindfold in his hand; a spotlight
("c07", "c07_n2", "N", "Ben has nine hundred perfect songs ready. He can play any of them without looking."),
# the third row: Rosie whispers to a man in a brown jacket with reading glasses on his head: Dad. Rosie emailed him.
("c07", "c07_n3", "N", "Then he sees the third row. Next to Rosie sits a man in a brown jacket. Dad."),
("c07", "c07_r1", "ROSIE", "I emailed him. You're welcome."),
# Ben's hands over the keys; the halo of 900 bars blazing; the grey DAD bar at 0 %
("c07", "c07_n4", "N", "Nine hundred bars blaze over his head. One stays grey."),
# Ben puts the blindfold down on the piano; takes the crumpled page from his pocket and smooths it on the stand
("c07", "c07_b1", "BEN", "I don't know this one."),
("c07", "c07_n5", "N", "He smooths the crumpled page onto the stand. Rosie fished it out of the bin."),
("c07", "c07_n6", "N", "He plays Dad's song. Slowly. He hits a wrong note. Then another. The whole planet hears it."),
# the host frozen mid-smile; the producer waves frantically; Mom's hand on her mouth
("c07", "c07_n7", "N", "The producer waves at the host. The host doesn't move."),
# the page ends; Ben's hands stop; silence in the studio; two billion people waiting
("c07", "c07_n8", "N", "Then the page ends. The song just stops in the middle. Two billion people wait."),
# decisive line, Ben turns to the third row, quiet
("c07", "c07_b2", "BEN", "Dad? I can't finish it."),
# Rosie stands, grabs Dad's hand and drags him up the stage steps; Dad sits next to Ben on the bench
("c07", "c07_n9", "N", "Rosie stands up. She grabs Dad by the hand and drags him onto the stage."),
("c07", "c07_d1", "DAD", "Neither can I. Not alone. Scoot over."),
# four hands on the keys; Dad plays the second part, rusty, wrong notes too; Ben follows, watching his hands
("c07", "c07_n10", "N", "Dad plays part two. He's rusty too. They miss notes together, and they keep going."),
# CLOSE: the grey DAD bar fills a hair — "DAD 1%" — with a soft, slow chime
("c07", "c07_n11", "N", "Over Ben's head, the grey bar moves. One percent. It is the slowest bar he has ever filled."),
("c07", "c07_n12", "N", "It is the only one that makes his chest feel full."),
# the studio stands; Maya in the crowd filming, crying; Omar next to her, clapping above his head
("c07", "c07_n13", "N", "The studio stands up. In the crowd, Maya is filming. And next to her, clapping hardest, is Omar."),

# c08 RESOLUTION + MIRROR 7:30-8:20
# city music school: Lily at the door with a scholarship letter; Ben gave his prize back
("c08", "c08_n1", "N", "Now, Lily goes to the music school. Ben gave his prize back. She still beats him at chess."),
# field: Omar in the team kit; Ben on the sideline with a water bottle
("c08", "c08_n2", "N", "Omar gets the last spot on the team. Ben brings the oranges."),
("c08", "c08_o1", "OMAR", "Still bad at stuff. Still funny."),
# park path: Ben holding Rosie's bike seat; he lets go; she wobbles, falls, laughs, gets back up
("c08", "c08_n3", "N", "Ben holds Rosie's bike seat every evening. She falls nine times. She rides on the tenth."),
# music room: Maya teaching Ben guitar; Ben stops himself from touching her guitar; fingertips taped
("c08", "c08_n4", "N", "Maya teaches him guitar. He keeps his hands off her guitar until she shows him. Every chord hurts."),
("c08", "c08_y1", "MAYA", "Slower. Yours, remember?"),
# Sunday: Dad's small city flat; the page framed on the wall, a new page on the stand: PART 3
("c08", "c08_n5", "N", "Every Sunday, Ben answers on the first ring. Dad's page hangs in a frame now. Part three is on the stand."),
# MIRROR: same angle as shot 1, but no blindfold, no hall, Dad's flat; wrong notes; bar over his head "DAD 3%"; Rosie, Mom, Dad clap
("c08", "c08_n6", "N", "And Ben plays it with no blindfold. He misses half the notes. The bar says three percent."),
("c08", "c08_r1", "ROSIE", "He's terrible. Again!"),
("c08", "c08_n7", "N", "This time, everybody claps."),
("c08", "c08_n8", "N", "So if you could learn anything instantly, would you still pick one thing to learn the slow way?"),
]

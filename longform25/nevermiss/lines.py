"""What If You Never Missed? — IFNation house format (story-longform). Script v1, 2026-12-15; v1.1 same day: owner said cast need not be kids → teens 17 (Rosie 14), State Championship, 20,000 people (lines_v1_kids.py = old). Topic picked by owner
(outlier scan 2026-12-15: Lore Tales 1.7M, Iflord 677k, ENEM 450k, FunNotSoFun 380k, IFRIFT 353k — all 7–9 min).
Target ~8:00 (≈1,300 words). THEME: "You never miss a shot. But you start missing everything else."
RULES OF THE WORLD (never explained on screen):
 1. From day 1, anything Ben throws, kicks or shoots lands exactly where he is LOOKING when he lets go.
    Aim only — not strength: he can't throw farther than a strong 12-year-old (~30 m). Eyes closed = normal Ben (misses).
 2. The power cannot be taught or shared (Omar's refusal) — Omar wins the final with three years of practice.
Cast: YOU = BEN (17, high-school senior, BLUE hoodie, house hero), ROSIE (14, younger sister, pink hoodie, two puff buns), OMAR (17, best friend,
green hoodie, curly hair, brown skin, wristbands, always a ball under his arm), MAYA (17, school-paper reporter, teal hoodie,
light skin, ponytail, phone on a lanyard — innocent crush; THUMBNAIL GIRL: blushing, heart eyes), MOM (teal cardigan), DAD (grey sweater, ex-player, bad knee),
COACH BRIGGS (whistle, tracksuit, cap), MR. CRANE (sneaker-company boss, white suit, gold sneakers), TOMMY (17, Eastside
captain, orange jersey, buzz cut), TOMMY'S MOM, ANNOUNCER (off-screen voice), crowds.
Crush line (thumbnail): c03 paper plane 'Hi' → 'Show off' + tiny heart → c06 'I liked you better before' → c07 plane in wallet
→ c08 camera swings at Rosie AND Maya; Ben saves both; Maya blushing 'Best miss ever' + cheek kiss on the big screen → c09 lunch.
Heart object: ROSIE'S SOCK BALL (sewn from Dad's old striped socks, crooked stitches) — c02 plant (gift: "so you stop
breaking windows") → c02 first impossible shot → c07 in his bag at the hotel with her note → c08 she throws it at him on
court (hits his face) → c09 mirror: eyes closed, he misses, both laugh.
Big images (new set every 60–90 s): stadium final (cold open); kitchen/broken window; bedroom laundry-basket shot;
classroom + gym dodgeball; driveway at night (record count); school roof → city-stadium top-row shot; TV studio + Crane's
glass office; group-game arena 112–6 + parking lot; locker-room fight; empty little-kids' soccer field; hotel room at night;
final: 60,000 seats, spider-cam on four cables, scoreboard countdown; resolution montage; bedroom mirror.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: roar → tension → mystery. National Kids Final, 60,000 seats, LIVE scoreboard 58–58, 0:03.
# Ben with the ball at the top of the key, Crane in the glass VIP box, Rosie in the front row with a sign.
("c01", "c01_n1", "N", "Twenty thousand people are screaming your name. Three seconds left. The score is tied, and the ball is in your hands."),
("c01", "c01_n2", "N", "In thirty days, you haven't missed a single shot. Not one."),
("c01", "c01_c1", "CRANE", "Shoot, kid! SHOOT!"),
("c01", "c01_n3", "N", "But tonight, you're going to throw this ball at the one thing in the stadium that isn't the hoop."),
("c01", "c01_n4", "N", "And it's going to be the best shot of your life. Thirty days ago, you couldn't hit the floor with a ball."),

# c02 ORIGIN — EMO: warm slapstick → tenderness → wonder. Kitchen: paper ball misses the bin, hits Mom; basketball through
# the neighbour's window (Mr. Ortiz shakes his fist). Dad's dusty trophy on the shelf, he rubs his knee. Evening: Rosie gives
# the sock ball. Next morning: bedroom, laundry-basket shots, each harder.
("c02", "c02_n1", "N", "Your name is Ben. You're seventeen. You throw a paper ball at the trash can. It hits Mom."),
("c02", "c02_n2", "N", "You throw a basketball at the hoop in the driveway. It goes through Mister Ortiz's kitchen window. Again."),
("c02", "c02_n3", "N", "Dad almost played pro once, until he hurt his knee. His trophy is still on the shelf. He doesn't talk about it."),
("c02", "c02_n4", "N", "That night, your little sister Rosie knocks on your door. She's fourteen. She holds out a lumpy ball made of Dad's old socks."),
("c02", "c02_r1", "ROSIE", "So you stop breaking windows."),
("c02", "c02_n5", "N", "The stitches are crooked. She sewed it herself. It took her three days."),
("c02", "c02_n6", "N", "The next morning, you toss it at the laundry basket without looking. It goes in."),
("c02", "c02_n7", "N", "From the bed. In. From the hallway, around the corner, over the cat. In."),
("c02", "c02_r2", "ROSIE", "Again! From the bathroom!"),

# c03 FUN — EMO: giddy, cocky, crush flutter. "At first, it's amazing." Classroom bin from the back row; gym dodgeball —
# one throw ricochets through the whole other team; Maya films it on her phone and smiles; Ben trips on his own shoelace.
# Driveway at sunset: Omar's 6 a.m. practice routine, 100/100 for Ben, Omar's refusal.
("c03", "c03_n1", "N", "At first, it's amazing. Paper balls land in the trash from the back of the class. Your teacher stops talking mid-sentence."),
("c03", "c03_n2", "N", "In gym, you throw one dodgeball. It bounces off three walls and hits all fifteen kids on the other team."),
("c03", "c03_n3", "N", "Maya from the school paper films the whole thing. She smiles at you. You walk straight into the door."),
("c03", "c03_n4", "N", "You never miss a shot. You can still miss a door."),
("c03", "c03_n4b", "N", "In math, you fold a paper plane that says Hi. It flies across the room and lands in her pencil case. She writes back."),
("c03", "c03_y1", "MAYA", "Show off."),
("c03", "c03_n4c", "N", "There's a tiny heart next to it. You keep that paper for a week."),
("c03", "c03_n5", "N", "Your best friend Omar has practiced free throws every morning at six for three years. Even the best players in the world miss about one free throw in ten."),
("c03", "c03_n6", "N", "In your driveway, you make a hundred out of a hundred. Omar's ball rolls away. He doesn't chase it."),
("c03", "c03_b1", "BEN", "I can teach you."),
("c03", "c03_o1", "OMAR", "How do you do it?"),
("c03", "c03_b2", "BEN", "I just... look."),
("c03", "c03_o2", "OMAR", "Then no thanks. I'll do it my way."),
("c03", "c03_n7", "N", "He picks up his ball and keeps shooting. He misses the next one. He shoots again."),

# c04 BIGGER — EMO: dizzy fame, family hope. "Then it gets bigger." Night driveway with floodlight: record count, Omar
# asleep on the lawn chair holding his notebook. Video player 40M views. School roof shot into a kiddie pool; top row of the
# city stadium (insert of the tiny hoop). Crane's gold-sneaker arrival in a white limo; contract on the kitchen table; Dad's eyes.
("c04", "c04_n1", "N", "Then it gets bigger. The world record for free throws in a row is five thousand two hundred and twenty one."),
("c04", "c04_n2", "N", "On day five, you pass it before dinner. Omar keeps count in his notebook. He falls asleep at three thousand."),
("c04", "c04_n3", "N", "Maya's dodgeball video gets forty million views. Then you throw a ball from the school roof into a kiddie pool. Then from the top row of the city stadium."),
("c04", "c04_n4", "N", "On day nine, a white limo stops outside your house. A man in a white suit and gold sneakers steps out. Mister Crane. He owns the biggest shoe company in the country."),
("c04", "c04_c1", "CRANE", "Win the State Championship, and this is yours."),
("c04", "c04_n5", "N", "Ten million dollars. And a spot at his pro academy. Mom reads the contract twice. Dad doesn't read it at all. He just stares at you."),
("c04", "c04_d1", "DAD", "This is the chance I never got."),
("c04", "c04_n6", "N", "The next day, Dad quits his job to be your manager."),

# c05 TURN (40 %) — EMO: arrogance → shock → guilt. Group-game arena, LIVE. Coach Briggs + Crane's order: every ball to Ben.
# Trick shots: backwards, from the floor, eyes on the camera. Scoreboard 112–6. Omar open under the basket, never passed.
# Parking lot at night: Tommy crying in his mom's car; the scholarship scout drives away. Ben watches from the team bus.
("c05", "c05_n1", "N", "On day fifteen, it's a group game. Live on TV. Mister Crane has one rule."),
("c05", "c05_c1", "CRANE", "Every ball goes to Ben. Give them a show."),
("c05", "c05_n2", "N", "So you give them a show. Shots over your shoulder. Shots lying on the floor. Shots while you wave at the camera."),
("c05", "c05_n3", "N", "Omar is wide open under the hoop the whole game. You never pass to him once."),
("c05", "c05_n4", "N", "The final score is a hundred and twelve to six. The crowd stops cheering after eighty."),
("c05", "c05_n5", "N", "After the game, you see the other team's captain, Tommy, crying in his mom's car. A college scout came tonight just to see him play. The scout leaves at halftime."),
("c05", "c05_t1", "TOMMY", "That was my one chance."),
("c05", "c05_n6", "N", "You get on the bus. You tell yourself it's just a game."),

# c06 COST — EMO: anger, cruelty, shame, a family cracking. Locker room: Omar throws his jersey on the bench, shouting match,
# Ben's cruel line, silence, Omar leaves. Maya asks for an interview — Ben brushes her off. Home kitchen: Dad on two phones,
# Mom and Dad argue in whispers. Tiny-kids' soccer field: Rosie in a giant pink jersey keeps looking at the empty bench.
("c06", "c06_o1", "OMAR", "You didn't pass me the ball once. Not once!"),
("c06", "c06_b1", "BEN", "Nobody comes to watch you."),
("c06", "c06_n1", "N", "The locker room goes quiet. Omar takes off his jersey and puts it on the bench. He doesn't slam the door. That's worse."),
("c06", "c06_n2", "N", "The next day, he joins the Eastside Owls. Tommy's team. A team of players nobody else wanted."),
("c06", "c06_n3", "N", "Maya asks you for an interview. You tell her to talk to your manager. She closes her notebook and walks away."),
("c06", "c06_y1", "MAYA", "I liked you better before."),
("c06", "c06_n4", "N", "At home, Dad is on two phones at once. At night, you hear Mom and Dad arguing in the kitchen."),
("c06", "c06_m1", "MOM", "He's seventeen, Mark. He's not a business."),
("c06", "c06_n5", "N", "Rosie has her first soccer game on Saturday. You promise to come. On Saturday, you're on a TV show, throwing popcorn into a host's mouth from across the studio."),
("c06", "c06_n6", "N", "Rosie looks at the empty bench the whole game. You never miss a shot. But you're starting to miss everything else."),

# c07 LOW POINT (70 %) — EMO: loneliness, grief, realisation. Night before the final: high hotel room above the city lights,
# contract + gold pen on the desk (academy abroad, leave the morning after the final). Phone: Omar's last message.
# Sock ball in his bag with Rosie's crayon note. He throws it at the bin — in — and doesn't smile.
("c07", "c07_n1", "N", "Day twenty nine. The night before the final, you're alone in a hotel room on the fortieth floor."),
("c07", "c07_n2", "N", "Mister Crane's contract is on the desk. If you win, you fly to his academy the next morning. You'll see your family twice a year."),
("c07", "c07_n3", "N", "Your phone has one message from Omar. It's three days old."),
("c07", "c07_o1", "OMAR", "Good luck. You won't need it."),
("c07", "c07_n4", "N", "In your bag, you find the sock ball. Rosie hid it there. There's a note in crayon. For practice."),
("c07", "c07_n5", "N", "You throw it at the trash can. It goes in. For the first time, you don't smile."),
("c07", "c07_n6", "N", "Folded in your wallet is a paper plane with a tiny heart on it. You don't know if she still means it."),

# c08 CLIMAX (75 %) — EMO: roar → terror → sacrifice → triumph. Final vs Eastside Owls (Omar #7 + Tommy). 60,000 seats,
# LIVE on every channel, Crane in the glass box, Dad + Mom front row, Rosie in the kids' section with "BEN = MY BROTHER".
# Owls pass like a family, Omar hits his trained shots, 58–58. Spider-cam on four cables over the court: one cable snaps,
# the camera drops and swings toward the kids' section. Clock 0:03. Ben turns away from the open hoop and throws.
("c08", "c08_n1", "N", "Day thirty. The State Championship Final. Twenty thousand people. Live on every channel."),
("c08", "c08_n2", "N", "Your team scores every time you touch the ball. But the Owls pass like a family. And Omar hits every shot he practiced for three years."),
("c08", "c08_a1", "ANNOUNCER", "Fifty eight to fifty eight! Ten seconds left!"),
("c08", "c08_n3", "N", "Above the court, a TV camera flies on four steel cables. They call it a spider cam."),
("c08", "c08_n4", "N", "Then one cable snaps. The camera drops and swings, straight at the student section. Straight at Rosie. And Maya, sitting right next to her."),
("c08", "c08_n5", "N", "A person needs about a quarter of a second just to react. Nobody in the stadium has time to move."),
("c08", "c08_n6", "N", "Except you. Three seconds left. The hoop is wide open. Mister Crane is screaming."),
("c08", "c08_b1", "BEN", "Not the hoop."),
("c08", "c08_n7", "N", "You turn around and throw the game ball across the court. It hits the camera dead center and knocks it into the empty aisle. It smashes on the stairs. Nobody is hurt."),
("c08", "c08_n8", "N", "The ball bounces back onto the court. Right into Omar's hands. One second left."),
("c08", "c08_n9", "N", "He doesn't look at the hoop. He looks at you. You nod."),
("c08", "c08_n10", "N", "He shoots from half court, the way he practiced every morning at six. It spins on the rim. And drops in."),
("c08", "c08_n11", "N", "The Owls win. Tommy picks Omar up on his shoulders. In the stands, the college scout is on his feet."),
("c08", "c08_n12", "N", "And Rosie runs onto the court and throws the sock ball at you. It hits you right in the face. She's laughing. So are you."),
("c08", "c08_n13", "N", "Maya climbs down from the stands. Her cheeks are bright red. She stops right in front of you."),
("c08", "c08_y1", "MAYA", "Best miss ever."),
("c08", "c08_n14", "N", "Then she kisses you on the cheek, in front of twenty thousand people. The big screen shows it. You forget how to breathe."),

# c09 RESOLUTION + MIRROR — EMO: relief, warmth, crush payoff, joy. Crane tears the contract in the glass box; Dad stands
# between Crane and Ben. "Now…" montage: Tommy's scholarship letter; Ben + Omar same team, Ben passing; Maya's school-paper
# front page "THE BEST MISS EVER" + tiny blush; Dad coaching Rosie's soccer team; bedroom mirror with the sock ball.
("c09", "c09_c1", "CRANE", "A player who won't shoot is no use to me."),
("c09", "c09_d1", "DAD", "Good. He's not for sale."),
("c09", "c09_n1", "N", "Now, Tommy goes to college on a full scholarship. He sends Omar a postcard every month."),
("c09", "c09_n2", "N", "You and Omar play on the same team again. You pass him almost every ball. He's the top scorer in the city. He says he's carrying you. Fair."),
("c09", "c09_n3", "N", "Maya's article is called The Best Miss Ever. She gives you the first copy. And she sits next to you at lunch every day now. You still walk into the door."),
("c09", "c09_n4", "N", "Dad coaches Rosie's soccer team now. You never miss a game. Not one."),
("c09", "c09_n5", "N", "One night, Rosie tosses you the sock ball. You close your eyes and throw it at the laundry basket. You miss by a mile. Rosie laughs so hard she falls off the bed."),
("c09", "c09_n6", "N", "So would you want to never miss again?"),
]
VOICES = {"N": dict(ref="narrator.wav", exag=.6), "BEN": dict(ref="max.wav", exag=.7), "OMAR": dict(ref="kai.wav", exag=.6),
          "ROSIE": dict(ref="lily.wav", exag=.7, fx="kid"), "MAYA": dict(ref="zia.wav", exag=.6), "MOM": dict(ref="mom.wav", exag=.6),
          "DAD": dict(ref="doctor.wav", exag=.6), "CRANE": dict(ref="danny.wav", exag=.7), "TOMMY": dict(ref="kai.wav", exag=.55),
          "ANNOUNCER": dict(ref="narrator.wav", exag=.85)}
LINE_TEMPO = {}

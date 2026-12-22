"""What If You Were Ranked Zero at a School for Heroes? — IFNation house look, Miko-style narration. Script v1, Claude 2026-12-22.
Lane: research/brainstorm/SUGGESTED_HIDDEN.md (Hidden Strength was suggested next to "My HEALING ability is ranked the WORST",
"Accidentally enrolled in a School of Heroes", secret-power + school + family stakes). Own story, own cast, nothing copied.
Backlog: research/backlog/ (PREMISES #1, OUTLINE_1). Recurring cast: research/backlog/CAST_BIBLE.md.
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, small concrete jokes.
VOICES: N = Kokoro; cast dialogue = ElevenLabs (budget <= 3,000 chars; see README for the count).
HOOK v3: cold open in the climax (fire tornado, Ben walks in, flames die around him; Blaze 20 m up in the eye; the only one
who can lift him is Rosie, who can't fly near him) + premise + ONE prophecy line + "Three weeks earlier".
POWER (never explained): within THREE METRES of Ben every power switches off — fliers drop, fire dies, the goat girl turns
back into a girl. Machines are not powers, so the Academy scanner reads "no power" -> Rank 0. Always on, he can't switch it off.
Shown in-world: a faint shimmering 3 m circle on the ground when it bites; powers fizzle at its edge. No bars, no counters.
WHY HE HIDES (fixed weakness): at 4, Rosie floated over her bed, little Ben ran to hug her, she dropped and broke her arm.
Rosie never knew why. He is terrified she'll find out and look at him differently.
CAST: BEN · OMAR (round, glasses, glowing EARLOBES that go dark near Ben = how he found out; the ever-growing EMERGENCY KIT:
backpack -> + ladder -> on wheels -> fridge-size -> bouncy castle) · ROSIE (14, pink cape, youngest flier, thinks hiding is
selfish, exposes Ben on purpose) · BLAZE (17, number one, red, fire; tall athletic; his dad films everything) · JUNE (Class
Zero, curly hair, power = makes things smell like strawberries — innocent crush) · DR. VALE (power inspector, white coat,
scanner like a big hair dryer with a needle) · PIP (small wind kid, super-sneeze) · GOAT GIRL (turns into a fast goat) · MOM.
HEART OBJECT: Rosie's tiny ARM CAST with "SORRY" in green crayon — plant c02, shoebox c06, c08 the ankle band goes in beside it.
TURN 40 %: Ben's field kills Blaze's fire in the live ranking test; Blaze falls 1 -> 40, trains alone till his hands smoke.
COST: Omar blamed + suspended (Ben stays silent) -> Rosie overhears (midpoint), exposes him at assembly; Ben's cruel line.
LOW POINT 70 %: Hero Day, Ben alone on the sofa, beeping ankle band, the shoebox. CLIMAX 75 %: return to cold-open frame;
decisive line "Rosie. Pick me up." (gives up his 3-metre rule); Rosie dives, her power dies, her speed doesn't; Omar's kit
completes it. MIRROR: c02 Ben eats alone 3 m from everyone -> c08 Rosie flies at him, stops flying on purpose, he catches her.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN 0:00-0:30 — night stadium, HERO DAY banner; a 40 m fire tornado over the stands; crowd running; heroes hover
# back, faces orange; one kid in a BLUE hoodie walks INTO it; around his feet a perfect 3 m circle where the flames die
("c01", "c01_n1", "N", "Fifty thousand people are running away from the fire. One kid is walking into it. You."),
# CLOSE: your sneakers on scorched grass; flames curl toward you and go out at the circle's edge like a blown candle
("c01", "c01_n2", "N", "Everywhere you step, the flames just stop."),
# TILT UP: in the eye of the tornado, 20 m up, BLAZE curled in mid-air, screaming; then ROSIE (pink cape) hovering outside
("c01", "c01_n3", "N", "Twenty metres up, a boy is screaming. Only your little sister could lift you there. And she can't fly near you."),
# SMASH to the school ranking board, the last line glowing: BEN — RANK 0
("c01", "c01_n5", "N", "You're ranked zero at the best school for heroes in the world."),
("c01", "c01_n6", "N", "Your power is the one nobody wants. By the end of Hero Day, it will be the only one that matters."),
# whoosh rewind: fire sucks back into the sky, daylight, a laundry cart full of capes
("c01", "c01_n7", "N", "Three weeks earlier, you're folding capes."),

# c02 SETUP 0:30-1:50 — Heroville Academy: floating towers, kids flying to class, a boy lifting a bus for a selfie
("c02", "c02_n1", "N", "In Heroville, every kid gets a power at six. Flying. Fire. Super speed. One girl turns into a very fast goat."),
# the RANKING BOARD in the hall: 1. BLAZE (flame icon) ... 411. ... last: BEN — 0
("c02", "c02_n2", "N", "At the Academy, everyone is ranked. Blaze, the fire kid, is number one. You are number zero."),
("c02", "c02_n3", "N", "The scanner found no power at all. So you're in Class Zero. Class Zero washes the capes."),
# cape room: you with an armful of capes; BLAZE walks past throwing his red cape at your face
("c02", "c02_bz1", "BLAZE", "Zero! Fold it nicer."),
("c02", "c02_n4", "N", "That's the official story. The real one is worse."),
# a flier swoops low over you — at 3 m she drops onto her bottom; the shimmer circle flashes; the goat by the lockers
# turns back into a confused girl
("c02", "c02_n5", "N", "Anyone who comes within three metres of you loses their power. Fliers drop. Fire goes out. The goat becomes a girl again."),
("c02", "c02_n6", "N", "So you eat lunch alone. Exactly three metres from everybody."),
# OMAR (round, glasses, earlobes glowing) sits down 3 m away with a TAPE MEASURE; backpack: EMERGENCY KIT
("c02", "c02_n7", "N", "Except Omar. His power is glowing earlobes. Next to you, they go dark. He's the only one who knows."),
("c02", "c02_o1", "OMAR", "Three metres. I measured twice."),
# courtyard: ROSIE does loops in the sky, kids cheering; poster: ROSIE — YOUNGEST FLIER — HERO DAY OPENING SHOW
("c02", "c02_n10", "N", "And then there's Rosie. Your sister. Fourteen. The youngest flier the Academy has ever had."),
# dinner table: Mom, Rosie, you at the far end of a long table
("c02", "c02_r1", "ROSIE", "If someone's power ruined everyone else's... should they tell?"),
("c02", "c02_b1", "BEN", "No."),
("c02", "c02_r2", "ROSIE", "That's selfish."),
# flashback, warm soft edges: little Rosie floating over her bed in a yellow towel cape; little Ben runs to hug her; she drops;
# arm cast; little Ben writes SORRY on it in green crayon
("c02", "c02_n11", "N", "She doesn't know why you said no. At four, she was floating, and you ran to hug her. She fell and broke her arm."),
("c02", "c02_n12", "N", "You wrote sorry on her cast in green crayon. You've kept three metres from her ever since."),
("c02", "c02_n13", "N", "In nine days, she's going to find out what you're hiding."),

# c03 AT FIRST AMAZING 1:50-3:10 — a secret save every 10-15 s; Omar's excuses; the kit grows
# the kit opens: plasters, a small fire extinguisher, a rubber duck
("c03", "c03_n0a", "N", "Omar carries an emergency kit. Plasters, a fire extinguisher and a rubber duck. The duck is for morale."),
# JUNE (curly hair) in the cape room; she waves a hand, the capes smell like strawberries (pink sparkle puffs)
("c03", "c03_n0b", "N", "In Class Zero there's also June. She makes things smell like strawberries. She always says thank you for her cape."),
("c03", "c03_n1", "N", "At first, it's actually amazing."),
# corridor: PIP (small) winds up a super-sneeze, the windows bulge; you walk past; tiny "achoo"
("c03", "c03_n2", "N", "Monday. Pip, the wind kid, has a cold. His sneezes break windows. You walk past him. His next sneeze is just a sneeze."),
("c03", "c03_o1", "OMAR", "Allergies! Big allergy season!"),
("c03", "c03_n3", "N", "That's Omar's first excuse. He'll need a lot more."),
# chemistry lab: ice spreading over the walls from a panicking girl; you walk in; the ice stops at your circle
("c03", "c03_n4", "N", "Tuesday, the ice girl freezes the chemistry lab. You walk in to get your pencil. The ice stops growing."),
("c03", "c03_o2", "OMAR", "Solar flare! It's in the news!"),
# Omar's kit now has a folding ladder strapped to it
("c03", "c03_n5", "N", "By Wednesday, Omar's kit has a ladder in it. He won't say why."),
# gym: the strength twins lift a vending machine to throw; you step between; it slams to the floor; chocolate pours out
("c03", "c03_n6", "N", "Thursday, the strength twins fight over a vending machine. You walk between them. Suddenly it's very heavy. Free chocolate for everyone."),
("c03", "c03_n7", "N", "Nobody gets hurt. Nobody knows. You've never felt this useful in your life."),
# hallway screens: POWER GLITCHES THIS WEEK: 14
("c03", "c03_n8", "N", "But the Academy notices. Fourteen power glitches in one week."),
# school gate: DR. VALE, tall, white coat, a scanner like a big hair dryer with a needle
("c03", "c03_n9", "N", "On Friday, they hire Doctor Vale. She hunts broken powers. Her scanner beeps at anything strange."),
("c03", "c03_v1", "VALE", "There's a hole in this school. I will find it."),
# cape room, door ajar: you hold your breath behind a rack of capes; outside, the needle twitches; a soft beep
("c03", "c03_n10", "N", "When she walks past the cape room, her scanner goes beep. Very softly. You're inside, holding your breath."),

# c04 THE TURN 3:10-4:15 — ranking test, live on the school channel
("c04", "c04_n1", "N", "Next week is the ranking test. Live on the school channel."),
# arena; BLAZE in his lane; his DAD in the front row filming with a phone
("c04", "c04_n2", "N", "Blaze goes first. He has been number one for three years. His dad films every second."),
# you behind the lane fence with a pile of capes — 2 m from Blaze; you realise too late
("c04", "c04_n3", "N", "You're behind the fence with the clean capes. Two metres from his lane. You didn't think."),
# fireball wind-up -> a sad puff of smoke; crowd laughs; second try -> one spark
("c04", "c04_n4", "N", "Blaze throws his biggest fireball. A small puff of smoke comes out. Like a sad dragon."),
("c04", "c04_n5", "N", "He tries again. One spark. Somebody laughs. Then everybody laughs."),
# board flips: BLAZE 1 -> 40; HERO DAY CAPTAIN: — ; Dad lowers the phone
("c04", "c04_n6", "N", "By the end of the day, Blaze is number forty. He loses the Hero Day captaincy. His dad stops filming."),
# night, empty arena: Blaze throws fire at a wall again and again; hands smoking; the flames bigger and redder each time
("c04", "c04_n7", "N", "That night, Blaze trains alone in the empty arena. He throws fire until his hands smoke. The flames get bigger. And redder."),
("c04", "c04_n8", "N", "You could fix it with one sentence. You say nothing."),
("c04", "c04_n9", "N", "That's the first time your secret hurts somebody. It won't be the last."),

# c05 COST WAVE 1 (Omar) + MIDPOINT (Rosie finds out) 4:15-5:30
# Vale's office wall: city map, red dots = glitches; photos pinned beside each dot — Omar in every one, with his kit
("c05", "c05_n1", "N", "Doctor Vale pins a map to her wall. A red dot for every glitch. And in every photo, there's Omar. With his kit."),
("c05", "c05_n2", "N", "The kit has wheels now."),
("c05", "c05_v1", "VALE", "Glowing earlobes. And they go dark at every glitch. Interesting."),
("c05", "c05_n3", "N", "Omar is suspended until she finishes her tests."),
# behind the gym: Omar with his rolling kit; you stand 3 m away, hands in pockets
("c05", "c05_o1", "OMAR", "I made up forty excuses for you, Ben. Make up one for me."),
("c05", "c05_b1", "BEN", "I can't. Not yet."),
("c05", "c05_o2", "OMAR", "Then it's not a secret. It's a hiding place."),
# Omar rolls the kit away; around the corner, ROSIE hovering low, face pale — she heard everything
("c05", "c05_n4", "N", "Omar rolls his kit away. And around the corner, someone has heard every word."),
("c05", "c05_r1", "ROSIE", "It was you. When I fell."),
("c05", "c05_n5", "N", "You don't answer. That is an answer."),
# evening: Rosie walks home on foot, cape folded under her arm; she does not fly
("c05", "c05_n6", "N", "That evening, for the first time in ten years, Rosie walks home."),
("c05", "c05_n7", "N", "Tomorrow, she's going to do the one thing you were sure she never would."),

# c06 COST WAVE 2 (Rosie exposes him) + LOW POINT 5:30-6:40
# assembly hall, 400 students; Vale on stage; Omar next to her like a criminal; Rosie stands up in row three
("c06", "c06_n1", "N", "Next morning, Vale calls an assembly. Omar stands next to her on the stage, like a criminal."),
("c06", "c06_r1", "ROSIE", "Omar didn't do it. The glitch is my brother."),
("c06", "c06_n2", "N", "Four hundred heads turn. The empty chairs around you suddenly look very empty."),
# Vale walks at you, scanner screaming; at 3 m the needle hits NULL; a teacher floating by the ceiling drops into the front row
("c06", "c06_n3", "N", "Vale's scanner screams. A teacher floating by the ceiling drops into the front row."),
# your name on the board changes: RANK 0 -> HAZARD; a red band clicks onto your ankle; kids step back
("c06", "c06_n4", "N", "By lunch, your rank isn't zero. It's hazard. You get an ankle band that beeps near heroes. You're banned from campus."),
# home hallway; Rosie at her door
("c06", "c06_b1", "BEN", "You just want the spotlight."),
("c06", "c06_n5", "N", "You say it. You'd give anything to take it back."),
# Rosie returns with a SHOEBOX: inside, the tiny arm cast, SORRY in green crayon
("c06", "c06_n6", "N", "Rosie comes back with a shoebox. Inside is a tiny arm cast. It still says sorry, in green crayon."),
("c06", "c06_r2", "ROSIE", "I kept it because you hugged me. I forgave you ten years ago. You didn't."),
("c06", "c06_n7", "N", "She closes the door very quietly. Somehow that's worse than slamming it."),
# under your door: a pink note, sparkle puff — it smells of strawberries: I'M NOT SCARED. — J
("c06", "c06_n8", "N", "That night, a note slides under your door. It smells like strawberries. Three words. I'm not scared."),
# Hero Day: you alone on the sofa, TV: HERO DAY LIVE; ankle band blinking; the shoebox on the table
("c06", "c06_n9", "N", "Saturday. Hero Day. Fifty thousand people. Rosie flies the opening show. Omar brings a kit the size of a fridge."),
("c06", "c06_n10", "N", "And you're on the sofa. With a beeping ankle and a shoebox."),
# TV: Blaze walks out, captain again after Rosie's confession; his hands still smoking
("c06", "c06_n11", "N", "On TV, Blaze walks out. Captain again. His hands are still smoking."),

# c07 CLIMAX 6:40-8:05
# TV: Blaze raises both arms; a fire column; it starts to spin; the crowd runs
("c07", "c07_n1", "N", "He wants the biggest fireball Heroville has ever seen. He gets it. And he can't stop it."),
("c07", "c07_n2", "N", "The fire starts to spin. Fire tornadoes are real. In 2018, one in California spun at over two hundred kilometres an hour."),
# water heroes -> clouds of steam; Pip's wind -> the tornado doubles
("c07", "c07_n3", "N", "The water heroes turn it into steam. Pip's wind makes it bigger. Nobody with a power can get close."),
# you burst out of the front door and run, the ankle band beeping red
("c07", "c07_n4", "N", "Nobody with a power. You're out of the door before the next sentence."),
# EXACT cold-open frame: crowd running out, you walking in, the dying-flame circle
("c07", "c07_n5", "N", "And that's how you got here. Fifty thousand people running away. One kid walking in."),
("c07", "c07_n6", "N", "Blaze is up in the eye. Twenty metres. You can't fly. And nobody can fly near you."),
# Rosie lands just outside your circle, cape smoking at the edge
("c07", "c07_r1", "ROSIE", "Ben. Let me carry you."),
("c07", "c07_n7", "N", "Ten years you've kept three metres from her. Because of one fall."),
("c07", "c07_b1", "BEN", "Rosie. Pick me up."),
# Rosie shoots up into the smoke, turns, dives — a pink streak — swoops low and grabs you on the upswing; the circle bites:
# her glow dies, but the two of you keep rising like a thrown ball
("c07", "c07_n8", "N", "Rosie flies up into the smoke. Then she dives. Faster than she has ever flown."),
("c07", "c07_n9", "N", "She grabs you at full speed. Her power dies the second she touches you. Her speed doesn't."),
("c07", "c07_n10", "N", "You fly up together like a thrown ball. Straight into the eye of the fire."),
# you catch Blaze's wrist; the tornado collapses into smoke rings; three kids falling 20 m
("c07", "c07_n11", "N", "You grab Blaze's hand. The tornado falls apart like a wet tissue. And now three kids are falling twenty metres."),
# below: Omar yanks a cord on his fridge-size kit; a huge rainbow BOUNCY CASTLE unfolds
("c07", "c07_n12", "N", "Down below, Omar pulls one cord. The last thing in his kit unfolds. A bouncy castle."),
("c07", "c07_o1", "OMAR", "Three weeks I've carried this!"),
("c07", "c07_n13", "N", "You land. You bounce. Twice."),
# on the castle: Blaze, soot-faced, stares at you
("c07", "c07_bz1", "BLAZE", "Zero? You?"),
("c07", "c07_b2", "BEN", "Sorry about the smoke puff."),
("c07", "c07_n14", "N", "Fifty thousand people. Total silence. Then the goat girl starts clapping."),

# c08 RESOLUTION + MIRROR 8:05-8:45
# your cape-room door: a new sign SAFETY SWITCH; a big red button painted on it
("c08", "c08_n1", "N", "Now. The Academy has a new rank. It isn't a number. It's a sign on your door. Safety switch."),
# training arena: Blaze practises with you two metres away; his fire stays candle-size; Vale takes notes, smiling
("c08", "c08_n2", "N", "Blaze trains with you standing next to him. His fire stays the size of a candle. He says thank you every time. It's annoying."),
# Omar's locker: KIT; June sits right next to you at lunch, her strawberry power fizzles; she shrugs
("c08", "c08_n3", "N", "Omar's kit gets its own locker. June sits next to you at lunch. Her power doesn't work there. She doesn't mind."),
# the shoebox: Rosie puts your cut-off ankle band in next to the little cast
("c08", "c08_n4", "N", "Rosie puts your ankle band in the shoebox. Next to the cast."),
# MIRROR of c02 lunch: you at the far table; Rosie flies straight at you, fast; 3 m out she stops flying on purpose; you catch her
("c08", "c08_n5", "N", "Then she flies straight at your table. Three metres out, she stops flying. On purpose. You catch her."),
("c08", "c08_r1", "ROSIE", "Still heavy?"),
("c08", "c08_n6", "N", "For the first time in ten years, you hug your sister in the air. For about one second."),
("c08", "c08_n7", "N", "So would you want the one power every hero is afraid of?"),
]

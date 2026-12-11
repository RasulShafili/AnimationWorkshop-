"""What If You Were Reborn as a Famous YouTuber's Baby? — IFNation house format (story-longform). Script v2, 2026-12-11.
Owner on v1: make it IFNation-style — Dad makes exciting CHALLENGE videos (competitions, action), every scene moving and fun.
v2 = action challenges every 60–90 s (all ORIGINAL challenge ideas, no copies of real videos) + the Mia/camera-off heart.
RULES OF THE WORLD (never explained on screen):
 1. You (SAM, 24, video editor) fell asleep at your desk and woke up as the newborn son of the YouTuber you edited for.
    You keep every memory, understand and read everything, but have a baby's body: no words until the climax.
 2. The "Baby Leo" subscriber counter is on phones/screens in every chapter (the visible number).
 3. Nobody ever finds out who the baby really is.
Numbers: Dad 80M subs; birth video 50M views/day; Baby Leo 5M (week 1) → 30M → 100M (live finale, month 6).
Cast: YOU / LEO (baby, glossy ball head, brown curl, YELLOW onesie with a pacifier logo — as in the thumbnail),
SAM (you before: 24, tired, grey hoodie, headphones), DAD = "MAX", channel "MAXIMUM" (brown swept hair, brown beard, BLACK hoodie,
vlog camera with red REC light — as in the thumbnail; never name or imitate a real YouTuber), MOM = JENNA (kind, tired, ponytail,
teal cardigan), MIA (10, big sister, PURPLE hoodie, two braids, sketchbook), TOM (manager, headset, tablet), ROCCO (rival YouTuber,
channel CHAOS CREW, orange tracksuit, sunglasses, 3 loud teammates), 100 contestants, crew, CHAT (on-screen comments only).
Heart objects: Mia's comic "SUPER LEO" (c07 → c08 → c12 → c13) and Dad's camera REC light (on everywhere → OFF in c12).
Set pieces (each one = a new big image): delivery room with a drone camera; giant "last to fall asleep" bedroom with 100 beds;
shopping-mall hide-and-seek at night; a 10-million-ball pit; go-kart + water-balloon family battle vs CHAOS CREW on a race track;
private island giveaway by helicopter; THE MAZE finale: giant foam maze in a stadium, slime pits, rolling giant balls, a 20 m
tower with a trapdoor over a slime pool, 100M counter on a stadium screen. Ending: park with a duck pond, no cameras.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: tension, panic. Stadium maze finale, tower, trapdoor under Mia, Dad's finger over a red button, 100M counter.
("c01", "c01_n1", "N", "You are six months old. You're on top of a twenty meter tower, in the middle of a giant maze, live, in front of a hundred million people."),
("c01", "c01_n2", "N", "Under your sister's feet, there's a trapdoor. Under the trapdoor, a pool of green slime. And your dad's finger is on the button."),
("c01", "c01_n3", "N", "In ten seconds, he's going to press it. And break her heart. You're the only one who can stop him. But you can't talk. Because six months ago, you weren't a baby. You were the guy who edited his videos."),
# c02 OLD LIFE — EMO: exhaustion, bitterness. Sam's editing room at 2 a.m., three monitors full of explosions, phone buzzing "Mom".
("c02", "c02_n1", "N", "Your name was Sam. You edited MAXIMUM, the biggest channel on Earth. Last to leave the circle. A hundred people in a giant hamster wheel. I built a real city out of cardboard. Nine hundred videos. Your name was never in a single one."),
("c02", "c02_n2", "N", "Your mom called every Sunday. You always said the same thing."),
("c02", "c02_sam1", "SAM", "After this edit, Mom. I promise."),
("c02", "c02_n3", "N", "At two in the morning, an email. You're fired. The explosion in the thumbnail wasn't big enough. You put your head down on the keyboard. Just for a second."),
# c03 REBORN — EMO: confusion, panic, comedy. Delivery room, a drone camera buzzing over you, Dad in a black hoodie with a camera.
("c03", "c03_n1", "N", "Then there's a bright light. A buzzing drone. And a giant face with a beard."),
("c03", "c03_dad1", "DAD", "Leo! Welcome to the channel! Your first challenge starts tomorrow!"),
("c03", "c03_n2", "N", "You know that voice. You edited it for three years. You try to say, I'm Sam. It comes out as gaaa. He's your dad now."),
# c04 FIRST CHALLENGE — EMO: comedy, triumph. A giant bedroom with 100 beds, adults in pajamas, $100,000 on a pillow.
("c04", "c04_dad2", "DAD", "Last one to fall asleep wins a hundred thousand dollars! A hundred adults versus one baby!"),
("c04", "c04_n1", "N", "Everybody laughs. Babies sleep twenty hours a day. But you're not a baby. You pulled all-nighters for three years. Hour twelve, the adults drop like flies. A pro gamer starts snoring on the floor."),
("c04", "c04_n2", "N", "Hour thirty, it's just you and a marathon runner. You stare at her. She stares at you. Then you sing her a lullaby. Gaaa, gaaa. She's out in ten seconds. Fifty million views. Baby Leo hits five million subscribers in a week."),
# c05 THE GENIUS BABY — EMO: excitement, comedy; action montage. Night mall hide-and-seek, then the 10-million-ball pit.
("c05", "c05_n1", "N", "Dad can't believe it. Neither can the internet. So the challenges get bigger. Hide and seek in a closed shopping mall, at night, for a million dollars."),
("c05", "c05_n2", "N", "Dad carries you on his chest. And you know every camera angle he likes. You point. Behind the fountain. Inside the giant teddy bear. On the roof of the elevator. You find ninety nine people in forty minutes."),
("c05", "c05_dad3", "DAD", "My son is a genius! Thirty million subscribers!"),
("c05", "c05_n3", "N", "Then a pool with ten million plastic balls, and a golden key somewhere inside. Grown men dive in and get lost. You just sit on the edge and watch where the balls move funny. You crawl in once, and come out with the key in your mouth."),
# c06 THE RIVAL — EMO: competition, adrenaline, fun. Race track, go-karts, water balloons vs CHAOS CREW; Mia left holding a camera.
("c06", "c06_n1", "N", "Then a rival shows up. Rocco, from Chaos Crew. Twenty million subscribers, and very loud."),
("c06", "c06_rocco1", "ROCCO", "Family battle! Go-karts and water balloons! Loser deletes their channel!"),
("c06", "c06_n2", "N", "Dad drives. Mom throws. You plan. You've edited every Chaos Crew video too. Rocco always turns left at the second corner. You point right. Dad cuts through the tire wall. Mom hits Rocco with a balloon the size of a beanbag. MAXIMUM wins by one second."),
("c06", "c06_n3", "N", "Everybody's on the podium. Everybody except Mia. She was holding the camera."),
# c07 MIA — EMO: tenderness, loneliness, guilt. Hallway outside the studio, ON AIR light, comic in the trash, night at the crib.
("c07", "c07_n1", "N", "Your sister Mia is ten. She draws comics. Every day she waits outside the studio with her sketchbook."),
("c07", "c07_mia1", "MIA", "Dad, can I be in the next challenge?"),
("c07", "c07_dad4", "DAD", "Maybe next time, sweetie. We're live."),
("c07", "c07_n2", "N", "They're always live. That night you find her comic in the trash, under a box of diapers with your face on it. It's called Super Leo. It's about you. Later, she sits by your crib in the dark."),
("c07", "c07_mia2", "MIA", "You're lucky. When they look at you, they really look."),
("c07", "c07_n3", "N", "You know that feeling. It's how your mom sounded on Sundays, while you said after this edit."),
# c08 THE FIRST EDIT — EMO: determination, small win, slap. Cardboard castle challenge set; the comic on the castle gate; chat explodes.
("c08", "c08_n1", "N", "So you do the only thing you know. You edit. The next challenge is a cardboard castle war. At night, you crawl onto the set and tape Mia's comic right on the castle gate, in front of the main camera."),
("c08", "c08_n2", "N", "The chat goes crazy. Who drew this? We want more Super Leo! For five seconds, Mia is famous. Then Dad watches the replay."),
("c08", "c08_dad5", "DAD", "Cut that. It's off brand."),
# c09 BIGGER — EMO: glamour turning cold. Helicopter island giveaway, cameras in every room, Mom crying in the laundry room.
("c09", "c09_n1", "N", "Month five. Dad gives away a private island from a helicopter. A billion views. Forty staff. A camera in every room. Even the bathroom."),
("c09", "c09_n2", "N", "One night, you find Mom in the laundry room, crying into a towel. Tom, the manager, opens the door."),
("c09", "c09_tom1", "TOM", "Jenna, we need you in five. Big smile."),
("c09", "c09_n3", "N", "She wipes her eyes, and smiles. You know that smile. You used to cut it out of the bloopers."),
# c10 THE SCRIPT — EMO: fear, anger. Kitchen at night, the finale script on the table, you read page four.
("c10", "c10_n1", "N", "Then you see the script for the hundred million special. The Maze. A hundred families. One winner. And you can read. Nobody knows that. Page four."),
("c10", "c10_n2", "N", "At the top of the tower, Dad presses the trapdoor under Mia. Splash. Then, live, he tells her she's off the channel. Forever. The camera zooms in on her face. Real tears. Two hundred million views. It says that, right there. Real tears."),
# c11 THE MAZE — EMO: action, thrill, rising dread. Stadium foam maze, slime pits, rolling giant balls, other families, the tower.
("c11", "c11_n1", "N", "Finale night. A stadium. A maze as big as a town. Giant rolling balls. Walls that move. Ninety nine families go in, screaming."),
("c11", "c11_n2", "N", "You ride on Dad's chest, and you guide him. Left. Duck. Jump. A wall slams shut behind Rocco's team. A giant ball knocks a family into the slime. Mia runs next to you, laughing. She thinks this is her first show."),
("c11", "c11_n3", "N", "You reach the tower first. Twenty meters up, the whole stadium below you. A hundred million on the screen. Mia stands on a red square. Dad's hand moves to the button."),
# c12 STOP — EMO: suspense, struggle, silence, release. Tower top, first steps, microphone, REC light goes dark.
("c12", "c12_dad6", "DAD", "Mia, sweetie, I have some big news."),
("c12", "c12_n1", "N", "You do everything. You throw your bottle. Somebody catches it. You scream. They turn up the music. And then you stand up. You've never stood up before. One step. Two. The whole chat stops. Three steps, along the beam, all the way to Dad's microphone."),
("c12", "c12_leo1", "LEO", "Stop."),
("c12", "c12_n2", "N", "A hundred million people go silent. Then your second word. You've been practicing it at night."),
("c12", "c12_leo2", "LEO", "Mia."),
("c12", "c12_n3", "N", "Dad looks at the script in his hand. Then at Mia, standing on a trapdoor. He takes his hand off the button. And he turns the camera off. The red light goes dark."),
("c12", "c12_dad7", "DAD", "I'm sorry, Mia. Show me your comic. All of it."),
# c13 RESOLUTION — EMO: warm peace, humor, mirror to Sam's mom. Last video, park + duck pond, no cameras; Grandma calls.
("c13", "c13_n1", "N", "MAXIMUM posts one last video. No challenge. Just Dad, reading Super Leo out loud. Mia drew the thumbnail. It gets more views than the island."),
("c13", "c13_n2", "N", "On Saturdays, you go to the park. No cameras. Dad learns to change a diaper off camera. It's a disaster. Nobody sees it, and everybody laughs. Even Rocco sends a card."),
("c13", "c13_n3", "N", "On Sunday, Grandma calls. Mom picks up on the first ring. She doesn't say after this edit. She says, come over. And you think about another mom, in another life, who called every Sunday."),
("c13", "c13_mia3", "MIA", "Leo, wanna be in my comic?"),
("c13", "c13_n4", "N", "So, would you want to be born famous? Or into a family that knows when to turn the camera off?"),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "DAD": dict(ref="brock.wav", exag=.7), "MOM": dict(ref="mom.wav", exag=.6),
          "MIA": dict(ref="lily.wav", exag=.65, fx="kid"), "SAM": dict(ref="max.wav", exag=.55), "TOM": dict(ref="news.wav", exag=.55),
          "LEO": dict(ref="lily.wav", exag=.5, fx="kid"), "ROCCO": dict(ref="kai.wav", exag=.75)}

LINE_TEMPO = {}

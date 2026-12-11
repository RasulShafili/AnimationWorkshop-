"""What If You Were Reborn as a Famous YouTuber's Baby? — IFNation house format (story-longform). Script v1, 2026-12-11.
Target 7–8 min (~1,100 words), film scenes with real emotions (owner rules: emotional-film-scenes, next-video-plan),
a new big change every 60–90 s, ending promised in the intro, no synth music at start/end.
RULES OF THE WORLD (never explained on screen):
 1. You (SAM, 24, video editor) fell asleep at your desk and woke up as the newborn son of the YouTuber you edited for.
    You keep every memory. You can understand and read everything, but a baby's body: no words until the climax.
 2. The baby channel "Baby Leo" has its own subscriber counter — shown on phones/screens in every chapter (the visible number).
 3. Nobody ever finds out who the baby really is.
Numbers: Dad 80M subs at the start; birth video 50M views in a day; Baby Leo 1M (day 2) → 30M (month 2) → 100M (live, month 6).
Cast: YOU / LEO (baby, glossy ball head, brown curl on top, YELLOW onesie with a pacifier logo — as in the thumbnail),
SAM (you before: 24, tired, grey hoodie, headphones), DAD = "MAX" / channel "MAXIMUM" (brown swept hair, brown beard, BLACK hoodie,
vlog camera with red REC light — exactly as in the thumbnail; never name or imitate a real YouTuber), MOM = JENNA (kind, tired,
ponytail, teal cardigan), MIA (10, big sister, PURPLE hoodie, two braids, sketchbook + markers), GRANDMA RUTH (Mom's mom, cardigan),
TOM (Dad's manager, headset, tablet), STAFF + camera crew, CHAT (on-screen comments only).
Heart objects: Mia's comic "SUPER LEO" (c06 → c07 → c11 → c12) and Dad's camera REC light (on everywhere → OFF in c11).
Places: Sam's tiny editing room at night (3 monitors, cold pizza), hospital delivery room with 4 cameras, the MAXIMUM mansion
(nursery with a phone on the crib, giant studio with ring lights + subscriber wall counter, kitchen, stairs outside the studio,
laundry room), park with a duck pond (ending, no cameras).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: tension, panic; the live stage, 100M counter, Mia on a stool, you in a high chair.
("c01", "c01_n1", "N", "You are six months old. You have a hundred million subscribers. And in ten seconds, live, in front of the whole world, your dad is going to break your sister's heart."),
("c01", "c01_n2", "N", "You're the only one who knows. You're the only one who can stop it. There's just one problem. You can't talk."),
("c01", "c01_n3", "N", "Because six months ago, you weren't a baby. You were the guy who edited his videos."),
# c02 OLD LIFE — EMO: exhaustion, bitterness, loneliness. Sam's editing room at 2 a.m., phone buzzing "Mom", ignored.
("c02", "c02_n1", "N", "Your name was Sam. For three years, you edited every video on MAXIMUM, the biggest channel on Earth. Nine hundred videos. Fourteen hours a day. Your name was never in a single one."),
("c02", "c02_n2", "N", "Your mom called every Sunday. You always said the same thing."),
("c02", "c02_sam1", "SAM", "After this edit, Mom. I promise."),
("c02", "c02_n3", "N", "At two in the morning, an email. You're fired. The thumbnail was two percent less red than he wanted. You put your head down on the keyboard. Just for a second."),
# c03 REBORN — EMO: confusion → panic → comedy. Delivery room, bright lights, 4 cameras, Dad's giant bearded face.
("c03", "c03_n1", "N", "Then there's a bright light. A doctor. And a giant face with a beard, a camera, and a very loud voice."),
("c03", "c03_dad1", "DAD", "Say hi to the vlog, buddy! Smash that like button!"),
("c03", "c03_n2", "N", "You know that voice. You edited that voice for three years. You try to say, I'm Sam. It comes out as gaaa. He's your dad now. And there are four cameras in the room."),
# c04 THE NUMBER — EMO: shock, then smug delight. Nursery, phone on the crib, counter climbing.
("c04", "c04_n1", "N", "Your birth video is called MY SON IS HERE, emotional. Fifty million views in one day. On day two, somebody makes you your own channel. Baby Leo. One million subscribers before your first bath."),
("c04", "c04_n2", "N", "And you realize something. Nobody in this house knows more about views than you do."),
# c05 THE EDITOR BABY — EMO: comedy, triumph; montage. Kitchen table with 3 thumbnails, studio, mukbang, toy brand.
("c05", "c05_n1", "N", "Dad holds up three thumbnails. You push two off the table and grab the third one. Ninety million views."),
("c05", "c05_dad2", "DAD", "Leo picked it! My son is a genius!"),
("c05", "c05_n2", "N", "So you keep going. You knock the boring intro script into the bathtub. You cry at exactly the right second. Baby eats a lemon. Baby unboxes a golden car. Baby gets his own toy line. Thirty million subscribers. You can't even sit up yet."),
("c05", "c05_n3", "N", "In your old life, nobody knew your name. Now there's a balloon of your face over Times Square."),
# c06 MIA — EMO: tenderness, loneliness, guilt. Stairs outside the studio, ON AIR light, her comic in the trash.
("c06", "c06_n1", "N", "But there's somebody you didn't see at first. Your sister, Mia. She's ten. She draws comics. Every day she waits outside the studio door with her sketchbook."),
("c06", "c06_mia1", "MIA", "Dad, I finished the new page. Can I show you?"),
("c06", "c06_dad3", "DAD", "Not now, sweetie. We're live."),
("c06", "c06_n2", "N", "They're always live. That night, you see her comic in the trash, under a box of diapers with your face on it. She made it about you. It's called Super Leo."),
("c06", "c06_n3", "N", "Later, she sits next to your crib in the dark."),
("c06", "c06_mia2", "MIA", "You're lucky. When they look at you, they really look."),
# c07 THE FIRST EDIT — EMO: memory pain, then determination, small win, then a slap. Night crawl, studio, chat, Dad cuts it.
("c07", "c07_n1", "N", "You know that feeling. It's how your mom sounded on Sundays, on the phone, while you said after this edit. And now your mom doesn't call anymore. Because you're not Sam anymore."),
("c07", "c07_n2", "N", "So you do the only thing you know. You edit. At night, you crawl out of the crib, drag her comic across the hall, and leave it on the set, right in front of the camera."),
("c07", "c07_n3", "N", "The next morning, the chat goes crazy. Who drew this? We want more Super Leo! For five seconds, Mia is famous. Then Dad watches the replay."),
("c07", "c07_dad4", "DAD", "Cut that. It's off brand."),
# c08 BIGGER — EMO: glamour turning cold; Mom crying in the laundry room; cameras everywhere.
("c08", "c08_n1", "N", "Month five. A billion views. A bigger house, forty staff, and a camera in every room. Even the bathroom. Dad forgets your birthday party is a party. He calls it an episode."),
("c08", "c08_n2", "N", "One night, you find Mom in the laundry room, crying quietly into a towel. Tom, the manager, opens the door."),
("c08", "c08_tom1", "TOM", "Jenna, we need you in five. Big smile."),
("c08", "c08_n3", "N", "She wipes her eyes, and smiles. You know that smile. You used to edit it out of the bloopers."),
# c09 THE SCRIPT — EMO: fear, anger. Kitchen at night, the show script on the table, you read it.
("c09", "c09_n1", "N", "Then you see the script for the hundred million special. You can read. Nobody knows that. Page four. The biggest prank ever."),
("c09", "c09_n2", "N", "Dad will tell Mia, live, that the family is moving to Dubai. Without her. She stays with Grandma. Then the camera zooms in on her face. Real tears. Two hundred million views, easy. It says that, right there. Real tears."),
("c09", "c09_n3", "N", "You've cut a thousand fake pranks. This one isn't fake for Mia."),
# c10 LIVE — EMO: suspense, struggle, silence; first steps, first word. Giant studio, 100M counter, chat wall.
("c10", "c10_n1", "N", "The show starts. A hundred million people. Confetti. Mia sits on a stool, smiling, because Dad said she gets to be on the show for the first time."),
("c10", "c10_n2", "N", "You do everything. You throw your bottle at the camera. Somebody catches it. You scream. They turn up the music. You pull a cable. A guy plugs it back in."),
("c10", "c10_dad5", "DAD", "Mia, sweetie, we have some big news."),
("c10", "c10_n3", "N", "Her smile starts to shake. And you stand up. You've never stood up before. One step. Two. The whole chat stops. Three steps, across the stage, all the way to Dad's microphone."),
("c10", "c10_n4", "N", "You grab it with both hands. And you say your first word ever."),
("c10", "c10_leo1", "LEO", "Stop."),
("c10", "c10_n5", "N", "A hundred million people go silent. Then you say your second word. You've been practicing it at night."),
("c10", "c10_leo2", "LEO", "Mia."),
# c11 THE CAMERA GOES OFF — EMO: shame, release, tears, family hug.
("c11", "c11_n1", "N", "Dad looks at the chat. Then at the script in his hand. Then at Mia. For the first time, he's not looking at a screen. He's looking at his daughter."),
("c11", "c11_n2", "N", "He reaches for the camera, and he turns it off. The red light goes dark. Somewhere, Tom is yelling. Dad doesn't hear him."),
("c11", "c11_dad6", "DAD", "I'm sorry, Mia. I'm so sorry. Show me your comic. All of it."),
("c11", "c11_n3", "N", "She shows him all of it. Forty pages. He reads every one, on the floor of the studio, with you on his lap and Mom's head on his shoulder. Nobody films it. It's the best thing that ever happened in that room."),
# c12 RESOLUTION — EMO: warm peace, humor, a mirror to Sam's mom. Park, duck pond, no cameras; Grandma Ruth visits.
("c12", "c12_n1", "N", "MAXIMUM posts one last video. Dad reads Super Leo out loud. Mia drew the thumbnail. Then the channel goes quiet."),
("c12", "c12_n2", "N", "On Saturdays, you go to the park. No cameras. Dad learns to change a diaper off camera. It's a disaster. Nobody sees it, and everybody laughs."),
("c12", "c12_n3", "N", "On Sunday, Grandma Ruth calls. Mom picks up on the first ring. She doesn't say after this edit. She says, come over. And you think about another mom, in another life, who called every Sunday."),
("c12", "c12_n4", "N", "Mia draws a new comic about a baby who used to be an editor. Nobody believes it. She doesn't care."),
("c12", "c12_mia3", "MIA", "It's my best one."),
("c12", "c12_n5", "N", "So, would you want to be born famous? Or would you rather be born into a family that turns the camera off?"),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "DAD": dict(ref="brock.wav", exag=.7), "MOM": dict(ref="mom.wav", exag=.6),
          "MIA": dict(ref="lily.wav", exag=.65, fx="kid"), "SAM": dict(ref="max.wav", exag=.55), "TOM": dict(ref="news.wav", exag=.55),
          "LEO": dict(ref="lily.wav", exag=.5, fx="kid")}

LINE_TEMPO = {}

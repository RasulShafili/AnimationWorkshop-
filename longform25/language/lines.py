"""What If You Were Born Understanding Every Language? — IFNation house format (story-longform). Script v1, 2026-12-14.
Target ~8:00 (≈1,300 words at 163 wpm). Outline approved by owner 2026-12-14 (narrator-led, dialogue ~12–15 %).
RULES OF THE WORLD (never explained on screen):
 1. Ben understands and speaks every human language perfectly, and understands animals (dog, prairie dogs, whales).
 2. He cannot give the power or teach it — others must learn the slow way (Leo's refusal + Greek payoff).
FOREIGN LINES: voiced in that language (Kokoro jf_* for Japanese, Italian/Greek voices if available, else bubble text only),
the English meaning shown in the speech bubble. Animal lines: real bark/call SFX + English bubble, Biscuit voice = small deadpan.
Cast: YOU = BEN (12, BLUE hoodie, house hero), MIA (6, little sister, yellow hoodie, pigtails), LEO (12, best friend, green
hoodie, curly hair, always has a backpack), MOM (teal cardigan), DAD (grey sweater), BISCUIT (beagle), GRANDMA ELENI (Leo's
grandma, Greek, black shawl, video calls), MRS. TANAKA (Japanese mom, airport), KENJI (her boy, 5), AMELIE (12, new girl from Paris, lilac hoodie, light skin, bob hair + hair clip — innocent crush, thumbnail girl), MARCO + GIULIA (Italian
couple), REPORTER (red blazer), crowds.
Heart object: Grandma Eleni's handwritten GREEK LETTER to Leo (cream envelope, blue stamp) — c03 plant (Leo refuses Ben's
reading) → c06 falls out of Leo's backpack when he storms off → c09 Leo reads it himself: "Wherever you are, you are my home."
Mia's line "I'm the moon!" — c04 plant → c06 empty seat → c09 front row.
Big images (new set every 60–90 s): airport hall; baby flashback kitchen; school French test; zoo prairie dogs; hospital ER;
TV studio / news; mall livestream + Italian restaurant; classroom blow-up; embassy dinner vs school stage split; birthday
porch at night; harbor whale rescue with 12,000 people + low-tide countdown; resolution montage; airport mirror.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: panic → awe → dread. Airport hall, 400 travellers, departure board. Mrs. Tanaka screams in Japanese,
# nobody stops. Ben answers in Japanese; Leo drops his slushie (blue splash). Freeze frame + rewind whoosh at the end.
("c01", "c01_n1", "N", "You're in the busiest airport in the country, and a woman is screaming in Japanese."),
("c01", "c01_n2", "N", "Her little boy is gone. Four hundred people walk past her. Nobody understands a word."),
("c01", "c01_n3", "N", "Except you."),
("c01", "c01_b1", "BEN", "Gate twelve. Blue backpack."),  # spoken in Japanese: 十二番ゲート。青いリュック。
("c01", "c01_n4", "N", "You say it in perfect Japanese. You've never had a single lesson. She runs. Her son is at gate twelve, eating a pretzel."),
("c01", "c01_n5", "N", "Your best friend Leo drops his slushie."),
("c01", "c01_l1", "LEO", "Since when do you speak Japanese?"),
("c01", "c01_b2", "BEN", "Since always."),
("c01", "c01_n6", "N", "You understand every language on Earth. Every single one. And this year, it will cost you your best friend, your family, and almost a whale's life."),
("c01", "c01_n7", "N", "Unless you can fix it with one sentence."),

# c02 ORIGIN — EMO: warm comedy. Baby flashback in the family kitchen: baby Ben in a high chair answers the delivery man.
# Real fact #1 (Kuhl): babies hear the sounds of every language until about ten months.
("c02", "c02_n1", "N", "Your name is Ben. You're twelve. And you were born this way."),
("c02", "c02_n2", "N", "Every baby on Earth can hear the sounds of every language. Around ten months old, most babies lose that. You never did."),
("c02", "c02_n3", "N", "At ten months, you corrected the delivery man's Chinese. Mom dropped the dumplings."),
("c02", "c02_n4", "N", "Your parents decided it was a phase. It's been twelve years."),

# c03 FUN 1 — EMO: playful, cocky. "At first, it's amazing." School French test, Mia + Biscuit at home, Leo's letter plant.
("c03", "c03_n1", "N", "And at first, it's amazing."),
("c03", "c03_n2", "N", "Madame Dubois gives a French test. You finish in four minutes. She checks it twice. Then she asks you to check hers."),
("c03", "c03_n3", "N", "Your dog Biscuit barks at the window every morning. You finally listen."),
("c03", "c03_d1", "BISCUIT", "Mailman. Mailman. MAILMAN."),
("c03", "c03_n4", "N", "Every day. Same three words."),
("c03", "c03_n5", "N", "Your little sister Mia is six. She talks in her sleep. Tonight she says, in perfect Swahili, that the cat stole her fries."),
("c03", "c03_n6", "N", "In the morning, the cat looks guilty."),
("c03", "c03_n7", "N", "A new girl, Amélie, moves here from Paris. At lunch, she whispers to her friend in French. She's sure nobody understands."),
("c03", "c03_a1", "AMELIE", "The boy in the blue hoodie is cute."),  # French: Le garçon au sweat bleu est mignon.
("c03", "c03_n7b", "N", "You choke on your milk. It comes out of your nose. She decides you're a little less cute."),
("c03", "c03_n8", "N", "Leo carries an old letter in his backpack. His grandma Eleni wrote it from Greece. Nobody in his family can read Greek."),
("c03", "c03_n9", "N", "He says he'll learn Greek someday. He's been saying that for three years."),
("c03", "c03_b1", "BEN", "Hey, Leo. Want me to read it for you?"),
("c03", "c03_l1", "LEO", "No. I want to read it myself."),
("c03", "c03_n10", "N", "He zips the backpack. You don't ask again."),

# c04 FUN 2 → BIGGER — EMO: wonder, then pride. Zoo prairie dogs (real fact #2), Mia's moon plant, hospital ER, news.
("c04", "c04_n1", "N", "At the zoo, you learn something real. Prairie dogs have different calls for a tall human, a short human, and the colour of their shirt."),
("c04", "c04_d1", "PRAIRIE", "Blue hoodie! Blue hoodie!"),
("c04", "c04_n2", "N", "You wave. He screams louder."),
("c04", "c04_n3", "N", "At home, Mia practices for her school play. She's the moon. She has one line."),
("c04", "c04_m1", "MIA", "I'm the moon!"),
("c04", "c04_n4", "N", "She says it forty times a night. You say it in your sleep. In eleven languages."),
("c04", "c04_n5", "N", "Then it gets bigger."),
("c04", "c04_n6", "N", "In March, a farmer from Mongolia collapses at the hospital. The doctors can't understand him. You're there for a sprained thumb."),
("c04", "c04_b1", "BEN", "He's allergic to penicillin."),
("c04", "c04_n7", "N", "The nurse puts the needle down. Very slowly."),
("c04", "c04_n8", "N", "By Monday, you're on the news. They call you the Translator Kid. Leo films everything and runs your channel."),
("c04", "c04_n9", "N", "There are about seven thousand languages on Earth. Almost half of them are dying. Scientists fly in an old man. He's one of the last speakers of his language."),
("c04", "c04_n10", "N", "Nobody has answered him in forty years. You answer him. He cries for an hour. So does the scientist."),
("c04", "c04_n10b", "N", "The scientist writes down every word. For the first time in forty years, his language has a future."),
("c04", "c04_n11", "N", "A company pays you five hundred dollars an hour. Your channel hits two million followers."),
("c04", "c04_n12", "N", "But nobody warned you about one thing. Not everybody wants to be understood."),

# c05 TURN (~40 %) — EMO: cocky fun → shock. Mall livestream, Italian restaurant window, Marco hides a ring in a tiramisu.
("c05", "c05_n1", "N", "In April, you go live from the mall. Two million people are watching."),
("c05", "c05_n1b", "N", "Leo isn't there. He's home with a Greek grammar book. So you go live without him."),
("c05", "c05_n2", "N", "At the next table, an Italian man whispers to the waiter. You lean into the mic."),
("c05", "c05_b1", "BEN", "Ring's in the tiramisu."),
("c05", "c05_n3", "N", "The chat explodes. Laughing faces fly up the screen. The woman reads it on her phone."),
("c05", "c05_g1", "GIULIA", "You told the internet first?"),  # Italian: Prima l'hai detto a internet?
("c05", "c05_n4", "N", "She walks out. Marco sits alone with the tiramisu. Your clip gets nine million views."),
("c05", "c05_n5", "N", "You laugh too. For about four seconds."),

# c06 COST — EMO: guilt, denial, cold. Wave 1 (friend): Grandma Eleni's video call; classroom blow-up; the letter falls out.
# Wave 2 (family): embassy dinner vs Mia's empty seat (split screen); Dad at the door. Ben lies twice.
("c06", "c06_n1", "N", "In May, Leo's grandma calls him on video. Leo can't understand her. So you take the phone."),
("c06", "c06_e1", "ELENI", "His family moves to Athens in June. Don't tell him. His mother will."),  # Greek
("c06", "c06_n2", "N", "You promise. Then you go live at school, and someone asks about Leo."),
("c06", "c06_b1", "BEN", "He's moving to Greece."),
("c06", "c06_n3", "N", "Thirty kids turn around. Leo is standing in the door."),
("c06", "c06_l1", "LEO", "You told everyone before my mom told me?"),
("c06", "c06_n4", "N", "He storms out. The old letter falls out of his backpack. He doesn't come back for it."),
("c06", "c06_n5", "N", "You tell everyone the stream cut your words. It didn't."),
("c06", "c06_n6", "N", "Leo stops running your channel. You hire a team. Grown-ups. They never laugh."),
("c06", "c06_n6b", "N", "At lunch, you sit alone. Leo sits with the kids from Greek club. They're still on page one."),
("c06", "c06_n7", "N", "In June, two ministers need a translator at a fancy dinner. It's the same night as Mia's play."),
("c06", "c06_b2", "BEN", "I'll come next time."),
("c06", "c06_n8", "N", "There is no next time. On stage, Mia looks at one empty seat in the front row."),
("c06", "c06_m1", "MIA", "I'm the moon."),
("c06", "c06_n9", "N", "She says it very quietly. Mom sends you a photo. You reply with one word: busy."),
("c06", "c06_n10", "N", "When you get home, Dad is waiting at the door."),
("c06", "c06_d2", "DAD", "You understand every language, Ben. But you stopped listening."),

# c07 LOW POINT (~70 %) — EMO: lonely, quiet, one sad joke. Birthday at night on the porch, cake, two million followers, 0 guests.
("c07", "c07_n1", "N", "In July, you turn thirteen. Two million people say happy birthday. Nobody comes."),
("c07", "c07_n2", "N", "You sit on the porch with a cake and thirteen candles. Mia's door is closed. Leo's house has boxes in every window."),
("c07", "c07_n2b", "N", "Your phone buzzes. A toothpaste company wants you to translate their ad. You don't answer."),
("c07", "c07_n3", "N", "Biscuit sits next to you."),
("c07", "c07_d1", "BISCUIT", "Everyone's mad at you. Can I have cake?"),
("c07", "c07_n4", "N", "You give him the whole thing. In your pocket, you still have Leo's letter. You never opened it."),

# c08 CLIMAX (75–90 %) — EMO: tension → triumph → relief. Harbor, humpback mother + calf trapped behind fishing nets,
# 12,000 on the pier, live news with LOW TIDE countdown, 2 hours left. Real fact #3: humpback songs carry for kilometres
# underwater. Ben gives up the cameras; Leo (fisherman's son, knows the boats) steers the boat; the calf follows the bell.
("c08", "c08_n1", "N", "Then, in August, a humpback whale and her calf swim into the harbor. The tide is going out. In two hours, the water will be too low."),
("c08", "c08_n2", "N", "Twelve thousand people crowd the pier. Every news channel is live. And they all call the Translator Kid."),
("c08", "c08_n3", "N", "A whale's song can carry for kilometres underwater. You put your ear to the boat, and you hear her."),
("c08", "c08_w1", "WHALE", "My baby is stuck behind the nets. I won't leave without her."),
("c08", "c08_n4", "N", "Someone has to drive a boat between the nets and ring a bell, so the calf can follow the sound. Only one kid knows every rope in this harbor."),
("c08", "c08_n5", "N", "The reporter pushes a microphone at your face. Two million people wait for the Translator Kid to save the day."),
("c08", "c08_b1", "BEN", "Turn the cameras off."),
("c08", "c08_n6", "N", "You run down the pier to the last house with boxes in the windows. Leo opens the door."),
("c08", "c08_b2", "BEN", "I'm sorry. I lied. I need you."),
("c08", "c08_n7", "N", "Leo looks at you for a long time. Then he grabs his dad's keys."),
("c08", "c08_n8", "N", "Leo steers through the nets. You ring the bell. Ninety minutes left. Sixty. Thirty."),
("c08", "c08_n8b", "N", "But the calf is scared. She won't move. So you lean over the side and sing to her, the way her mother does."),
("c08", "c08_n9", "N", "The calf turns. She follows the bell. She swims out under the boat, and her mother sings so loud the pier shakes."),
("c08", "c08_n10", "N", "Twelve thousand people cheer. No camera saw who did it. You don't care."),
("c08", "c08_b3", "BEN", "Thank you."),  # said in Greek first: Ευχαριστώ.
("c08", "c08_l1", "LEO", "Speak English, idiot."),

# c09 RESOLUTION — EMO: warm, funny, earned. "Now…" montage, each repair one sentence, then the letter payoff.
("c09", "c09_n1", "N", "Now, things are different."),
("c09", "c09_n2", "N", "You found Marco and Giulia. He proposed again, on a boat. She said yes in Italian. You didn't translate it."),
("c09", "c09_n3", "N", "Mia did one more show, just for you, in the living room. You sat in the front row."),
("c09", "c09_m1", "MIA", "I'm the moon!"),
("c09", "c09_n4", "N", "Biscuit still says the same three words every morning."),
("c09", "c09_n4b", "N", "Amélie whispers something in French when you walk by. You understand every word. You just smile."),
("c09", "c09_n4c", "N", "Mia still says she's the moon. Now she says it in Swahili. You taught her."),
("c09", "c09_n5", "N", "You deleted the channel. The Translator Kid only works for free now, and only on weekends."),
("c09", "c09_n6", "N", "And Leo's family didn't move to Athens. Grandma Eleni moved here instead. You gave Leo his letter back. You never opened it."),
("c09", "c09_n7", "N", "Every night, you teach him Greek. The slow way. Five months later, he reads it out loud, by himself."),
("c09", "c09_l1", "LEO", "Wherever you are, you are my home."),

# c10 MIRROR — airport hall again, same angle as c01; a lost girl cries in Greek; Leo answers first, clumsy but right.
("c10", "c10_n1", "N", "A year later, you're back at the airport. A little girl is crying in Greek."),
("c10", "c10_n2", "N", "You open your mouth. But Leo answers first. His Greek is slow, and a little wrong. She understands him anyway."),
("c10", "c10_n2b", "N", "You don't say a word. For once, you just listen."),
("c10", "c10_n3", "N", "So would you want to understand every language?"),
]

if __name__ == "__main__":
    import re
    w = sum(len(re.findall(r"[\w'’-]+", t)) for *_, t in L)
    d = sum(len(re.findall(r"[\w'’-]+", t)) for _, _, s, t in L if s != "N")
    print(f"lines {len(L)}  words {w}  dialogue {d} ({100*d/w:.1f} %)  est {w/163:.1f} min")
    for _, i, s, t in L:
        if s == "BEN" and i < "c08" and len(t.split()) > 5: print("HERO >5 words before climax:", i, t)

# Foreign/animal lines are voiced in ENGLISH (the viewer hears what Ben hears); the bubble shows the original language small above.
VOICES = {"N": dict(ref="narrator.wav", exag=.6), "BEN": dict(ref="max.wav", exag=.7), "LEO": dict(ref="kai.wav", exag=.6),
          "MIA": dict(ref="lily.wav", exag=.7, fx="kid"), "AMELIE": dict(ref="zia.wav", exag=.6), "MOM": dict(ref="mom.wav", exag=.6),
          "DAD": dict(ref="doctor.wav", exag=.6), "ELENI": dict(ref="mom.wav", exag=.55, fx="old"), "GIULIA": dict(ref="nova.wav", exag=.7),
          "BISCUIT": dict(ref="danny.wav", exag=.5), "PRAIRIE": dict(ref="lily.wav", exag=.9, fx="kid"), "WHALE": dict(ref="mom.wav", exag=.45)}
LINE_TEMPO = {"c08_w1": .85, "c03_d1": .9}

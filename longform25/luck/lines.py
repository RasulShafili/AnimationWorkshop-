"""What If Your Luck Doubled Every Day? — IFNation house format (story-longform), 2.5D look (owner 2026-12-13:
"2.5D amma detallı və az xətalı"). Script v1, 2026-12-13. Target 8:30–9:00 (~1,400 words). Outline v2 approved by owner.
RULES OF THE WORLD (never explained on screen):
 1. Day 1 your luck is 2x normal. It doubles every midnight. Day 10 = 1,024x · Day 20 ≈ 1 million x · Day 30 ≈ 1 billion x.
 2. Luck is not created — it is TAKEN from the people near you (revealed at the turn, ~40 %).
 3. Luck can be GIVEN away once, through something made with love (Lily's paper clover) — only discovered in the climax.
THE NUMBER (in-world only, never a caption): Jay's spiral notebook (coin-flip tally + graph), lottery screen, TV scoreboard
"LUCK METER" on the show, news lower-third, stock-market wall, wall calendar with red X's.
Cast: YOU = BEN (12, BLUE hoodie — house hero, nobody else wears blue), LILY (7, little sister, red hoodie, two puffs),
JAY (12, best friend, green hoodie, glasses, math nerd, spiral notebook), MOM (teal cardigan), DAD (grey sweater),
HOST (gold jacket, TV show), MR. VANCE (silver suit, slick hair, rich villain), crowds, luck tourists, firefighters.
Heart object: Lily's hand-drawn PAPER CLOVER (one leaf too big) — c02 plant → c06 in Ben's pocket → c10 taped, slid under
the garage door → c11 luck poured into it, Jay throws it → c12 framed above Lily's bed.
Big images (new set every 60–90 s): main street disaster hook; kitchen coin flip; bedroom teddy-bear zoo; schoolyard pigeons;
classroom test; soccer field; gas station + lottery TV; luck-tourist crowd outside the house; live TV studio with ladder,
mirror, 13 black cats; hospital/park bike crash; stock-market floor with Mr. Vance; garage birthday at night;
city fair in a storm with a broken Ferris wheel; family birthday mirror.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: awe, deadpan calm, then dread. Day 30 morning, main street. A truck with smoking brakes slides at you,
# a piano drops from a 10th-floor window, lightning hits a lamp post — all miss you by an inch. You keep eating ice cream.
# Freeze frame + rewind whoosh on "Thirty days ago".
("c01", "c01_n1", "N", "A truck loses its brakes and slides straight at you. A piano falls from the tenth floor. Lightning hits the street."),
("c01", "c01_n2", "N", "All three miss you by one inch. You don't even stop eating your ice cream."),
("c01", "c01_n3", "N", "Your luck is a billion times stronger than anyone's on Earth. And by tonight, it's going to destroy everyone you love."),
("c01", "c01_n4", "N", "Unless you can find a way to give it away. Thirty days ago, you were the unluckiest kid in your whole school."),
# c02 DAY 1–3 — EMO: comedy, curiosity, warmth. Kitchen morning (toast falls butter down), coin flip for the last pancake,
# Jay's notebook tally, night bedroom: Lily slides the paper clover under the door.
("c02", "c02_n1", "N", "Your name is Ben. You're twelve. When you drop toast, it lands butter side down. Every single time."),
("c02", "c02_n2", "N", "Then one morning, you flip a coin for the last pancake. Heads. You flip again. Heads."),
("c02", "c02_lily1", "LILY", "Cheater! Do it again!"),
("c02", "c02_n3", "N", "Your little sister Lily makes you flip it ten more times. Heads, every time. She eats the pancake anyway."),
("c02", "c02_n4", "N", "Your best friend Jay is a math nerd. He writes every flip in his notebook. On day two, the streak is twice as long. On day three, twice again."),
("c02", "c02_jay1", "JAY", "Your luck doubles. Every single day."),
("c02", "c02_n5", "N", "That night, Lily slides something under your door. A paper clover she drew herself. Four leaves. One is way too big."),
("c02", "c02_lily2", "LILY", "Now you have extra luck."),
("c02", "c02_n6", "N", "In real life, only about one clover in five thousand has four leaves. Lily's has four and a half."),
# c03 AT FIRST, DAY 7 — EMO: fun, jokes. Arcade claw machines, bedroom full of teddy bears, windy street with flying bills,
# schoolyard pigeons.
("c03", "c03_n1", "N", "At first, it's amazing. On day seven, your luck is a hundred and twenty eight times stronger. Every claw machine drops the prize."),
("c03", "c03_n2", "N", "You win so many teddy bears, your room looks like a zoo. Mom has to sleep with three of them. She doesn't complain."),
("c03", "c03_mom1", "MOM", "Goodnight, Mister Fluffy. Goodnight, Mister Fluffy Two."),
("c03", "c03_n3", "N", "A gust of wind blows a hundred-dollar bill into your hand. Then another one. Then a whole wallet. You give the wallet back. You're lucky, not a criminal."),
("c03", "c03_n4", "N", "A flock of pigeons flies over the schoolyard. Everybody gets hit except you. Jay gets hit twice."),
("c03", "c03_jay1", "JAY", "That's not luck. That's personal."),
# c04 DAY 10–14 — EMO: swagger, comedy, friendship. Classroom test, teacher with magnifying glass, green lights down the street,
# soccer field trick goal, Jay refuses the lucky hand before the science fair.
("c04", "c04_n1", "N", "On day ten, there's a math test. You didn't study. You don't even read the questions. You just guess. One hundred percent."),
("c04", "c04_n2", "N", "Your teacher checks the paper with a magnifying glass. Then she checks your sleeves."),
("c04", "c04_n3", "N", "Getting ten heads in a row should happen about once in a thousand tries. Jay's notebook says you could flip a hundred now."),
("c04", "c04_n4", "N", "Every light turns green when you walk up. In gym, you kick the ball with your eyes closed. It hits the post, the goalie's head, and goes in."),
("c04", "c04_n5", "N", "Before the science fair, you hold out your hand to Jay. Just one touch, for luck."),
("c04", "c04_jay1", "JAY", "No thanks. I want to win it myself."),
("c04", "c04_n6", "N", "He comes in second. He hugs his ribbon like a trophy. You don't really get why."),
# c05 DAY 20, THEN IT GETS BIGGER — EMO: explosive joy, chaos. Gas station ticket, living room TV draw, Dad faints,
# next morning a crowd of luck tourists outside the house, Lily with a cash jar.
("c05", "c05_n1", "N", "Then it gets bigger. On day twenty, you're a million times luckier than anyone alive. Dad buys one lottery ticket. He lets you pick the numbers."),
("c05", "c05_n2", "N", "The odds of winning the jackpot are one in two hundred and ninety two million. The TV shows the first number. Then the second. Then all six."),
("c05", "c05_dad1", "DAD", "We won. We WON!"),
("c05", "c05_n3", "N", "Dad faints on the kitchen floor. Mom faints on Dad."),
("c05", "c05_n4", "N", "The next morning, a hundred strangers are standing outside your house. Luck tourists. They all want to touch your hoodie."),
("c05", "c05_n5", "N", "A grandma rubs your head like a magic lamp. A man asks you to breathe on his lottery ticket. Lily starts charging a dollar a touch. By lunch, she has four hundred dollars."),
# c06 DAY 23, LIVE TV — EMO: showtime, then a sudden crack (cliffhanger). TV studio "The Unluckiest Day On Earth",
# audience, LIVE badge, ladder, mirror, 13 black cats, stage light rig above.
("c05", "c05_n6", "N", "News helicopters circle the roof. A scientist comes to test you. He flips a coin next to you a thousand times. He loses all one thousand. He asks to go home."),
("c06", "c06_n1", "N", "On day twenty three, a TV show invites you. It's called The Unluckiest Day On Earth. It's live, and ten million people are watching."),
("c06", "c06_host1", "HOST", "Ben! Walk under the ladder!"),
("c06", "c06_n2", "N", "You walk under the ladder. Confetti falls. You smash a mirror. There's a gold coin hidden in the frame."),
("c06", "c06_n3", "N", "Thirteen black cats cross your path. The last one is carrying the keys to a brand new car. The crowd goes wild."),
("c06", "c06_host2", "HOST", "Ten million people, folks! Is this kid even human?"),
("c06", "c06_n4", "N", "Then you hear a crack right above your head. A huge stage light snaps loose."),
# c07 TURN (~40 %) — EMO: shock, guilt, dread. Light misses you, lands on the host's foot, ambulance; night bedroom,
# Jay spreads notebooks: two identical graph lines.
("c07", "c07_n1", "N", "You step left without even thinking. The light misses you by an inch. It lands on the host's foot."),
("c07", "c07_n2", "N", "He leaves the studio in an ambulance, still smiling for the camera."),
("c07", "c07_n3", "N", "That night, Jay spreads his notebooks across your bed. One page is your luck. The other page is every accident that happened near you."),
("c07", "c07_n4", "N", "The two lines are exactly the same."),
("c07", "c07_jay1", "JAY", "Ben. It's not free."),
("c07", "c07_n5", "N", "Your luck doesn't come from nowhere. It comes from the people standing next to you. Every time you win, someone close to you loses."),
# c08 COST WAVE 1 — EMO: fear, guilt, hiding. Hill street, a runaway bike swerves around you into Jay; Jay in a cast.
("c08", "c08_n1", "N", "You tell yourself it's a coincidence. The next day, a bike with no rider rolls down the hill at you. At the last second, it turns. It hits Jay."),
("c08", "c08_n2", "N", "Jay's arm breaks in two places. He signs his own cast with his left hand. It just says, ow."),
("c08", "c08_jay1", "JAY", "It's not your fault."),
("c08", "c08_n3", "N", "But it is. And you don't tell anyone."),
# c09 COST WAVE 2 — EMO: worry, temptation, villain turn. Dad home early with a cardboard box; black car at night, Mr. Vance;
# stock-market floor (green for Vance, red for everyone else); news "BLACK TUESDAY"; newspaper "BAD LUCK BOY".
("c08", "c08_n4", "N", "So you try to keep away from everyone. You eat lunch alone on the roof. But luck doesn't care where you sit."),
("c08", "c08_n5", "N", "The lunch lady slips on a grape. The principal's car rolls into the pond. Everyone you pass gets a little more unlucky."),
("c09", "c09_n1", "N", "On day twenty five, Dad comes home early with a cardboard box. His company closed. He sits at the kitchen table and pretends he's fine."),
("c09", "c09_dad1", "DAD", "It's okay, buddy. We'll figure something out."),
("c09", "c09_n2", "N", "The lottery money is gone too. Strangers keep suing you for their bad luck. Every lawyer in the city wants a piece."),
("c09", "c09_n2b", "N", "Mom starts working double shifts. Lily stops asking for toys. At night, you hear your parents whisper about the house."),
("c09", "c09_n3", "N", "That night, a black car stops outside. A man in a silver suit steps out. His name is Mr. Vance. He owns half the city."),
("c09", "c09_vance1", "VANCE", "Stand next to me for one day. Your father gets a job for life."),
("c09", "c09_n4", "N", "So you go. You stand next to Mr. Vance on the stock market floor. Every stock he picks goes up. Every stock everyone else picks crashes."),
("c09", "c09_vance2", "VANCE", "Smile, kid. You're making history."),
("c09", "c09_n5", "N", "In one afternoon, he makes three billion dollars. Across the city, four hundred families lose their savings. Jay's mom is one of them."),
("c09", "c09_n6", "N", "The news calls it Black Tuesday. The newspapers call you something else. The Bad Luck Boy. You stop answering Jay's calls."),
# c10 LOW POINT (~70 %) — EMO: loneliness, grief, a small light. Day 29, your birthday, night garage, one candle on a cupcake,
# family singing behind the door (muffled), Lily slides the taped paper clover under the garage door.
("c10", "c10_n1", "N", "Day twenty nine is your birthday. You lock yourself in the garage. Every room you walk into, something breaks."),
("c10", "c10_n2", "N", "Mom's favorite vase. The TV. The stairs. Through the door, you hear your family singing happy birthday. You don't open it."),
("c10", "c10_n2b", "N", "Jay's notebook lies open on the workbench. Your line is almost off the top of the page."),
("c10", "c10_n3", "N", "You blow out one candle on a cupcake, alone. Then something slides under the door. Lily's paper clover. The big leaf is taped now."),
("c10", "c10_lily1", "LILY", "You can borrow my extra luck."),
# c11 CLIMAX (~75 %) — EMO: terror, decision, sacrifice, triumph. Day 30: morning hook callback, then night city fair in a storm,
# 10,000 people, live news with countdown, broken Ferris wheel, Lily in the top car, Jay with his cast, firefighters' ladder.
("c11", "c11_n1", "N", "Day thirty. A billion times luckier than anyone alive. That's the morning of the truck, the piano and the lightning."),
("c11", "c11_n2", "N", "In real life, your chance of being hit by lightning is about one in a million each year. Today, it hits everything around you."),
("c11", "c11_n3", "N", "Tonight is the city fair. Ten thousand people, live on every channel. Lily begged for one ride on the Ferris wheel."),
("c11", "c11_n4", "N", "You stay at the very edge of the fair, so you can't hurt anyone. But your luck is too big now. It's pulling the luck out of the whole fair at once."),
("c11", "c11_n5", "N", "The rides stop. The lights explode. A storm rolls in. And the Ferris wheel cracks. Lily's car swings at the very top."),
("c11", "c11_lily1", "LILY", "Ben! Help me!"),
("c11", "c11_n6", "N", "The wheel tilts. Ten thousand people scream. The news counts the seconds. The firefighters' ladder is too short."),
("c11", "c11_n7", "N", "You look at the paper clover in your hand. And finally, you understand. Luck can't be made. But maybe it can be given."),
("c11", "c11_ben1", "BEN", "Take it. All of it."),
("c11", "c11_n8", "N", "You press every bit of your luck into the clover. Every coin, every win, every day. Your hands go cold."),
("c11", "c11_n9", "N", "But you can't throw that high. Jay can. With his one good arm, he throws the clover up into the wind."),
("c11", "c11_jay1", "JAY", "Catch it, Lily!"),
("c11", "c11_n10", "N", "The wind carries it all the way up. It lands in Lily's hands. The last bolt snaps. And the car swings, slow and soft, right onto the firefighters' ladder."),
("c11", "c11_n11", "N", "Lily climbs down. Ten thousand people cheer. You're crying so hard, you don't hear any of it."),
# c12 RESOLUTION — EMO: relief, warmth, humor. "Now…" montage: toast butter-down, Jay's cast off, Vance's empty office,
# Dad's new job, framed clover above Lily's bed, birthday with everyone (kitchen, day).
("c12", "c12_n1", "N", "Now, your luck is normal. Your toast lands butter side down again. You've never been happier about toast."),
("c12", "c12_n2", "N", "Jay's cast comes off. You apologize for a whole hour. He makes you carry his books for a month. Fair."),
("c12", "c12_n3", "N", "Mr. Vance's luck runs out the next morning. All at once. The police would love to talk about Black Tuesday. The families get their money back."),
("c12", "c12_n4", "N", "Dad finds a new job he actually likes. And the paper clover hangs in a frame above Lily's bed."),
("c12", "c12_n5", "N", "One day late, you blow out your birthday candles again. This time, with everybody."),
# c13 MIRROR — EMO: playful, a wink. Same kitchen and coin as c02.
("c13", "c13_mom1", "MOM", "Happy birthday, lucky boy."),
("c13", "c13_n1", "N", "Then you flip a coin, just to check. Tails. You laugh so hard, Mom almost drops the cake."),
("c13", "c13_jay1", "JAY", "Fifty fifty. Like a normal person."),
("c13", "c13_n2", "N", "Lily picks up the coin and flips it. Heads. Heads. Heads. She looks at you and smiles."),
("c13", "c13_n3", "N", "So would you want your luck to double every day?"),
]

if __name__ == "__main__":
    import re
    w = sum(len(re.findall(r"[A-Za-z0-9']+", t)) for *_, t in L)
    d = sum(len(re.findall(r"[A-Za-z0-9']+", t)) for _, _, s, t in L if s != "N")
    print(f"{len(L)} lines, {w} words, dialogue {d} ({100*d/w:.0f} %), ~{w/158:.1f} min at 158 wpm")

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "BEN": dict(ref="max.wav", exag=.7), "JAY": dict(ref="kai.wav", exag=.6),
          "LILY": dict(ref="lily.wav", exag=.7, fx="kid"), "DAD": dict(ref="doctor.wav", exag=.65), "MOM": dict(ref="mom.wav", exag=.6),
          "HOST": dict(ref="host.wav", exag=.8), "VANCE": dict(ref="brock.wav", exag=.55)}
LINE_TEMPO = {}

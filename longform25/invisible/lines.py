"""What If You Were Invisible to Your Own Family? — IFNation house format (story-longform, ifnlib v2). Started 2026-12-09.
Owner decisions 2026-12-09: topic chosen from the STORY_STUDY list; length 12–14 min like grandma; hero hoodie BLUE (fixed).
RULES OF THE WORLD (never explained on screen):
 1. One morning Mom, Dad and Mia can't see, hear or feel Leo. Everyone else can see him. Cameras and microphones never
    record him. Biscuit the dog smells him and still follows him around.
 2. The family DOES see the objects he moves: a floating spoon, a door opening by itself.
 3. Every week they remember a little less of him: his photo fades, his room becomes "the guest room". Mia remembers the longest.
 4. It ends when someone in his family says his name and means it (Mia, at the climax).
Cast: LEO (you, 12→13, light skin, BLUE hoodie, short brown hair), THEO (12, best friend, medium-brown skin, curly hair,
ORANGE hoodie), MIA (7, sister, light skin, two bear-ear buns, PURPLE hoodie, carries her drawing "MY FAMILY"),
MOM (light skin, ponytail, RED cardigan-hoodie, nurse on night shifts), DAD (light-medium skin, beard, GREEN hoodie, glasses),
BISCUIT (golden dog), DR. GUS GRAVES (TV ghost hunter, tan skin, black coat, headlamp), REPORTER, HOST, CROWD.
Heart object: Mia's crayon drawing "MY FAMILY" on the fridge — four people, Leo with a giant head. Fades to three, redrawn at the climax.
Places: house (kitchen + dinner table, living room with piano, stairs, Leo's room → "guest room" → "Mister Maple's Room" museum),
school hallway + classroom, front lawn and street (news vans, crowd, T-shirt stand), Graves' TV set in the house at night,
Theo's front porch, the climax street at night with a giant countdown screen.
Real facts (sources go in the description): invisible gorilla study (about half the viewers missed the gorilla, Simons & Chabris 1999);
a dog's nose is 10,000–100,000x more sensitive than ours; infrasound around 19 Hz can make people feel uneasy (Tandy 1998);
the "door study" (about half the people didn't notice the stranger they were talking to had been swapped, Simons & Levin 1998).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open (0 %)
("c01", "c01_n1", "N", "You walk into the kitchen for dinner. Mom is setting the table. One plate for Dad. One for Mom. One for your little sister, Mia. That's three plates. There are four of you."),
("c01", "c01_leo1", "LEO", "Mom? Where's mine?"),
("c01", "c01_n2", "N", "She doesn't answer. She walks right through the spot where you're standing. Well, almost. You jump out of the way. Dad reaches for the salt, and his hand goes right past your face. Only Biscuit, your dog, stares straight at you and wags."),
("c01", "c01_n3", "N", "Since this morning, you are invisible. But only to your own family."),
# c02 at first, it's amazing (3 %)
("c02", "c02_n1", "N", "At first, it's amazing."),
("c02", "c02_n2", "N", "There are no more chores. Mom yells at the empty couch to do the dishes. Then she gives up and does them herself. You eat ice cream on the counter, right next to her. She sees a spoon floating. She decides she needs more sleep."),
("c02", "c02_n3", "N", "There's no bedtime anymore. At two in the morning, you're playing video games. Dad walks by for a glass of water. He sees a controller playing all by itself."),
("c02", "c02_dad1", "DAD", "Nope."),
("c02", "c02_n4", "N", "He goes back to bed."),
("c02", "c02_n5", "N", "At school, everybody sees you just fine. Your best friend Theo doesn't believe a word of it. So you walk him home."),
("c02", "c02_mom1", "MOM", "Hi, Theo! Is Leo with you?"),
("c02", "c02_n6", "N", "You're standing right next to him. Waving with both arms."),
("c02", "c02_theo1", "THEO", "He's right here, Mrs. Park."),
("c02", "c02_mom2", "MOM", "Ha! Very funny."),
("c02", "c02_n7", "N", "Theo drops his juice box."),
("c02", "c02_n8", "N", "Your sister Mia is seven, and she steals your stuff. Now you steal it back. Her dolls end up having a tea party on the ceiling fan. She tells everyone a ghost lives in the house. Nobody believes a seven year old. That's the rule."),
("c02", "c02_n9", "N", "Here's the weird part. Scientists once showed people a video of a basketball game. A man in a gorilla suit walked right through the middle. About half the people never saw him. Your family is just like that. A door opens by itself. Mom closes it and goes back to her phone."),
("c02", "c02_n10", "N", "Biscuit is the only one who's not fooled. A dog's nose is up to a hundred thousand times stronger than yours. He doesn't need to see you. He smells you. Now he sits next to you at every dinner. He's the only one who does."),
("c02", "c02_n11", "N", "On the fridge, there's a crayon drawing Mia made last year. It says, My Family. Four people. Mom, Dad, Mia, and you, in your blue hoodie, with a giant head. You decide that's a compliment."),
("c02", "c02_n12", "N", "And then, one night, you hear something you were never supposed to hear. Mom and Dad, talking about you."),
("c02", "c02_dad2", "DAD", "He's a good kid, you know."),
("c02", "c02_mom3", "MOM", "He's the best part of my day."),
("c02", "c02_n13", "N", "You're standing right behind them. Nobody has ever said that to your face."),
("c02", "c02_n14", "N", "You tell Theo this is the best thing that ever happened to you. Theo just shrugs."),
("c02", "c02_theo2", "THEO", "I'd never want it. I like my mom yelling at me."),
("c02", "c02_n15", "N", "You think he's crazy."),
("c02", "c02_n16", "N", "By day ten, you've skipped the dentist twice. You've eaten a whole cake that was meant for Dad's office party. Nobody has told you to wear a jacket even once. There's just one small thing. Your school photo on the fridge looks a little lighter. You figure it's the sun."),
# c03 then it gets bigger (22 %)
("c03", "c03_n1", "N", "Then it gets bigger."),
("c03", "c03_n2", "N", "One morning, Mom films your cereal bowl floating across the kitchen. Cameras can't see you either. So on her phone, it's just a bowl, flying. She posts it with three words. Our house is haunted."),
("c03", "c03_n3", "N", "By lunch it has four million views. By dinner, there are news vans on your lawn."),
("c03", "c03_n4", "N", "A reporter stops you on the sidewalk. She can see you just fine. She asks if you've ever seen the ghost. You say no. On TV, it looks like she's interviewing a hedge."),
("c03", "c03_n5", "N", "The internet gives the ghost a name. Mister Maple. Because you live on Maple Street."),
("c03", "c03_n6", "N", "And you decide to give the people a show. Every night at nine, you play one note on the piano. Two hundred people stand on the lawn to hear it. A week later, it's two thousand."),
("c03", "c03_n7", "N", "You spell words with fridge magnets. Hello. Boo. Pizza please. Dad orders pizza for the ghost. You eat the pizza. The internet loses its mind."),
("c03", "c03_n8", "N", "Dad starts selling T shirts. I saw Mister Maple. They sell out in an hour. Then a TV company pays forty thousand dollars to film in your living room."),
("c03", "c03_n9", "N", "Mom quits her night shifts at the hospital. For the first time in years, she sleeps until eight. You did that. Even if she'll never know."),
("c03", "c03_n10", "N", "Theo comes over less. Every time he does, the reporters ask him about the ghost. You make him lie."),
("c03", "c03_leo1", "LEO", "Just say nothing's here."),
("c03", "c03_n11", "N", "Then comes the biggest ghost hunter on TV. Doctor Gus Graves. Nine million subscribers. Headlamp. Long black coat. He says ghosts aren't real. He says it's just sound."),
("c03", "c03_graves1", "GRAVES", "A hum too low to hear makes people feel cold. And watched."),
("c03", "c03_n12", "N", "That part is actually true. Sound around nineteen beats a second can do that to people. Graves brings a machine that listens for it. It finds nothing. Because the ghost is you."),
("c03", "c03_n13", "N", "He's going to go live from your stairs at midnight. Fifty million people are going to watch. And one of them is going to get hurt."),
# c04 the turn (40 %)
("c04", "c04_n1", "N", "At midnight, Graves climbs a tall ladder to fix his camera on the stairs. You want him to scream on live TV. So you shake the ladder. Just a little."),
("c04", "c04_n2", "N", "He doesn't scream. He falls. Twelve feet, all the way down. His leg makes a sound you'll hear for the rest of your life."),
("c04", "c04_n3", "N", "On the floor, he looks right at you. He can see you. He's not family."),
("c04", "c04_graves2", "GRAVES", "There's a boy! A boy pushed me!"),
("c04", "c04_n4", "N", "But fifty million people are watching a video with no boy in it. By morning, Gus Graves is the man who lied on live TV. His show is canceled before his cast is dry."),
# c05 cost wave one: Theo (45 %)
("c05", "c05_n1", "N", "And then the internet starts looking for the boy."),
("c05", "c05_n2", "N", "They find old news footage of a kid walking into your house every day. A kid in an orange hoodie. Theo."),
("c05", "c05_n3", "N", "Overnight, Theo is the fake ghost. The boy who hurt Gus Graves. People wait outside his school to film him. His mom takes his phone. His bike gets egged."),
("c05", "c05_n4", "N", "You could fix it with one sentence. You could tell the reporters it was you. But if Mister Maple is a kid, the T shirts stop selling. The forty thousand dollars goes away. Mom goes back to night shifts."),
("c05", "c05_n5", "N", "So you say nothing. Theo knocks on your window that night."),
("c05", "c05_theo1", "THEO", "Just tell them. Please."),
("c05", "c05_leo1", "LEO", "I can't. Not yet."),
("c05", "c05_n6", "N", "Theo looks at you for a long time."),
("c05", "c05_theo2", "THEO", "You're a ghost to everybody now, Leo."),
("c05", "c05_n7", "N", "He doesn't come back the next day. Or the day after that."),
# c06 cost wave two: the family forgets (55 %)
("c06", "c06_n1", "N", "And at home, something is changing. Faster now."),
("c06", "c06_n2", "N", "On day forty, Mom calls your bedroom the guest room. On day forty five, she paints it white. On day fifty, Dad turns it into a museum. Mister Maple's Room. Twenty dollars a ticket."),
("c06", "c06_n3", "N", "Strangers walk through your room. They point at your bed and whisper. One of them asks you if you work here. You say yes."),
("c06", "c06_n4", "N", "There's a famous experiment. A stranger asks you for directions. Two men carry a door between you. Behind the door, the stranger is swapped for a different person. About half the people never notice. Your family isn't even noticing that you're gone."),
("c06", "c06_n5", "N", "Your school photo on the fridge is completely white now. Mom puts a pizza coupon over it."),
("c06", "c06_n6", "N", "On day sixty, Dad says it out loud at dinner."),
("c06", "c06_dad1", "DAD", "Best thing about having just one kid? The quiet."),
("c06", "c06_n7", "N", "Mom laughs. Mia doesn't."),
("c06", "c06_mia1", "MIA", "I had a brother. I think."),
("c06", "c06_n8", "N", "Mom and Dad look at each other. They tell her it's okay to have an imaginary friend. Mia goes very quiet. She takes the drawing off the fridge and stares at it."),
("c06", "c06_n9", "N", "In the drawing, the boy in the blue hoodie is fading. You can still see the giant head. Just barely."),
("c06", "c06_n10", "N", "That night, Mia talks in her sleep. She says, Leeeh. And then she stops. Like the rest of the word just isn't there anymore."),
# c07 low point (70 %)
("c07", "c07_n1", "N", "On day seventy, you turn thirteen."),
("c07", "c07_n2", "N", "You set the table yourself. Four plates. Mom walks past and puts one back in the cupboard. She doesn't even look."),
("c07", "c07_n3", "N", "There is a cake. It says, Happy Two Months, Mister Maple. The tour group sings to it. Nobody sings to you."),
("c07", "c07_n4", "N", "Nobody knows it's your birthday. Not Mom. Not Dad. Not Theo, who hasn't spoken to you in a month. Not Gus Graves, who is somewhere on crutches with no show."),
("c07", "c07_n5", "N", "You sit on the floor of the room that used to be yours. Biscuit puts his head on your knee. He's the only one at your party."),
("c07", "c07_n6", "N", "On the fridge, Mia's drawing is back. It says My Family. It has three people in it."),
# c08 climax (75 %)
("c08", "c08_n1", "N", "Then the biggest offer arrives. The Ghost Network wants one last show. Mister Maple, Live at Midnight. If the ghost does something big, on camera, your family gets one million dollars."),
("c08", "c08_n2", "N", "On the night, eight thousand people fill Maple Street. A giant screen counts down to midnight. Thirty million are watching at home."),
("c08", "c08_host1", "HOST", "Ladies and gentlemen, five minutes to Mister Maple!"),
("c08", "c08_n3", "N", "You have a plan. At midnight, the piano plays a whole song by itself. The chandelier swings. A million dollars. Mom never works nights again."),
("c08", "c08_n4", "N", "You're at the piano when you see her. Mia, on the stairs. In her pajamas. Holding the drawing. She's crying, very quietly, because she can't remember who's missing."),
("c08", "c08_n5", "N", "One minute to midnight. The crowd is counting. Your hands are on the keys."),
("c08", "c08_crowd1", "CROWD", "Ten! Nine! Eight!"),
("c08", "c08_n6", "N", "You take your hands off the piano. You walk out the front door, into the lights. Eight thousand people can see you. The cameras can't. You grab the host's microphone."),
("c08", "c08_leo1", "LEO", "There's no ghost. Just me."),
("c08", "c08_n7", "N", "The microphone doesn't pick up a word. Thirty million people at home hear nothing. But eight thousand people on Maple Street hear you. And then they hear somebody else."),
("c08", "c08_theo1", "THEO", "That's Leo! He's real! He's Leo Park!"),
("c08", "c08_n8", "N", "It's Theo. Standing on the roof of a news van. Shouting your name as loud as he can."),
("c08", "c08_n9", "N", "The crowd starts saying it too. Leo. Leo. Leo. The name rolls down Maple Street and in through the open door."),
("c08", "c08_n10", "N", "On the stairs, Mia hears it. She looks down at the drawing. She picks up a purple crayon. And she draws a fourth person. Blue hoodie. Giant head."),
("c08", "c08_mia1", "MIA", "Leo. My brother is Leo."),
("c08", "c08_n11", "N", "And she looks up. Right at you."),
("c08", "c08_n12", "N", "Mom drops the remote. Dad's glasses slide off his nose. For the first time in seventy days, your family can see you."),
("c08", "c08_mom1", "MOM", "Leo? Where have you been?"),
("c08", "c08_leo2", "LEO", "Right here, Mom. The whole time."),
("c08", "c08_n13", "N", "The countdown hits zero. The piano is silent. The chandelier doesn't move. One million dollars disappears. Nobody in your family even notices. They're too busy hugging you."),
# c09 resolution (90 %)
("c09", "c09_n1", "N", "Now, dinner has four plates again."),
("c09", "c09_n2", "N", "Now, you're on Gus Graves' channel, telling the whole world the truth. The boy was real. You pushed the ladder. You're sorry. His show comes back, bigger than before. He still makes you hold his ladder. Every single time."),
("c09", "c09_n3", "N", "Now, Theo is the most famous kid at school. The boy who stood on a news van. You owe him a new bike. You're paying it off in chores."),
("c09", "c09_n4", "N", "Now, Mom works two night shifts a week. But every morning she knocks on your door, just to see you. Then she does what she never did before. She says it to your face."),
("c09", "c09_mom1", "MOM", "You're the best part of my day."),
("c09", "c09_n5", "N", "Now, Dad sells new T shirts. I saw Leo. They do not sell out."),
("c09", "c09_n6", "N", "Now, Mia's drawing is back on the fridge. Four people. Your head is even bigger. She says she made it bigger on purpose, so she never loses you again."),
("c09", "c09_n7", "N", "And Biscuit still sits next to you at dinner. He just has to share you now."),
# c10 mirror (98 %)
("c10", "c10_n1", "N", "You walk into the kitchen for dinner. Mom is setting the table. One plate for Dad. One for Mom. One for Mia. One for you. Then she puts down a fifth."),
("c10", "c10_mom1", "MOM", "For Mister Maple. Just in case."),
("c10", "c10_n2", "N", "So would you want to be invisible to your own family?"),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "LEO": dict(ref="max.wav", exag=.65), "THEO": dict(ref="kai.wav", exag=.6),
          "MIA": dict(ref="lily.wav", exag=.7, fx="kid"), "MOM": dict(ref="mom.wav", exag=.6),
          "DAD": dict(ref="principal.wav", exag=.6), "GRAVES": dict(ref="doctor.wav", exag=.65),
          "HOST": dict(ref="host.wav", exag=.8), "CROWD": dict(ref="brock.wav", exag=.8)}

LINE_TEMPO = {}

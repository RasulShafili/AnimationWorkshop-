"""What If Your Grandma Woke Up 12 Years Old? — IFNation house format (story-longform, ifnlib). Started 2026-12-08.
Owner decisions 2026-12-08: topic Grandma Woke Up 12, hero hoodie BLUE (fixed in every film), length 12–14 min.
RULES OF THE WORLD:
 1. Grandma June turns 74, wishes on her cake (photo of herself on a bike, 1964) → next morning she is 12, keeps all memories.
 2. Nobody notices: every Sunday at midnight she loses one more year (height marks on the kitchen door frame go DOWN),
    and her old memories fade as she gets younger. Never explained.
 3. One candle from her cake is left over (Kai refused it). A birthday wish on it at midnight undoes the wish.
Cast: LEO (you, 12→13, light skin, BLUE hoodie, short brown hair), KAI (12, best friend, brown skin, curly hair, green hoodie),
RUBY (7, little sister, pigtails, yellow, bunny Mr. Buttons), MOM, GRANDMA JUNE (74: grey bun, pink cardigan, glasses on a chain;
young: same cardigan, ponytail with ribbon, glasses chain), MR. BRIGGS (teacher, ~40), BRICK (bully), PRIYA (June's new friend),
MR. PELL (81, stranger), REPORTER, HOST.
Places: house (kitchen w/ door frame marks, Leo's bedroom + closet, Grandma's room), school (homeroom, hallway, cafeteria,
gym dance), front lawn with news vans/selfie booth, Mr. Pell's tiny apartment (TV news), hospital corridor, city stadium (night, giant clock).
Real facts (sources go in the description): mosquito ringtone ~17 kHz most adults over 25 can't hear; Apollo 11 watched by ~600 million;
oldest verified person 122 (Jeanne Calment); children grow ~5–6 cm a year.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open
("c01", "c01_n1", "N", "It's the first day of seventh grade, and Mr. Briggs is taking attendance. He gets to the new girl in the back row. Pink cardigan. Reading glasses on a chain. She's twelve."),
("c01", "c01_briggs1", "BRIGGS", "And you are?"),
("c01", "c01_june1", "JUNE", "Sit down, Harold. I changed your diapers."),
("c01", "c01_n2", "N", "The whole class explodes. Your best friend Kai falls off his chair. And you slide so low in your seat, you're basically under the desk. Because that girl is your grandma."),
("c01", "c01_n3", "N", "Yesterday she was seventy four. This morning she woke up twelve years old. Same memories. Same opinions. Brand new knees."),
# c02 the wish
("c02", "c02_n1", "N", "Let's go back one day. It's Grandma June's seventy fourth birthday. She lives in the room next to yours. She snores like a leaf blower. And she knits. Constantly."),
("c02", "c02_n2", "N", "This year she knitted you a blue scarf. It's very long. It's very itchy. It has your name on it, in letters this big. You say thanks, and you hide it in the back of your closet."),
("c02", "c02_n3", "N", "Your little sister Ruby is seven. She carries the cake with one hand and her bunny, Mr. Buttons, with the other. Seventy four candles. The smoke alarm goes off before anybody sings."),
("c02", "c02_ruby1", "RUBY", "Make a wish, Grandma!"),
("c02", "c02_n4", "N", "Grandma looks down at her knees. Then at the old photo on the fridge. A skinny girl on a bike, in nineteen sixty four. She closes her eyes, and she blows. Every candle goes out."),
("c02", "c02_n5", "N", "The next morning, there's a twelve year old girl at the kitchen table. In Grandma's nightgown. Eating Grandma's prunes. Mom drops the coffee pot."),
("c02", "c02_ruby2", "RUBY", "Is Grandma my sister now?"),
("c02", "c02_june2", "JUNE", "Eat your oatmeal, sweetheart."),
# c03 at first it's amazing
("c03", "c03_n1", "N", "At first, it's amazing. Grandma hasn't run in thirty years. Now she sprints to the bus stop and beats the bus. Then she makes the driver wait while she does a cartwheel."),
("c03", "c03_n2", "N", "Every morning she measures herself on the kitchen door frame, right next to Ruby's pencil lines. She says it's an old habit. Mom says it's the first time she's ever been taller than her own mother. Mom checks every morning."),
("c03", "c03_n3", "N", "In class, Grandma hears everything. Kids use a ringtone so high, most adults over twenty five can't hear it. Grandma can hear it again. Every single one. She takes eleven phones before lunch."),
("c03", "c03_n4", "N", "In history, the teacher talks about the Moon landing. Grandma raises her hand. She watched it live in nineteen sixty nine, on a black and white TV, with six hundred million other people."),
("c03", "c03_june3", "JUNE", "Worst night of my life. My brother ate my popcorn."),
("c03", "c03_n5", "N", "She gets extra credit for being a primary source."),
("c03", "c03_n6", "N", "At lunch, Brick, the biggest kid in seventh grade, takes your pudding. Like every day."),
("c03", "c03_june4", "JUNE", "Young man. Put that down."),
("c03", "c03_brick1", "BRICK", "Or what?"),
("c03", "c03_n7", "N", "Grandma gives him the look. The look that raised four kids and eleven grandkids. Brick puts the pudding down. Then he says sorry. Then he calls his mom."),
("c03", "c03_n8", "N", "The vending machine eats your dollar. Grandma pulls a bobby pin out of her hair and opens the whole machine in four seconds."),
("c03", "c03_june5", "JUNE", "I worked in a diner. Don't ask."),
("c03", "c03_n9", "N", "Free chips for everybody. At home, she's finally fast enough to play tag with Ruby. Ruby has never won. Not once. Grandma says it builds character."),
("c03", "c03_n10", "N", "There are three candles left over from the birthday cake. Grandma says they still smell like magic. She offers one to Kai."),
("c03", "c03_kai1", "KAI", "I'm good. I like being twelve."),
("c03", "c03_n11", "N", "So she puts the candles in a little box in the kitchen drawer. And you? For the first time, you actually talk to your grandma. Not about soup. About real stuff."),
("c03", "c03_n12", "N", "She was a terrible speller. She once punched a boy named Gary. She wanted to fly planes. And she still snores. At twelve. Like a leaf blower."),
# c04 then it gets bigger
("c04", "c04_n1", "N", "Then it gets bigger. Kai posts one video. Grandma doing a cartwheel and yelling about her pension. It gets two million views in one night."),
("c04", "c04_n2", "N", "By Friday, the whole country calls her Granny Twelve. There are four news vans parked on your lawn. A reporter asks her for the secret."),
("c04", "c04_june6", "JUNE", "Prunes. And minding my own business."),
("c04", "c04_n3", "N", "A scientist flies in from Boston to take her blood. Grandma takes his blood pressure. It's way too high."),
("c04", "c04_n4", "N", "The oldest person ever recorded lived to a hundred and twenty two. So the news does the math. If Grandma started over at twelve, she could live to a hundred and eighty four. The whole internet wants to meet her."),
("c04", "c04_n5", "N", "And you see an opportunity. You make yourself her manager. You set up a table on the front lawn."),
("c04", "c04_leo1", "LEO", "Ten bucks a selfie!"),
("c04", "c04_n6", "N", "Two thousand people line up. By the end of the week, there's eleven thousand dollars in a shoebox under your bed. Grandma signs so many photos, her hand cramps. At twelve."),
("c04", "c04_n7", "N", "Then you get your best idea ever. You buy a thousand cheap birthday candles. You put them in little gold boxes. You call them Granny Twelve Youth Candles. Twenty dollars each. Make a wish."),
("c04", "c04_n8", "N", "They sell out in nine minutes. You order forty thousand more."),
("c04", "c04_kai2", "KAI", "Dude. Those are just candles."),
("c04", "c04_leo2", "LEO", "Candles that sell."),
("c04", "c04_june7", "JUNE", "Leo. That's not how wishes work."),
("c04", "c04_n9", "N", "You don't listen. You're too busy counting. But not everybody who buys a candle is laughing."),
# c05 the turn
("c05", "c05_n1", "N", "Two weeks later, he's on the evening news. Mr. Pell. Eighty one years old. He spent his whole savings on your candles. Three hundred of them. He lit them one by one, every night, in a tiny apartment."),
("c05", "c05_pell1", "PELL", "I just wanted to walk my dog again."),
("c05", "c05_n2", "N", "Nothing happened. Of course nothing happened. And now his face is on every channel. Right next to yours."),
# c06 cost wave 1: friend, grandma
("c06", "c06_n1", "N", "You don't give the money back. You tell yourself everybody knew it was a joke. You delete the comments. Then you turn off the TV."),
("c06", "c06_n2", "N", "Kai says you should pay Mr. Pell back. You say Kai is just jealous. The next morning, he doesn't sit next to you on the bus."),
("c06", "c06_kai3", "KAI", "You sound like Brick."),
("c06", "c06_n3", "N", "Grandma stops talking to you too. She has a new best friend now, Priya, from art class. They paint. They laugh. They don't need a manager."),
("c06", "c06_n4", "N", "So you do the worst thing you've ever done. Without asking her, you book Granny Twelve on the biggest live show in the country. One million dollars. Live from the city stadium. Forty thousand tickets. Show night is a Sunday, three weeks from now."),
("c06", "c06_leo3", "LEO", "You'll thank me later."),
("c06", "c06_n5", "N", "Grandma looks at you for a long time. Then she goes to her room and closes the door. Through the wall, you hear her knitting needles. Click. Click. Click."),
("c06", "c06_n6", "N", "The next Saturday, Mr. Pell comes to your selfie table. He doesn't want a selfie. He just wants to know if he did the wish wrong. And you tell him to try more candles."),
# c07 cost wave 2: family, the shrinking
("c07", "c07_n1", "N", "One morning in October, Ruby is measuring herself on the kitchen door frame. And she stops."),
("c07", "c07_ruby3", "RUBY", "Grandma. Your line went down."),
("c07", "c07_n2", "N", "She's right. There's a pencil line for every morning, and they're going down. Kids grow about five centimeters a year. Grandma is losing five centimeters every week."),
("c07", "c07_n3", "N", "She isn't twelve anymore. She's eleven. Every Sunday at midnight, Grandma loses one more year."),
("c07", "c07_n4", "N", "And it isn't just her height. She calls Mom by the wrong name. She can't remember Grandpa's face. She picks up her knitting, drops every stitch, and just stares at the needles."),
("c07", "c07_n4b", "N", "Priya notices it too. Grandma paints the same picture every day. A girl on a bike. And every day, the girl gets a little smaller."),
("c07", "c07_n4c", "N", "Then Grandma points at the old photo on the fridge, and asks who that skinny girl is. It's her."),
("c07", "c07_n5", "N", "Mom wants to cancel everything and take her to a hospital. And you lie. You say it's just the cameras making her tired. You say after the show she can rest. Because the show is one million dollars."),
("c07", "c07_mom1", "MOM", "Leo. She is my mother. She is not your show."),
("c07", "c07_n5b", "N", "You say nothing. You go to your room and count the shoebox again. Through the wall, the knitting needles are quiet now."),
("c07", "c07_n6", "N", "Next Sunday, she's ten. At school, she can't do seventh grade math anymore. Brick laughs at her in front of the whole class. And so do you. So they won't laugh at you."),
("c07", "c07_n7", "N", "The Sunday after that, she's nine. Ruby asks her for a bedtime story, and Grandma can't read the big words."),
("c07", "c07_ruby4", "RUBY", "Grandma doesn't remember Mr. Buttons."),
("c07", "c07_n7b", "N", "Mr. Buttons lost his eye again. Grandma sewed it back on three times. This time, she doesn't know how."),
("c07", "c07_n8", "N", "After that, Ruby stops asking you to play. Kai stops texting. Mom stops talking at dinner. And the shoebox under your bed keeps getting heavier."),
# c08 low point
("c08", "c08_n1", "N", "It's Sunday. Show day. It's also your thirteenth birthday. Nobody remembers."),
("c08", "c08_n2", "N", "Mom is at the hospital with Grandma. Ruby is at Priya's house. Kai hasn't texted you in nineteen days. There's no cake. Eleven thousand people are commenting on your channel. Nobody says happy birthday."),
("c08", "c08_n2b", "N", "You go to the kitchen. On the door frame, Grandma's newest line is lower than Ruby's. You call Kai. It rings once. He declines."),
("c08", "c08_n3", "N", "You open the closet to get your fancy show jacket, and something falls on your head. A blue scarf. Very long. Very itchy. There's a note pinned to it, in Grandma's old shaky handwriting."),
("c08", "c08_n4", "N", "For when I'm not around to keep you warm. Love, Grandma."),
("c08", "c08_n5", "N", "You do the math. She's eight now. At midnight, she'll be seven. And in seven more Sundays, there won't be any Grandma left."),
("c08", "c08_n6", "N", "You look at the clock. Four hours until the show. Four hours until midnight. You wrap the itchy scarf around your neck, and you run."),
# c09 climax
("c09", "c09_n1", "N", "Eight p.m. The city stadium. Forty thousand people in the seats. Two million more watching live. A giant clock over the stage is counting down to midnight, because you thought it would look cool."),
("c09", "c09_n2", "N", "Grandma is eight. She's wearing a sparkly dress you picked. And she's holding your hand very, very tight."),
("c09", "c09_june8", "JUNE", "Leo? I want to go home."),
("c09", "c09_host1", "HOST", "Ladies and gentlemen! Give it up for Granny Twelve!"),
("c09", "c09_n3", "N", "The lights hit her. Forty thousand people chant her name. The clock says three minutes to midnight. And Grandma doesn't know where she is."),
("c09", "c09_n4", "N", "Then you see him in the front row. Mr. Pell, holding one of your candles. And at the very back, two kids are pushing through the crowd. Kai. And Ruby. Ruby is holding a little box from the kitchen drawer."),
("c09", "c09_ruby5", "RUBY", "It's the last candle. From her cake!"),
("c09", "c09_n5", "N", "The host is yelling about the million dollars. Two minutes left. You take his microphone."),
("c09", "c09_leo4", "LEO", "Keep the million. Light this."),
("c09", "c09_n6", "N", "Kai climbs onto the stage. His hands are shaking so hard, it takes him three tries to light it. Ruby cups the little flame with both hands. And forty thousand people go quiet."),
("c09", "c09_n7", "N", "Then, one by one, they hold up their phone lights. The whole stadium glows like a birthday cake. Mr. Pell holds up his candle. And the crowd starts counting."),
("c09", "c09_crowd1", "CROWD", "Ten! Nine! Eight! Seven!"),
("c09", "c09_n8", "N", "You kneel down next to your grandma. You don't wish for views. You don't wish for money. You wish for an old lady who snores like a leaf blower."),
("c09", "c09_leo5", "LEO", "Happy birthday to me, Grandma. I wish you were old again. I wish I'd listened to you."),
("c09", "c09_n9", "N", "You blow. The clock hits midnight. And when you open your eyes, there's a seventy four year old woman on the stage. In a sparkly dress made for an eight year old."),
("c09", "c09_oldjune1", "OLDJUNE", "Oh, my knees."),
("c09", "c09_n10", "N", "Forty thousand people lose their minds. Grandma just squints at you over her glasses."),
("c09", "c09_oldjune2", "OLDJUNE", "Leo. Where's my cardigan? And why is everybody staring?"),
# c10 resolution + mirror
("c10", "c10_n1", "N", "Now, every candle gets refunded. All forty one thousand of them. The shoebox is empty. Mr. Pell gets his savings back, and Grandma walks his dog with him every Tuesday. Slowly."),
("c10", "c10_n2", "N", "Now, Kai sits next to you on the bus again. He brings up the candles about once a day."),
("c10", "c10_n3", "N", "Now, Ruby gets her bedtime stories back. Grandma knows every single word. And Mr. Buttons gets a brand new eye."),
("c10", "c10_n4", "N", "Now, Mom is shorter than her mother again. She stops checking the door frame."),
("c10", "c10_n4b", "N", "Priya still paints with Grandma every Thursday. Grandma's hands shake now, so the paintings are terrible. The girl on the bike is big again."),
("c10", "c10_n5", "N", "And you wear the scarf. Every single day. It's still very itchy."),
("c10", "c10_n6", "N", "It's the first day of eighth grade. Mr. Briggs is out sick. The substitute walks in. Pink cardigan. Reading glasses on a chain. Seventy four years old. And she looks right at you."),
("c10", "c10_oldjune3", "OLDJUNE", "Sit up straight, Leo. And take off that scarf indoors."),
("c10", "c10_n7", "N", "The whole class laughs. And this time, you don't slide down in your seat. So, would you want your grandma to be twelve years old?"),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "LEO": dict(ref="max.wav", exag=.65), "KAI": dict(ref="kai.wav", exag=.6),
          "RUBY": dict(ref="lily.wav", exag=.7, fx="kid"), "MOM": dict(ref="mom.wav", exag=.6),
          "JUNE": dict(ref="zia.wav", exag=.6), "OLDJUNE": dict(ref="mom.wav", exag=.55, fx="old"),
          "BRIGGS": dict(ref="principal.wav", exag=.6), "BRICK": dict(ref="brock.wav", exag=.65),
          "PELL": dict(ref="doctor.wav", exag=.5, fx="old"), "HOST": dict(ref="host.wav", exag=.8), "CROWD": dict(ref="brock.wav", exag=.8)}

LINE_TEMPO = {}

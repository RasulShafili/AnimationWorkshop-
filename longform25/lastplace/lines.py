"""What If You Were the Fastest Human but Always Came Last? — island/rankzero look, Miko-style narration. Script v3 (critic pass), 2026-12-22.
Status: SCRIPT ONLY, waiting for the owner's OK. Premise #4 of research/backlog/PREMISES.md with a new engine (see NOTES.md).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER (never explained): while Ben RUNS, the world stands still. When he stops to rest, it starts again. He is fast, NOT strong.
WHY LAST: in every race he leaves, saves somebody across the city, comes back too tired to run, so he WALKS the last 98 metres (70 s). Running = stopping the world. He never fakes it.
WHY HE HIDES: Dad is a firefighter; Mom waits at the window whenever he works. He won't make her wait for two.
SECRET SECOND MOVER: Rosie. It started in her on the stairs (c03). She ties his spare shoes, bites his sandwich, waits for him to tell her.
SIX HOURS: Rosie does not hide in the arena. She carries people from the far side the whole time (50 of the 130); he only notices when he stops.
RELAY RULE (climax): only Ben can stop the world; once it is stopped, it stays so as long as ONE of them is running. On the Tuesday (c06) she was asleep, so nobody held it.
HEART OBJECT: Rosie's cardboard medal, FOR MY SLOW BROTHER, under his hoodie. c02 plant, c06, c08.
RUNNING GAGS: Omar's banana signal, cramp excuses, the kit in a shopping trolley, the pigeon who can't leave.
CAST: BEN, OMAR, ROSIE (14), DAD (firefighter), COACH, postwoman DOT; silent: MOM, relay boys, robbers, pigeon.
TURN 40 %: a borrowed road sign breaks a stranger's leg. COST: Omar's only first place. LOW 70 %: one second late for Dad.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN — night arena, glass roof falling, everything frozen, shards hang like stars; only Ben moves
("c01", "c01_n1", "N", "The glass roof is falling on two hundred people. You've been running around under it for six hours."),
("c01", "c01_n2", "N", "For them, it's been less than one second."),
("c01", "c01_n3", "N", "You're the fastest human alive. When you run, the whole world stops. When you rest, it starts again."),
("c01", "c01_n4", "N", "A hundred and thirty are already safe on the grass. You don't remember carrying that many. And your legs are finished."),
("c01", "c01_n5", "N", "On the scoreboard, your name is in last place. Tonight, everyone will find out why."),
("c01", "c01_n6", "N", "And then, in a world where nobody can move, somebody moves."),
("c01", "c01_n7", "N", "Five weeks earlier, you lose to a boy with one shoe."),

# c02 SETUP — school track, the same race twice
("c02", "c02_n1", "N", "The hundred metres. Seven boys finish in thirteen seconds. You finish in seventy. Walking."),
("c02", "c02_c1", "COACH", "My mother was faster, Ben! She was carrying soup!"),
("c02", "c02_o1", "OMAR", "Cramp! He gets terrible cramps!"),
("c02", "c02_n2", "N", "Everybody laughs. Nobody asks why your shoes are smoking."),
("c02", "c02_n3", "N", "Here's what really happened. The gun went off, and the world stopped."),
("c02", "c02_n4", "N", "Nine kilometres away, a tram had lost its brakes, in front of a little boy. You moved him. You fixed his hat."),
("c02", "c02_n5", "N", "Then you ran nine kilometres back. The others were on their second step. You had ninety-eight metres to go, and no legs left."),
("c02", "c02_n6", "N", "Only Omar knows. He blinked once, and you had a different T-shirt on."),
("c02", "c02_n7", "N", "He carries the emergency kit. Plasters, a police radio and bananas. When he holds up a banana, somebody needs you."),
("c02", "c02_n9", "N", "Your sister Rosie wins everything. When she was five, she made you a cardboard medal. For my slow brother. You're wearing it now."),
("c02", "c02_r1", "ROSIE", "If you could win just once... would you?"),
("c02", "c02_b1", "BEN", "What if something more important came up?"),
("c02", "c02_r2", "ROSIE", "Then you'd tell us what it was."),
("c02", "c02_n10", "N", "But Dad's a firefighter. When he's out, Mom stands at the window until he's back. You won't make her wait for two."),

# c03 AT FIRST AMAZING + loneliness + the first sign
("c03", "c03_n1", "N", "At first, it's the best secret in the city. The sack race. Omar holds up a banana. Somebody is robbing a bank."),
("c03", "c03_n2", "N", "You do the whole thing in the sack."),
("c03", "c03_n3", "N", "You tie the robbers' shoelaces together. In bows. Then you hop back. Last."),
("c03", "c03_o1", "OMAR", "Cramp! In both legs! And the sack!"),
("c03", "c03_n4", "N", "Swimming. A window cleaner is hanging from the ninth floor. You bring him a mattress, and finish last. Completely dry."),
("c03", "c03_n5", "N", "Forty-one races. Forty-one last places. The maths teacher puts you in an exam question."),
("c03", "c03_n6", "N", "But it's quiet in there, between the seconds. No wind. No music. Nobody."),
("c03", "c03_n7", "N", "You eat lunch jogging around a frozen fountain. You talk to a pigeon. He's a good listener. He can't leave."),
("c03", "c03_n8", "N", "One night, you find Rosie stopped on the stairs, halfway through a yawn. You jog on the spot, and tell her everything."),
("c03", "c03_b1", "BEN", "I'm not slow, Rosie. I just wish somebody knew."),
("c03", "c03_n9", "N", "Then you let the world go. She finishes her yawn. She looks at you a little too long."),
("c03", "c03_n10", "N", "Your shoes melt, so there's a spare pair by the fountain. On Thursday, you jump into them, and fall on your face."),
("c03", "c03_n11", "N", "Somebody has tied them together. In a bow. One lap ago, they were fine."),

# c04 THE TURN — the borrowed sign
("c04", "c04_n1", "N", "There's somebody else in here. You search the whole city. Nobody blinks."),
("c04", "c04_n2", "N", "The next day, there's a bite missing from your sandwich. The pigeon has an alibi."),
("c04", "c04_n3", "N", "You keep looking behind you. A pram rolls downhill. You stop it with the first thing you see. A road sign."),
("c04", "c04_n4", "N", "The baby is fine. You run back, come last, and forget the sign."),
("c04", "c04_n5", "N", "The sign said, careful, big hole."),
("c04", "c04_n6", "N", "An hour later, Dot the postwoman rides down that street, like every morning."),
("c04", "c04_n7", "N", "She breaks her leg. You pick up every letter."),
("c04", "c04_p1", "DOT", "Who steals a road sign, love?"),
("c04", "c04_n7b", "N", "You say you don't know."),
("c04", "c04_n8", "N", "You can stop the whole world. And you didn't have time to look."),
("c04", "c04_n9", "N", "So you decide to never miss anything again. That's how you lose your best friend."),

# c05 COST WAVE 1 — Omar's nine seconds
("c05", "c05_n1", "N", "The school relay needs one more runner. The coach looks at Omar. Omar looks behind him."),
("c05", "c05_c1", "COACH", "Yes. You."),
("c05", "c05_n2", "N", "Omar trains for three weeks. He gives up crisps. He falls over a lot. He always gets up."),
("c05", "c05_n3", "N", "On the big day, he runs first. You run last. The other teams crash. There's nobody in front of Omar."),
("c05", "c05_o0", "OMAR", "I'm first! Ben! Is this first?!"),
("c05", "c05_n4", "N", "The baton is coming to you. And the radio in the kit starts to shout."),
("c05", "c05_n5", "N", "A little girl. A broken balcony. Four seconds. The world stops. You look at Omar. You've never seen him this happy."),
("c05", "c05_n6", "N", "You go."),
("c05", "c05_n7", "N", "The girl is fine. But you can hardly stand. Everyone runs past you. Last place."),
("c05", "c05_o1", "OMAR", "I was first, Ben. For nine seconds."),
("c05", "c05_b1", "BEN", "She only had four."),
("c05", "c05_o2", "OMAR", "I know. You were right. I still can't look at you."),
("c05", "c05_n8", "N", "He leaves you the kit. It's a whole shopping trolley now. On top lies one banana."),
("c05", "c05_n9", "N", "Now nobody tells you which call matters. So you answer all of them."),

# c06 COST WAVE 2 + LOW POINT — Dad
("c06", "c06_n1", "N", "Cats. Keys. A man who has lost his glasses. They're on his head. You run all day and all night."),
("c06", "c06_n2", "N", "On Tuesday, the radio says your dad's name. A warehouse. The stairs are falling."),
("c06", "c06_n3", "N", "You run. The world stops. After eleven steps, your legs give up, and it starts again."),
("c06", "c06_n4", "N", "You get up. You run. You fall. You get there one second too late."),
("c06", "c06_n6", "N", "Dad will be fine. One arm, two ribs. Rosie is already at the hospital."),
("c06", "c06_r1", "ROSIE", "Where were you?"),
("c06", "c06_b1", "BEN", "Busy."),
("c06", "c06_n7", "N", "She gives you a very long time to say something else. Then she walks out."),
("c06", "c06_n8", "N", "You take off the cardboard medal and put it on Dad's table. He opens one eye."),
("c06", "c06_d1", "DAD", "Your shoes are melted, Ben. They've been melting since you were nine."),
("c06", "c06_n9", "N", "He knew. The whole time."),
("c06", "c06_d2", "DAD", "First rule of the fire station. Nobody runs in alone."),
("c06", "c06_n10", "N", "He hangs the medal back on your neck. On Saturday, you give Omar his trolley back. He says nothing. But he takes it."),

# c07 CLIMAX
("c07", "c07_n1", "N", "The City Final. Nine thousand people under a roof made of glass. Rosie wins. For once, you see all of it."),
("c07", "c07_n2", "N", "Then it's your turn. Somebody has to fill lane eight. The gun goes off."),
("c07", "c07_n3", "N", "Above the front rows, something cracks."),
("c07", "c07_n4", "N", "That's how you got here. One at a time. Forty. Seventy. Then you look at the grass. A hundred and thirty."),
("c07", "c07_n5", "N", "And your legs give up. Just like on Tuesday. You stop. You cover your head, and you wait for the noise."),
("c07", "c07_n6", "N", "Nothing falls. And behind you, in a world where nobody can move, somebody is running."),
("c07", "c07_r1", "ROSIE", "You talk a lot, when you think nobody can hear."),
("c07", "c07_n7", "N", "Rosie. With a very large man on her back. It started that night on the stairs. She heard every word."),
("c07", "c07_r1b", "ROSIE", "You carried eighty. Who do you think carried the rest?"),
("c07", "c07_b1", "BEN", "Why didn't you say anything?"),
("c07", "c07_r2", "ROSIE", "I tied your shoes together! I was waiting for you to tell me when I could answer."),
("c07", "c07_r3", "ROSIE", "And on Tuesday, I was asleep. I'm never sleeping again."),
("c07", "c07_b2", "BEN", "Run with me."),
("c07", "c07_n9", "N", "She can't stop the world. Only you can. But as long as she runs, it stays stopped."),
("c07", "c07_n10", "N", "So Rosie runs, and you sit down. For the first time in six hours. Then you swap. A relay."),
("c07", "c07_n11", "N", "And on the stairs stands Omar. Frozen. He was already pushing the trolley toward you."),
("c07", "c07_n12", "N", "Six people fit in it. Even standing still, Omar helps."),
("c07", "c07_n13", "N", "Two hundred. You take your sister's hand. And you both stop."),
("c07", "c07_n14", "N", "The roof comes down on empty chairs."),
("c07", "c07_n15", "N", "Two hundred people sit on the grass. One man still has his hot dog. You're lying in lane eight."),
("c07", "c07_o1", "OMAR", "Ben! You've still got ninety-eight metres to go!"),
("c07", "c07_n16", "N", "So you get up. You walk. You come last. And nine thousand people stand up."),
("c07", "c07_c1", "COACH", "My mother couldn't have done that. Not even without the soup."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "The finish line camera takes ten thousand pictures a second. One shows a blue blur with a cardboard medal. And a pink one."),
("c08", "c08_n2", "N", "Now, Mom still stands at the window. But Dad stands next to her, and he brings a chair."),
("c08", "c08_n3", "N", "You tell Dot who took the sign. Now her letters deliver themselves. Every morning. In one second."),
("c08", "c08_n4", "N", "The relay team runs again. The radio shouts. You take one step, and Rosie does the rest."),
("c08", "c08_n4b", "N", "Then you walk. Running would be cheating. You come last. Omar frames a photo of his nine seconds."),
("c08", "c08_n5", "N", "And you two eat lunch at the frozen fountain. One runs, one eats. You swap after every bite."),
("c08", "c08_n6", "N", "It isn't quiet in there anymore."),
("c08", "c08_r1", "ROSIE", "Does the pigeon mind?"),
("c08", "c08_b1", "BEN", "He's never said anything."),
("c08", "c08_n7", "N", "So would you lose every race of your life... if nobody ever knew why?"),
]

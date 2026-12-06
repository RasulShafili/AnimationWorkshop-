"""What If You Could See Everyone's IQ? — Infinite-IQ house style (longform25 engine). Started 2026-12-06. Script v1.
Topic from the 2026-12-06 long_outliers scan ("What If You Could See Everyone's IQ?" ConChaser 3.6M, 45x); our own story, cast and rules.
Rules of the power: a glowing number floats above every head (green = high, yellow = middle, red = low). Animals too. Your own: "?".
Villain from minute 1: Vance's prototype brain scanner at the science museum gives Leo the power; Vance copies it into ScoreGlasses.
Twist: the numbers MOVE. Learning and practice push them up (real science: Ramsden et al., Nature 2011 — teenagers' IQ scores
changed by up to ~20 points in four years). Lying and panic make Vance's flicker down. Climax = live World Score Day.
Cliffhanger: Poppy puts on the scanner helmet and sees TIMERS above heads (Part 2 hook).
No romance (Nia = friend). Cast: LEO (you, 13, light skin, yellow hoodie), NIA (quiet genius, brown skin), POPPY (sister, 7),
DEX (popular "genius", cheater, big), GUS (old janitor, ex-engineer), VANCE (tech billionaire, villain), MAYOR (woman), NEWS (anchor), DAD.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open — the divided world
("c01", "c01_n1", "N", "Look up. Above every head in this city, there is a glowing number. Green means smart. Red means you're done."),
("c01", "c01_n2", "N", "A man with a red seventy-eight is pushed out of a job interview. A girl with a green one-forty-five skips the line at the bank. A sign on the café door says, Under ninety, no entry."),
("c01", "c01_n3", "N", "On a giant screen, a billionaire in white smiles at two billion people wearing his glasses. Three hundred, floating over his head."),
("c01", "c01_vance1", "VANCE", "Tomorrow is World Score Day. Every school, every job, every family will finally know who matters. Thank you for trusting the numbers."),
("c01", "c01_n4", "N", "In the crowd stands a thirteen year old boy in a yellow hoodie. He is the reason the numbers exist. And above his head, there is no number at all. Just a question mark."),
("c01", "c01_n5", "N", "That boy is you. And tomorrow, live in front of the whole planet, you are going to prove that every single number is a lie."),
("c01", "c01_n6", "N", "Thirty days ago, you were just a kid who failed math. So how did you get here?"),
# c02 origin — the science museum
("c02", "c02_n1", "N", "Your name is Leo. You are thirteen. Your report card has more red on it than a fire truck, and everybody in your class has decided you are not very bright."),
("c02", "c02_n2", "N", "On a school trip to the science museum, there is a new machine. A shiny silver helmet, with a big sign. Vance Labs. The brain scanner of the future."),
("c02", "c02_vance1", "VANCE", "Who wants to be first? Don't be shy. It only reads your brain. It doesn't bite."),
("c02", "c02_n3", "N", "Nobody raises a hand, so Dex pushes you forward. The helmet drops onto your head. It hums. It sparks. Then every light in the museum explodes at once."),
("c02", "c02_n4", "N", "When you open your eyes, Vance is staring at you. Not angry. Interested. He writes something down and puts the broken helmet in a black case."),
# c03 home — the numbers appear
("c03", "c03_n1", "N", "The next morning, you walk into the kitchen, and you freeze. Above your dad's head floats a yellow ninety-eight. Above Mom, a green one-twenty-four."),
("c03", "c03_n2", "N", "Your little sister Poppy is eating cereal with her fingers. Above her head, a bright green one-forty."),
("c03", "c03_poppy1", "POPPY", "Why are you staring at me? Is there cereal in my hair? There's always cereal in my hair."),
("c03", "c03_n3", "N", "The dog has a twelve. The goldfish has a two. You run to the mirror to see your own number. And over your head floats just one thing. A question mark."),
# c04 school — the truth about everyone
("c04", "c04_n1", "N", "School is a whole new world. Dex, the boy everyone calls a genius, walks in with a red seventy-two. In the math test, you watch him copy every answer from a paper in his sleeve."),
("c04", "c04_dex1", "DEX", "What are you looking at, zero? Eyes on your own paper. Oh wait, there's nothing on it."),
("c04", "c04_n2", "N", "Then you see the girl in the back row. Nia. She never talks, because in third grade everyone laughed at her answer. Above her head floats a blazing green one-eighty-one."),
("c04", "c04_n3", "N", "And in the basement, fixing the boiler with a paperclip, is Gus, the old janitor. Two hundred and ten. The highest number in the whole city."),
("c04", "c04_gus1", "GUS", "Thirty years I built rockets, kid. Then the company closed, and nobody wanted an old man. Boilers are rockets that sit still."),
# c05 the team
("c05", "c05_n1", "N", "So you do something nobody has ever done. You ask Nia to sit with you at lunch. At first she says nothing. Then she fixes your math homework in four minutes, with a smile."),
("c05", "c05_nia1", "NIA", "You did it wrong, but in an interesting way. Most people are boring wrong. You're creative wrong."),
("c05", "c05_n2", "N", "The city robot contest is in two weeks. The rich private school has won it seven years in a row. You bring Nia, Gus, and Poppy, who is seven and refuses to stay home."),
("c05", "c05_n3", "N", "Gus finds motors in the trash. Nia writes the code. Poppy names the robot Sir Beeps. And you, the kid with no number, you find the one thing they all miss."),
("c05", "c05_n4", "N", "On contest day, the private school's robot is perfect, until the floor gets wet. Sir Beeps has rubber feet. Your idea. You win, and Nia talks into a microphone in front of five hundred people."),
("c05", "c05_n5", "N", "In the last row of the hall sits a man in white, taking notes."),
# c06 the city — blackout
("c06", "c06_n1", "N", "One week later, a storm hits. The power station fails, and the whole city goes black. Hospitals on emergency power, traffic lights dead, and forty thousand fans trapped in the dark stadium."),
("c06", "c06_n2", "N", "In the control room, the mayor shouts orders. Above her head, a yellow eighty-five. Her chief engineer, the one she never listens to, has a green one-fifty-two."),
("c06", "c06_mayor1", "MAYOR", "Restart everything! All of it! At once! Why is nobody doing anything?"),
("c06", "c06_leo1", "LEO", "Not at once! If you switch it all on together, it burns out again. Listen to him. He's been right all night."),
("c06", "c06_n3", "N", "The engineer looks at you. Then he nods. Gus runs the old generator. Nia calculates the order. Block by block, the city lights up, and the stadium bursts into cheers."),
("c06", "c06_news1", "NEWS", "Breaking news. A group of kids and one janitor saved the city tonight. The mayor is calling them the Dark Night Team."),
# c07 Vance
("c07", "c07_n1", "N", "The next morning, a black car is waiting outside your school. Inside sits the man in white. Up close, his number is a green three hundred."),
("c07", "c07_vance2", "VANCE", "My scanner broke the day it touched you. And something inside it moved into your head. You see the truth, Leo. Imagine if everyone could."),
("c07", "c07_n2", "N", "He offers you a million dollars. You say no. But Vance doesn't need a yes. That night, the helmet you broke is in his lab, and your brain scan is on his computer."),
("c07", "c07_n3", "N", "Two weeks later, he holds up a pair of thin white glasses. ScoreGlasses. Put them on, and you see what you see. A number above every head. Ninety nine dollars. They sell out in one hour."),
# c08 the world divided
("c08", "c08_n1", "N", "And then the world changes. Companies hire only greens. Schools split classes by color. Dating apps hide everyone under one-twenty. People start wearing hats to hide their numbers. It doesn't work."),
("c08", "c08_n2", "N", "Your dad comes home early, with a box in his arms. Twenty years at the same job, and his boss saw ninety-eight. He sits in the car in the dark for a long time."),
("c08", "c08_dad1", "DAD", "It's okay, buddy. Maybe they're right. Maybe I'm just not smart enough anymore."),
("c08", "c08_n3", "N", "Even Dex is on the street now, with a red seventy-two for everyone to see. His friends are gone. The genius everybody loved is eating lunch alone in the rain."),
("c08", "c08_n4", "N", "And you know this is your fault. You saw the numbers first. And Vance stole them from your head."),
# c09 the discovery
("c09", "c09_n1", "N", "Then something strange happens. Dex comes to Nia. Not to steal answers. To ask for help. Every day after school, he studies with her, and every day he fails a little less."),
("c09", "c09_dex2", "DEX", "Don't tell anyone, okay? I'm not doing it because of the stupid number. I just want to know one thing without copying it."),
("c09", "c09_n2", "N", "And on the tenth day, you see it. Over Dex's head, the seventy-two flickers. And turns into a seventy-five. The next week, eighty-one."),
("c09", "c09_nia2", "NIA", "The numbers move! Scientists in London scanned teenagers four years apart, and some of their scores went up by twenty points. The brain is a muscle. Vance froze a photo of a river."),
("c09", "c09_n3", "N", "You look at Poppy, who learned to read last month, and her one-forty became one-forty-six. You look at Vance on TV, lying about his glasses. And his number flickers down."),
("c09", "c09_n4", "N", "There is only one problem. Vance's glasses only update once a year. On World Score Day. So the whole planet will be stuck with its number. Forever."),
# c10 climax — World Score Day
("c10", "c10_n1", "N", "World Score Day. Vance's tower is lit up like a rocket. Two billion people are watching. And you have a plan, a janitor, a genius, a seven year old, and Dex."),
("c10", "c10_n2", "N", "Gus walks in through the service door with his mop. Nobody looks twice at a janitor. Ten minutes later, he is inside the broadcast room, where he spliced cables thirty years ago."),
("c10", "c10_n3", "N", "Nia's code goes into the glasses. Not to break them. To make them live. For one hour, every pair on Earth will show the real number, right now, as it moves."),
("c10", "c10_vance3", "VANCE", "Your number is your destiny. It never changes. And today, I will show you the proof."),
("c10", "c10_n4", "N", "He calls a volunteer to the stage. Dex walks up. Vance smiles, because a red seventy-two is the perfect example. He gives Dex a puzzle he is sure he can't solve."),
("c10", "c10_n5", "N", "Dex thinks. He breathes. He uses everything Nia taught him. And as he works, the number above his head climbs. Seventy-two. Eighty. Ninety. Ninety-four. Two billion people watch it move."),
("c10", "c10_n6", "N", "Vance is shaking now. He tells the cameras the system is broken. And with every lie, his own number falls. Two-eighty. Two-sixty. Two-forty. Live. In front of the whole world."),
("c10", "c10_n7", "N", "He rips off the glasses and runs. And all over the planet, people look at each other, and watch their numbers move with every new thing they try."),
# c11 ending — the question mark
("c11", "c11_n1", "N", "A week later, nobody wears ScoreGlasses anymore. Your dad gets his job back. Gus teaches rocket science at your school. Nia has her own robotics club. Dex is still in it."),
("c11", "c11_n2", "N", "And you stand in front of the mirror again. Still a question mark. And for the first time, you understand why. Your number isn't finished. Nobody's is."),
("c11", "c11_leo2", "LEO", "So that's my number. Whatever I learn next."),
("c11", "c11_n3", "N", "That night, Poppy finds the old silver helmet in Gus's workshop. She puts it on, just for fun. It hums. It sparks."),
("c11", "c11_poppy2", "POPPY", "Leo? Why is there a clock counting down over everybody's head?"),
("c11", "c11_n4", "N", "If you know someone who thinks they're just not smart, send them this. Their number isn't finished either."),
]

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "LEO": dict(ref="max.wav", exag=.65), "NIA": dict(ref="zia.wav", exag=.6),
          "POPPY": dict(ref="lily.wav", exag=.7, fx="kid"), "DEX": dict(ref="brock.wav", exag=.75),
          "GUS": dict(ref="kai.wav", exag=.55, fx="old"), "VANCE": dict(ref="doctor.wav", exag=.6), "NEWS": dict(ref="news.wav", exag=.5),
          "MAYOR": dict(ref="mom.wav", exag=.75), "DAD": dict(ref="narrator.wav", exag=.5)}

LINE_TEMPO = {}

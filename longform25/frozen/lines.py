"""What If You Were Frozen for 1,000 Years? — Infinite-IQ house style (aura/iq_alien engine). Started 2026-12-03.
Ladder: cold open (3026 chase, seed jar) → 2026 normal life + sister's seed jar → lab accident, pod 7 seals → time-lapse 1 → 10 → 100 → 1000 years
(lab → museum → flood → forest → future city on top; Grey Blight 300 years ago, after the forest) → wake as a museum exhibit → Zia + translator → future wow tour (escalating) → no plants on Earth
(Grey Blight) → the seeds are the last real ones → Vance / Chronos wants to own them → chase → the cost (everyone you knew is gone, sister's hologram)
→ plant them for everyone → first flower in 600 years → cliffhanger: Mia's one-trip machine back to 2026.
Cast: LEO (you, 14), MIA (little sister, 8; old Mia hologram = MIAOLD), MOM (cryo scientist), ZIA (3026 ruin diver), VANCE (Chronos CEO), WARDEN (city robot).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 cold open
("c01", "c01_n1", "N", "Year three thousand and twenty six. You are running across a bridge made of light, two hundred floors above a city you have never seen before."),
("c01", "c01_n2", "N", "Behind you, six security robots. In your hands, a glass jar of seeds. Your little sister's school project. The most valuable thing on the planet."),
("c01", "c01_war1", "WARDEN", "Ancient human. Stop. Return the property of Chronos."),
("c01", "c01_zia1", "ZIA", "It's not your property! Leo, jump!"),
("c01", "c01_n3", "N", "The bridge ends. There is nothing below you but clouds and flying cars. And one thousand years ago, you were just a kid who was always late. So how did you get here?"),
# c02 2026
("c02", "c02_n1", "N", "Year twenty twenty six. You are fourteen. Your name is Leo. You are late for everything. School, dinner, birthdays. You have never been early in your whole life."),
("c02", "c02_n2", "N", "Your mom is a scientist. She builds freezing pods for astronauts, so they can sleep on long trips to Mars. Your little sister Mia wants to be a scientist too. She is eight."),
("c02", "c02_mia1", "MIA", "Leo, this is my seed jar. Apple, sunflower, tomato, and one strawberry. Keep it safe. It's for the science fair."),
("c02", "c02_leo1", "LEO", "Safe. Got it. When is the science fair?"),
("c02", "c02_mia2", "MIA", "Tomorrow. Don't be late."),
# c03 the accident
("c03", "c03_n1", "N", "After school, you go to your mom's lab to pick up the house keys. A big storm hits the city. Lightning strikes the building. Every alarm starts screaming."),
("c03", "c03_mom1", "MOM", "Leo! Stay away from pod seven! It's not tested!"),
("c03", "c03_n2", "N", "The lights go out. The floor shakes. You fall backwards, straight into pod seven. The glass door slams shut. Cold white mist fills the pod."),
("c03", "c03_n3", "N", "The last thing you see is your mom's face on the other side of the glass, and the seed jar in your hands. Then everything goes white."),
# c04 the time-lapse
("c04", "c04_n1", "N", "One year. Your mom tries everything to open the pod. But the lightning burned the computer. If she breaks the glass, you die."),
("c04", "c04_n2", "N", "Ten years. Mia is eighteen. She visits the pod every Sunday and tells you about her week. Then she starts studying cryo science. She wants to get you out."),
("c04", "c04_n3", "N", "One hundred years. The lab is a museum now. Kids on school trips press their faces on your glass. A sign says, Frozen boy. Do not knock."),
("c04", "c04_n4", "N", "Three hundred years. The sea comes up, and the whole museum sinks under the water. Fish swim past your face. Pod seven just keeps running. Its tiny battery was built to last a thousand years. Nobody thought anyone would test that."),
("c04", "c04_n5", "N", "Six hundred years. The water goes away. A forest grows over the ruins. And then a new city grows on top of the forest. Higher. And higher. And higher."),
("c04", "c04_n6", "N", "One thousand years. Deep under the new city, in the dark, a small green light turns on. Battery, zero percent. Door, open."),
# c05 waking
("c05", "c05_n1", "N", "You wake up coughing. Your hands are blue. Your phone is still in your pocket. One percent battery. No signal. Last message from Mia, one thousand years ago. Where are you?"),
("c05", "c05_n2", "N", "A flashlight hits your face. Someone in diving goggles is standing in front of the pod, holding a robot arm like a sword. She screams something you don't understand at all."),
("c05", "c05_n3", "N", "English has changed in a thousand years. So she taps the bracelet on her wrist, and it starts translating."),
("c05", "c05_zia2", "ZIA", "You are alive? You were a museum statue! I came down here for scrap metal!"),
("c05", "c05_n4", "N", "Her name is Zia. She is a ruin diver. She digs through the old world and sells what she finds. And today, she found you."),
# c06 the future
("c06", "c06_n1", "N", "She takes you up an elevator that never seems to end. Ten minutes later, the doors open, and your brain stops working."),
("c06", "c06_n2", "N", "Buildings two kilometers tall. Trains flying between them with no rails. Dogs walking themselves. And the moon has lights on it. Somebody lives on the moon now."),
("c06", "c06_n3", "N", "You order a burger. A machine prints it in four seconds. It tastes like a burger made by someone who read about burgers."),
("c06", "c06_n4", "N", "Then you walk into a museum about your century. Your old phone is behind glass. A fidget spinner has its own room and a guard. A sign under a shopping cart says, Ancient war chariot."),
("c06", "c06_zia3", "ZIA", "So people really used to eat food that grew out of the ground? Like, from dirt?"),
# c07 no plants
("c07", "c07_n1", "N", "And that is when you notice it. The parks are plastic. The trees are screens. There is not one living plant in the whole city."),
("c07", "c07_n2", "N", "Zia explains. Three hundred years ago, a sickness called the Grey Blight killed every plant on Earth. Every field. Every forest. Every seed in every seed bank. All gone in one summer."),
("c07", "c07_n3", "N", "Since then, everything is printed. Food, wood, even air in some cities. And everyone has forgotten what a real apple tastes like."),
("c07", "c07_n4", "N", "You look down at the jar in your hands. Apple. Sunflower. Tomato. And one strawberry. Frozen with you, sealed since twenty twenty six. Older than the blight. Clean."),
("c07", "c07_zia4", "ZIA", "Leo. Do you understand what you are holding? That is the only real food left in the universe."),
# c08 Chronos
("c08", "c08_n1", "N", "Your phone uses its last one percent to send a signal. A thousand year old phone, waking up in the city. Somebody notices."),
("c08", "c08_n2", "N", "That somebody is Victor Vance, the owner of Chronos. Chronos owns every food printer on Earth. If people could grow food again, Chronos would be worth nothing."),
("c08", "c08_vance1", "VANCE", "Welcome to the future, young man. Give me the jar, and you'll never have to work a day in your life. Ten million credits. A tower. Your own robot army."),
("c08", "c08_leo2", "LEO", "And what will you do with the seeds?"),
("c08", "c08_vance2", "VANCE", "Grow them. Behind a very big wall. One apple will cost a million credits. Everybody gets to dream about it."),
("c08", "c08_n3", "N", "You look at Zia. She has never tasted fruit in her life. Neither has anyone she knows. You say no."),
# c09 the chase
("c09", "c09_n1", "N", "Vance smiles and presses one button. Every screen in the city shows your face. Wanted. Ancient thief. Every door locks. Every robot turns around."),
("c09", "c09_n2", "N", "You run. Zia knows every shortcut. Through a cloud kitchen. Across a robot car wash. Over the roof of a flying train going three hundred kilometers an hour."),
("c09", "c09_n3", "N", "And then the bridge of light ends. Here we are again. Behind you, the robots. Below you, two hundred floors of nothing."),
("c09", "c09_zia5", "ZIA", "Trust me. Jump!"),
("c09", "c09_n4", "N", "You jump. You fall for three whole seconds. Then you land on something soft. A garbage drone, flying home with a full load. It smells terrible. You are alive."),
# c10 the cost
("c10", "c10_n1", "N", "The drone takes you to the edge of the city, to a broken old building. Zia's hideout. And on the door, an old metal sign. Doctor Mia Hart. Cryo lab."),
("c10", "c10_n2", "N", "Inside, a dusty projector wakes up when it sees your face. A hologram appears. An old woman. Grey hair. Your mom's eyes. It's Mia. Ninety years old."),
("c10", "c10_miaold1", "MIAOLD", "Leo. If you see this, the pod worked. I'm sorry I couldn't wait for you. I tried. I grew old trying. I kept your seat at the table every single dinner."),
("c10", "c10_miaold2", "MIAOLD", "Mom never stopped looking either. She was so proud of you. And Leo? You were late. But you're not too late. Plant my seeds."),
("c10", "c10_n3", "N", "Everyone you ever knew lived their whole life and died while you slept. You sit in the dust for a long time. Zia doesn't say anything. She just sits next to you."),
# c11 planting
("c11", "c11_n1", "N", "The next morning, you walk into the biggest plastic park in the city. With a shovel. In front of everyone."),
("c11", "c11_n2", "N", "Zia hacks every screen in the city and shows it live. Ten million people watch you dig through the plastic, find real dirt underneath, and plant the seeds one by one."),
("c11", "c11_n3", "N", "Vance's robots arrive. And then they stop. Because between them and you, a crowd is standing. Thousands of people. Holding hands. Nobody moves."),
("c11", "c11_vance3", "VANCE", "Arrest them! All of them!"),
("c11", "c11_war2", "WARDEN", "Error. Too many humans. Waiting for instructions."),
("c11", "c11_n4", "N", "Three days later, something tiny and green comes out of the dirt. The first plant on Earth in three hundred years. People cry over a sunflower. Vance's company is gone by the summer."),
# c12 the ending
("c12", "c12_n1", "N", "One year later, you bite into the first apple in three hundred years. Zia takes a bite too. She makes a face like she just found out colors exist."),
("c12", "c12_zia6", "ZIA", "This is the best thing I ever ate. Why did you people ever stop eating these?"),
("c12", "c12_n2", "N", "You are famous now. The boy who brought back the trees. But at night, you still go back to Mia's hologram. And one night, it says something new."),
("c12", "c12_miaold3", "MIAOLD", "Leo. Under the lab, there is a second machine. I built it for you. It can go back. Only once. It was never tested."),
("c12", "c12_n3", "N", "Behind the wall, a door opens. A pod. A screen. And one date, blinking. The day you got frozen. So, would you go back to your family, or stay and save the future? Tell us in the comments."),
]
if __name__ == "__main__":
    w = sum(len(t.split()) for *_, t in L); print(len(L), "lines,", w, "words, ~", round(w / 160, 1), "min")
VOICES = {"N": dict(ref="narrator.wav", exag=.6), "LEO": dict(ref="max.wav", exag=.6), "MIA": dict(ref="lily.wav", exag=.7, fx="kid"),
          "MIAOLD": dict(ref="mom.wav", exag=.55, fx="old"), "MOM": dict(ref="mom.wav", exag=.75), "ZIA": dict(ref="zia.wav", exag=.7),
          "VANCE": dict(ref="kai.wav", exag=.7), "WARDEN": dict(ref="news.wav", exag=.4, fx="robot")}

LINE_TEMPO = {"c08_leo2": .86}   # Chatterbox rushed this short question (5.6 w/s)

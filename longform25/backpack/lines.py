"""What If Your Backpack Got 10 Pounds Heavier Every Day? — IFNation house format (story-longform), HYBRID look
(3D Blender sets + 2D IFN cast billboards, longform3d/hybrid). Script v1, 2026-12-12.
Topic picked by the owner from the 2026-12-12 outlier scan ("1,000-Pound Weights for 10 Years" 7.3M / 100x,
"Backpack Got 1 Pound Heavier Every Day" 233k / 38x). Our own angle: a kid, a backpack that won't come off, a family heart.
RULES OF THE WORLD (never explained on screen):
 1. Day 1: an old backpack appears on your back. The buckles won't open. Nobody else can lift it.
 2. Every midnight it gets exactly 10 pounds heavier. Your body gets just strong enough to carry it.
 3. Nobody ever tries to CUT the straps — until the climax.
THE NUMBER (in-world only, never a caption): bathroom scale every morning, school nurse scale, gym scale, TV scoreboard,
truck scale. Day 1 = 10 lb · Day 30 = 300 · Day 100 = 1,000 · Day 180 = 1,800 · Day 250 = 2,500 · Day 365 = 3,650.
Cast: YOU = BEN (12, BLUE hoodie — house hero, nobody else wears blue), LILY (7, little sister, red hoodie, two puffs,
gives you a small plastic STAR keychain), JAY (12, best friend, green hoodie, glasses, science nerd, knows facts),
MOM (teal cardigan), DAD (grey sweater, builder; the house is the one Grandpa built), MR. COLE (old man in the elevator, cane),
TV HOST (gold jacket), crowds, firefighters.
Heart object: Lily's star keychain clipped on the bag (c02 → c04 → c10 → c12 → c13).
Big images (new set every 60–90 s): bedroom + bathroom scale; school street + bus that tilts; stairs + piano;
tug of war vs 200 kids; TV studio + fire truck pull; mall glass elevator; cracked gym floor; bedroom floor crashing into
the kitchen; garage at night; old river bridge + tilting school bus + fire axe; morning bathroom (mirror of c02).
L = [(chapter, id, speaker, text)]"""
L = [
# c01 HOOK — EMO: panic, tension. Day 365. Old river bridge cracking, a yellow school bus hanging over the edge, Lily inside,
# you on the bus's back bumper, a 3,650-lb backpack, Jay running with a red fire axe.
("c01", "c01_n1", "N", "Your backpack weighs as much as a car. You're sitting on the back of a school bus that's hanging off a bridge."),
("c01", "c01_n2", "N", "The only thing keeping it from falling into the river is you. And the heaviest backpack in the world. Your little sister is still inside."),
("c01", "c01_n3", "N", "Your best friend is running at you with an axe. And you're the one who told him to do it. A year ago, this backpack weighed ten pounds."),
# c02 DAY 1 — EMO: confusion, comedy. Your bedroom morning, an old canvas backpack on your back, buckles won't open, bathroom scale.
("c02", "c02_n1", "N", "Your name is Ben. You're twelve. One morning you wake up, and there's an old backpack on your back. You didn't put it there."),
("c02", "c02_n2", "N", "The buckles won't open. Dad tries pliers. Mom tries butter. Your little sister Lily clips a plastic star on it."),
("c02", "c02_lily1", "LILY", "For good luck."),
("c02", "c02_dad1", "DAD", "Okay. Nobody panic. It's just a backpack."),
("c02", "c02_n3", "N", "You step on the bathroom scale. The backpack weighs ten pounds. The next morning, twenty. The morning after that, thirty."),
# c03 AT FIRST — EMO: fun, jokes. School hallway, nurse's office, lunchroom, PE class.
("c03", "c03_n1", "N", "At first, it's amazing. Doctors say a kid's backpack should weigh less than fifteen percent of his body. By day five, yours is already illegal."),
("c03", "c03_n2", "N", "But your body is weird. Every night, your muscles grow back a little thicker. Just enough. In PE, you climb the rope in four seconds. The coach checks his stopwatch twice."),
("c03", "c03_n3", "N", "Your best friend Jay tries to lift the backpack. He can't even move it. He lies on the floor for a while."),
("c03", "c03_jay1", "JAY", "I'm fine. I live here now."),
# c04 DAY 30 — EMO: warmth, comedy. Morning street, school bus tilting when you step in, walking to school with Lily on your shoulders.
("c04", "c04_n1", "N", "On day thirty, it's three hundred pounds. You step onto the school bus, and the whole bus leans to one side. The driver points at the door."),
("c04", "c04_n2", "N", "So you walk. Every morning, you carry Lily to school on top of your backpack. She calls it the throne. She waves at people like a queen."),
("c04", "c04_lily2", "LILY", "Faster, horse! The queen is late!"),
("c04", "c04_n3", "N", "Your bed starts to creak. You sleep on the floor. Jay looks at your arms."),
("c04", "c04_jay2", "JAY", "Cool. But I like being normal."),
# c05 DAY 100 — EMO: triumph, crowd joy. Neighbor's stairs + grand piano; school field tug of war, you vs 200 kids.
("c05", "c05_n1", "N", "Day one hundred. A thousand pounds. That's about what a grand piano weighs. The new neighbors need theirs on the third floor. You carry it up. On top of the backpack."),
("c05", "c05_n2", "N", "At field day, it's you against the entire school in tug of war. Two hundred kids. You don't even pull. You just sit down. Two hundred kids slide across the grass into the mud."),
("c05", "c05_n2b", "N", "The principal gives you a medal. It's the first time anyone has ever been happy to see you sit down."),
("c05", "c05_n3", "N", "Somebody films it. Ten million views by dinner. The internet calls you Backpack Boy."),
# c06 THEN BIGGER — EMO: glamour, excitement. TV studio, live audience 500, LIVE scoreboard; pulling a fire truck; signing posters.
("c06", "c06_n1", "N", "Then it gets bigger. A TV show flies you to the city. Five hundred people in the audience. A scale the size of a car."),
("c06", "c06_host1", "HOST", "Fifteen hundred pounds! On a twelve year old! Is he even human?"),
("c06", "c06_n2", "N", "You pull a fire truck across the stage with one rope. The audience screams your name. A sneaker company sends you a check with five zeros. Mom cries. Dad frames it."),
("c06", "c06_dad2", "DAD", "That's my boy! Backpack Boy!"),
("c06", "c06_n3", "N", "But you're so busy, you stop carrying Lily to school. She walks next to you now, holding the star on your strap."),
# c07 THE TURN — EMO: pride, then horror. Day 180, mall glass elevator, sign MAX 2,500 LB, fans pile in, cable snaps, brakes.
("c07", "c07_n1", "N", "Not everybody is happy that your backpack keeps getting heavier. Day one eighty. You're signing posters at the mall, on the top floor."),
("c07", "c07_n2", "N", "There's a glass elevator. A sign says, maximum twenty five hundred pounds. Your backpack is eighteen hundred. Twelve fans squeeze in with you. You do the math. You get in anyway."),
("c07", "c07_cole1", "COLE", "Room for one more, son?"),
("c07", "c07_ben0", "BEN", "Sure. Get in."),
("c07", "c07_n3", "N", "The cable snaps. The elevator falls two floors before the safety brakes catch it. Elevators have had those brakes for a hundred and seventy years. They still can't stop everything. An old man, Mr. Cole, breaks his wrist."),
# c08 COST WAVE 1 — EMO: guilt, then lying. News lower third, school gym, floor cracking under you, principal's office, Jay suspended.
("c08", "c08_n1", "N", "The news asks how much the backpack weighs. You lie. You say twelve hundred."),
("c08", "c08_n2", "N", "Two weeks later, the school gym floor cracks under you in a long line. The principal wants to know why. Jay had a science project on that floor. A box of baking soda volcanoes."),
("c08", "c08_ben1", "BEN", "It was Jay's volcano."),
("c08", "c08_jay4", "JAY", "Ben. Tell them. Please."),
("c08", "c08_n2b", "N", "You look at the floor. The crack runs right under your feet."),
("c08", "c08_n3", "N", "Jay gets suspended for a week. When he comes back, he sits at a different table."),
# c09 COST WAVE 2 — EMO: shock, shame. Day 250, your bedroom at night, the floor gives way, you crash into the kitchen; garage.
("c09", "c09_n1", "N", "Day two fifty. Twenty five hundred pounds. At three in the morning, your bedroom floor gives up. You fall straight into the kitchen. On top of the table Grandpa built."),
("c09", "c09_n2", "N", "Dad stands in the dust in his pajamas. He doesn't yell. He just picks up a piece of the table."),
("c09", "c09_dad3", "DAD", "Grandpa built this with his own hands. You knew it was too heavy."),
("c09", "c09_n3", "N", "The sneaker money goes to fixing the house. You sleep in the garage now, on the concrete. It's the only floor that holds you."),
# c10 LOW POINT — EMO: loneliness. Garage at night, one bulb, a cupcake with one candle, phone with zero new messages; the star.
("c10", "c10_n1", "N", "On your thirteenth birthday, the TV show sends a text. Sorry. Old news. Jay doesn't text at all."),
("c10", "c10_n2", "N", "You sit in the garage with one cupcake and one candle. You can lift a car. But you can't lift the garage door without waking everybody up."),
("c10", "c10_n2b", "N", "Through the wall, you hear Lily ask Mom if Ben is still Backpack Boy. Mom doesn't answer."),
("c10", "c10_n3", "N", "You look at the plastic star on your strap. Lily doesn't ask for the throne anymore. Nobody asks you for anything anymore."),
# c11 CLIMAX — EMO: danger, courage. Day 365, field trip, old river bridge, bus breaks the railing, front hangs over the water,
# 20 kids inside incl. Lily, crowd of 300 on the bank, news helicopter LIVE, fire trucks 20 minutes away.
("c11", "c11_n1", "N", "Day three sixty five. Lily's class goes on a field trip. You walk behind the bus, like always. On the old river bridge, a tire bursts."),
("c11", "c11_n2", "N", "The bus smashes through the railing. The front wheels hang over the river. Twenty kids inside. Lily is in the back window, holding her star sticker against the glass."),
("c11", "c11_n3", "N", "The fire trucks are twenty minutes away. Three hundred people on the riverbank. A news helicopter, live. The bus tips a little more."),
("c11", "c11_n4", "N", "You weigh more than a car now. If you step on the bridge, it might break. Then Jay is next to you. Out of breath."),
("c11", "c11_jay3", "JAY", "Bridges are strongest over the pillars! Walk on the pillars!"),
("c11", "c11_ben3", "BEN", "I'm too heavy, Jay."),
("c11", "c11_jay3b", "JAY", "Then be heavy in the right place."),
("c11", "c11_n5", "N", "You walk on the pillars. The bridge groans. You sit on the back bumper of the bus, and the back of the bus slams down. The front lifts out of the air."),
("c11", "c11_n6", "N", "Kids climb out over your shoulders, one by one. Nineteen. Lily is last. You grab her. And then the bridge under the bus cracks. The bus slides. The strap of your backpack is caught on the bumper. It's taking you with it."),
# c12 DECISION — EMO: sacrifice. Fire axe, Jay swings, straps cut, the backpack + empty bus fall into the river, splash, silence.
("c12", "c12_n1", "N", "Nobody ever tried to cut the straps. Because without the backpack, you're just a kid again."),
("c12", "c12_ben2", "BEN", "Jay. Cut the straps."),
("c12", "c12_n2", "N", "Jay swings the axe. One strap. Two. The empty bus and the heaviest backpack in the world go over the edge together. The splash is taller than the bridge."),
("c12", "c12_n2b", "N", "For one second, everything is quiet. Three hundred people. A helicopter. And nobody says a word."),
("c12", "c12_n3", "N", "You fall backward with Lily on your chest. The star keychain is in her fist. She pulled it off just in time."),
# c13 RESOLUTION + MIRROR — EMO: relief, warmth. Hospital visit, school lunch table, house rebuilt, morning bathroom scale.
("c13", "c13_n1", "N", "Now, your muscles start shrinking after a couple of weeks without the weight. You don't mind. You visit Mr. Cole and carry his groceries. Normal groceries."),
("c13", "c13_n2", "N", "You tell the principal the truth about the gym. Jay sits at your table again. He brings two volcanoes."),
("c13", "c13_n3", "N", "You and Dad build a new kitchen table. It's a little crooked. Dad says Grandpa's was too."),
("c13", "c13_n4", "N", "On Monday, you step on the bathroom scale. Just you. Lily clips her star on your new school bag. It weighs nothing. You carry her to school anyway."),
("c13", "c13_lily3", "LILY", "The throne is back!"),
("c13", "c13_n5", "N", "So would you want a backpack that got ten pounds heavier every day?"),
]

if __name__ == "__main__":
    import re
    w = sum(len(re.findall(r"[\w']+", t)) for *_, t in L)
    d = sum(len(re.findall(r"[\w']+", t)) for _, _, s, t in L if s != "N")
    print(f"{len(L)} lines, {w} words, dialogue {d} ({100*d/w:.0f} %), ~{w/170:.1f} min at real pace")

VOICES = {"N": dict(ref="narrator.wav", exag=.6), "BEN": dict(ref="max.wav", exag=.65), "JAY": dict(ref="kai.wav", exag=.6),
          "LILY": dict(ref="lily.wav", exag=.7, fx="kid"), "DAD": dict(ref="doctor.wav", exag=.6),
          "HOST": dict(ref="host.wav", exag=.8), "COLE": dict(ref="principal.wav", exag=.55, fx="old")}
LINE_TEMPO = {}

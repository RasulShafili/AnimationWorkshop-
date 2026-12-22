"""What If You Secretly Healed Everyone You Touched? — island/rankzero look, Miko-style narration. Script v3 (critic pass), 2026-12-22.
Status: SCRIPT ONLY, waiting for the owner's OK. Outline source: research/backlog/OUTLINE_2.md (changed, see NOTES.md).
NARRATION: SECOND PERSON ("you" = Ben, 17, light skin, BLUE hoodie), present tense, warm, dry small jokes.
POWER (never explained): bare skin touch heals in 3 s, soft GOLD light under the skin. Never works on himself.
PRICE (one line, c03_n6): scraped knee = a yawn, broken leg = a nap. Rosie's fever at 6 = four days asleep.
CHAIN (planted as a joke, c03_n8): it passes through held hands, and so does the price.
WHY HE HIDES: Rosie would ask him to save everyone, and he can't say no to her.
HEART OBJECT: the wool gloves Rosie knitted at 7; the LEFT one has SIX fingers. c02 plant, c05 pulled off with his teeth, c08 new pair.
RUNNING GAGS: Omar's soup excuse -> the soup wins a prize; the kit (backpack -> trolley -> hospital bed on wheels); "Do you do cars?" parrot.
CAST: BEN, OMAR, ROSIE (14), AMARA (nurse, Omar's mom), PIKE (angry grandpa), VOSS (grey suit, counts beds), IVY (5),
silent: TEO (7, drums), NIA (runner), COOK, old couple, hiccup man.
TURN 40 %: empty beds close the hospital. MIDPOINT: Rosie's show is LIVE, eleven people see the gold; she doesn't delete it. LOW 70 %: twelve days asleep. CLIMAX: chain of hands.
L = [(chapter, id, speaker, text)]"""
L = [
# c01 COLD OPEN — a collapsed footbridge in a wide river, evening gold; foil blankets, a line of hurt runners to the horizon
("c01", "c01_n1", "N", "A bridge has just fallen into the river. Three hundred people are hurt. The ambulances are stuck on the wrong side."),
("c01", "c01_n2", "N", "You put your bare hand on a stranger's broken leg. Gold light. Three seconds. He stands up."),
("c01", "c01_n3", "N", "You secretly heal everyone you touch. You've hidden it for eleven years."),
("c01", "c01_n4", "N", "It takes something out of you every time. And there are two hundred and ninety-nine to go."),
("c01", "c01_n5", "N", "By tonight, the whole world will know what your hands can do. And you won't be able to lift them."),
("c01", "c01_n6", "N", "Six weeks earlier, you're pushing a very angry grandpa up a hill."),

# c02 SETUP — St. Wren's, small white hospital above the sea, July sun
("c02", "c02_n1", "N", "On Saturdays, you work at Saint Wren's, a tiny hospital above the sea. You push beds, laundry and Mister Pike."),
("c02", "c02_pk1", "PIKE", "Faster! I'm not getting younger!"),
("c02", "c02_n2", "N", "Mister Pike has a bad hip and a very good voice. He grabs your bare wrist, to shout at you better."),
("c02", "c02_n3", "N", "Gold light. Three seconds. He gets up, walks away, and forgets to finish shouting."),
("c02", "c02_o1", "OMAR", "It's the soup! It's the new soup!"),
("c02", "c02_n4", "N", "That's Omar, your best friend. He once broke his thumb and high-fived you anyway. He's the only one who knows."),
("c02", "c02_a1", "AMARA", "Gloves, Ben? It's July!"),
("c02", "c02_n6", "N", "She's Omar's mom. You wear them all year. Rosie, your sister, knitted them when she was seven. The left one has six fingers."),
("c02", "c02_n7", "N", "Rosie is fourteen now. She films puppet shows for the sick kids. She has eleven followers. Three are puppets."),
("c02", "c02_r1", "ROSIE", "If you could fix all of them, and you didn't... is that your fault?"),
("c02", "c02_b1", "BEN", "Depends what it costs."),
("c02", "c02_n8", "N", "She doesn't know. When she was three, she had a terrible fever. You held her hand all night."),
("c02", "c02_n9", "N", "In the morning, she was jumping on the bed. You didn't wake up for four days."),
("c02", "c02_n10", "N", "She calls it the week you got sick. If she knew, she'd ask you to save everyone. And you'd say yes."),
("c02", "c02_n11", "N", "Then a boy in bed nine asks you to sign his cast."),

# c03 AT FIRST AMAZING — one secret heal every 8-12 s
("c03", "c03_n1", "N", "Teo is seven. Both his arms are in plaster. All he wants is to play the drums."),
("c03", "c03_n2", "N", "One glove off. One finger is enough."),
("c03", "c03_n3", "N", "At two in the morning, the hospital wakes up to a drum solo."),
("c03", "c03_o1", "OMAR", "Growth spurt! Very normal!"),
("c03", "c03_n4", "N", "At first, it's the best secret in the world. You cure a man who's had hiccups for nine years. He misses them."),
("c03", "c03_n6", "N", "There's a price, though. A scraped knee costs you a yawn. A broken leg costs you a nap."),
("c03", "c03_n7", "N", "So Omar carries an emergency kit. Eleven sandwiches, a pillow and a megaphone."),
("c03", "c03_o2", "OMAR", "WAKE UP, BEN!"),
("c03", "c03_n8", "N", "You help an old lady down the stairs. Her bad knee is fixed. So is her husband's. He was only holding her hand."),
("c03", "c03_o3", "OMAR", "Two for one! Like pizza!"),
("c03", "c03_n10", "N", "You fix Nia's broken foot. Now she can run the city marathon. She cries. You pretend to tie your shoe."),
("c03", "c03_n12", "N", "The soup wins a prize. Nobody has ever finished it before."),
("c03", "c03_n13", "N", "By week three, every bed is empty. You've never been so tired. Or so proud."),
("c03", "c03_n14", "N", "Then a man in a grey suit walks in. And he starts counting the beds."),

# c04 THE TURN — the kindness closes the hospital
("c04", "c04_v1", "VOSS", "An empty hospital is just a very expensive hotel."),
("c04", "c04_n1", "N", "Mister Voss explains it. No patients, no money. In thirty days, Saint Wren's will close."),
("c04", "c04_n2", "N", "The cook goes first. He puts his soup prize in a cardboard box and carries it out like a baby."),
("c04", "c04_n3", "N", "You did that. With the kindest thing you've ever done."),
("c04", "c04_n4", "N", "The next letter is for Nurse Amara."),
("c04", "c04_a1", "AMARA", "Twenty years. And it all fits in one box."),
("c04", "c04_o1", "OMAR", "You fixed a stranger's hip. And you broke my mom."),
("c04", "c04_n5", "N", "He leaves without the kit. You eat a sandwich. It tastes like nothing."),
("c04", "c04_n6", "N", "There's only one way to save a hospital. It needs sick people. So you have to stop."),
("c04", "c04_n7", "N", "You could still heal a few. But which ones? The boy who coughs all night, or the girl behind the curtain?"),
("c04", "c04_n8", "N", "So you choose nobody. Gloves on. The beds fill up, and Voss stops counting. Nobody calls Amara back."),
("c04", "c04_n9", "N", "On day four, the girl behind the curtain starts saying good night to your shoes. You last six days."),

# c05 MIDPOINT — Rosie sees the gold
("c05", "c05_n1", "N", "The girl behind the curtain is Ivy. She's five. She has bad lungs and a favourite puppet."),
("c05", "c05_n2", "N", "Friday night. Rosie's puppet show. She's live, for all eleven followers. You're just the boy with the laundry."),
("c05", "c05_n3", "N", "Then Ivy stops laughing. She can't get any air. The machine screams. The doctor is two floors down."),
("c05", "c05_n4", "N", "You look at the door. You look at the camera. And you pull off your glove with your teeth."),
("c05", "c05_n5", "N", "Gold light. Three seconds. Ivy takes the biggest breath of her life."),
("c05", "c05_i1", "IVY", "Your hand is a lamp."),
("c05", "c05_n6", "N", "Behind you, something soft hits the floor. It's a puppet."),
("c05", "c05_r1", "ROSIE", "The week you got sick. That was me."),
("c05", "c05_n7", "N", "You nod. Eleven years, and it ends with one nod."),
("c05", "c05_r2", "ROSIE", "How many people did you walk past?"),
("c05", "c05_b1", "BEN", "All of them."),
("c05", "c05_n8", "N", "She doesn't shout. At home, she could still delete the video. But she thinks about all the other beds."),
("c05", "c05_n9", "N", "At bedtime, eleven people have seen it. By breakfast, nine million."),

# c06 COST WAVE 2 + LOW POINT
("c06", "c06_n1", "N", "By noon, the line outside your house reaches the next town."),
("c06", "c06_n2", "N", "You start with the worst ones. Then a man pushes to the front with a paper cut."),
("c06", "c06_n3", "N", "Somebody brings a parrot. Somebody else asks if you do cars."),
("c06", "c06_n4", "N", "There's no Omar. So no sandwiches, and nobody to say stop. After nineteen hours, your hands are shaking."),
("c06", "c06_r1", "ROSIE", "Go home! All of you! He's a person!"),
("c06", "c06_b1", "BEN", "You wanted a hero, Rosie. Get in line."),
("c06", "c06_n5", "N", "Her face changes. Out of everyone you met today, she's the only one you hurt."),
("c06", "c06_n6", "N", "Then your knees fold. And the gold goes out."),
("c06", "c06_n7", "N", "You sleep for twelve days. The crowd goes home. Nobody leaves a card. Somebody leaves the parrot."),
("c06", "c06_n8", "N", "There's one patient left in Saint Wren's. You."),
("c06", "c06_n8b", "N", "Omar comes on day two. He's still angry. He brings sandwiches anyway."),
("c06", "c06_o1", "OMAR", "This doesn't mean we're talking."),
("c06", "c06_n9", "N", "Rosie sits by your bed every night, knitting. She's still terrible at it."),
("c06", "c06_r2", "ROSIE", "I wanted them to see how good you are. I forgot you could run out."),
("c06", "c06_b2", "BEN", "I'm sorry. About the line."),
("c06", "c06_r3", "ROSIE", "I know. You said it in your sleep. Nine times."),
("c06", "c06_n10", "N", "Then all the windows shake. Down in the valley, the bridge falls."),

# c07 CLIMAX
("c07", "c07_n1", "N", "It's marathon day. The road is gone. The only hospital on this side is yours."),
("c07", "c07_r1", "ROSIE", "No. Ben, no. This time you won't wake up."),
("c07", "c07_b1", "BEN", "I know what it costs."),
("c07", "c07_n6", "N", "Omar doesn't argue. He takes the brake off your bed, and jumps on."),
("c07", "c07_n3", "N", "And that's how you got here. One bare hand. One stranger."),
("c07", "c07_n4", "N", "Two. Three. Nia, both ankles. At seven, you're on your knees. At eleven, the gold starts to flicker."),
("c07", "c07_n5", "N", "A broken leg costs a nap. Three hundred cost everything you have. Then somebody picks up the megaphone."),
("c07", "c07_o1", "OMAR", "TWO FOR ONE! BEN! LIKE PIZZA!"),
("c07", "c07_n7", "N", "The old lady on the stairs. Her husband, just holding her hand."),
("c07", "c07_n8", "N", "In eleven years, everybody has taken your hand. Nobody has ever held it."),
("c07", "c07_b2", "BEN", "Rosie. Take my hand."),
("c07", "c07_n9", "N", "She takes it. She grabs Nia. Nia grabs the cook. The cook grabs Mister Pike, who shouts at everyone to hurry up."),
("c07", "c07_o2", "OMAR", "LEFT HAND! RIGHT HAND! NOBODY LETS GO!"),
("c07", "c07_n10", "N", "Even Mister Voss is in the line. He was running the marathon. In the suit."),
("c07", "c07_n11", "N", "Three hundred people. One long line."),
("c07", "c07_n12", "N", "And the gold jumps. Hand to hand to hand, down the whole riverbank, like somebody is lighting candles."),
("c07", "c07_n13", "N", "Bones click. Bruises fade. And the price runs down the line too. Everybody pays one tiny piece."),
("c07", "c07_n14", "N", "Nobody sleeps for four days. Three hundred people just yawn. All at the same time."),
("c07", "c07_n15", "N", "You can't lift your hands anymore. You don't have to. Somebody is holding both of them."),

# c08 RESOLUTION + MIRROR
("c08", "c08_n1", "N", "Now, when somebody gets hurt, the whole town comes and holds hands. It isn't in any medical book."),
("c08", "c08_n2", "N", "Mister Voss changed one rule. Saint Wren's gets its money for every empty bed."),
("c08", "c08_n3", "N", "Nurse Amara runs the whole hospital. The cook is back. The soup is still terrible."),
("c08", "c08_n4", "N", "Omar takes naps in the emergency kit. The parrot works at the front desk. It asks about your car."),
("c08", "c08_n5", "N", "One evening, Rosie trips on the hospital steps and scrapes her knee. You reach out your hand."),
("c08", "c08_r1", "ROSIE", "Plaster. Like normal people."),
("c08", "c08_n6", "N", "So you put it on. Crooked. With a dinosaur. It costs you nothing."),
("c08", "c08_n7", "N", "Then she gives you the thing she was knitting. New gloves. Six fingers. On both."),
("c08", "c08_r2", "ROSIE", "For winter. Only for winter."),
("c08", "c08_n8", "N", "So would you heal everyone you touched... if every one of them cost you a piece of yourself?"),
]

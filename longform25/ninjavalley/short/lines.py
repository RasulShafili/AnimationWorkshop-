"""~45-s Short for 'What If You Trained 1,000 Years to Become the Dragon Warrior?' — series template "Except Ben".
Film lines reused (REUSE) to keep ElevenLabs new chars <= 400; closing s6_n1 = s1_n1 + s1_n2 joined (same take)."""
L = [
("s1", "s1_n1", "N", "In this town, a thousand years of training takes one night. Everybody is too scared to open the gate."),
("s1", "s1_n2", "N", "Except Ben."),
("s2", "s2_n1", "N", "Why does a seventeen-year-old have a beard down to his knees?"),   # film c01_n0
("s2", "s2_b1", "BEN", "Yes. One thousand years."),                                         # film c01_b1
("s3", "s3_n1", "N", "Year ten, he catches a falling petal. Year two hundred, he runs on water. Year five hundred, he splits a waterfall."),
("s4", "s4_n1", "N", "Back at school, he catches all twenty dodgeballs."),
("s5", "s5_tv", "NEWS", "Who is the Dragon Warrior? Tonight, the national champion wants to find out. Live."),  # film c04_tv
("s5", "s5_n1", "N", "Watch the full video on our channel."),
("s6", "s6_n1", "N", "In this town, a thousand years of training takes one night. Everybody is too scared to open the gate. Except Ben."),
]
REUSE = {"s2_n1": "c01_n0", "s2_b1": "c01_b1", "s5_tv": "c04_tv"}
JOIN = {"s6_n1": ("s1_n1", "s1_n2")}

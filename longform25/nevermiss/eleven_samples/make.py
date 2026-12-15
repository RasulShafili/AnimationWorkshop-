import sys; sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import tts
HOOK = ("Sixty thousand people are screaming your name. Three seconds left. The score is tied, and the ball is in your hands. "
        "[pause] In thirty days, you haven't missed a single shot. Not one. "
        "[quietly] But tonight, you're going to throw this ball at the one thing in the stadium that isn't the hoop.")
S = [
 ("N_brian", HOOK, "nPczCjzI2devNBz1zQrb", .45),
 ("N_eric", HOOK, "cjVigY5qzO86Huf0OWal", .45),
 ("BEN_liam", "[cocky] Nobody comes to watch you. [pause] [determined, breathless] Not the hoop.", "TX3LPaxmHKxFdv7VOQHJ", .35),
 ("MAYA_jessica", "[teasing] Show off. [pause] [shy, breathless, smiling] Best miss ever.", "cgSgspJ2msm6clMCkdW9", .35),
]
tot = 0
for name, text, vid, st in S:
    tot += tts(text, vid, f"eleven_samples/{name}.mp3", stability=st); print(name, "ok")
print("chars", tot)

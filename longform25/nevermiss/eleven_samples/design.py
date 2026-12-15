import sys, base64, json; sys.path.insert(0, "/home/rasul/Desktop/Animations/tools/eleven")
from eleven_tts import client
Q = " Natural, clear, expressive voice for an animated movie. Studio quality, close mic."
D = {
 "BEN": ("A young American man, about 18, high-school senior. Warm, a little cheeky and confident, can sound guilty or brave." + Q,
         "Mom, I swear I didn't break the window this time. Okay, maybe a little. But look, I made a hundred shots in a row! I can teach you. I just look. Not the hoop."),
 "MAYA": ("A young American woman, about 18. Sweet, bright, playful and a little shy, smiles while she talks." + Q,
          "Hey, you dropped this. It's a paper plane that says hi. Show off. Did you really throw it from the back row? I liked you better before. Best miss ever."),
 "OMAR": ("A young American man, about 18, best friend. Calm, hard-working, slightly deeper voice, honest and warm." + Q,
          "How do you do it? Then no thanks, I'll do it my way. You didn't pass me the ball once. Not once! Good luck. You won't need it."),
 "ROSIE": ("A young American woman, about 18, the younger sister. Lively, excited, sincere and youthful, clear pronunciation, higher voice." + Q,
           "I made you a ball out of Dad's old socks. So you stop breaking windows. Again! From the bathroom! It took me three days to sew it."),
 "TOMMY": ("A young American man, about 18, basketball team captain. Tough but heartbroken, holding back tears." + Q,
           "We trained all year for this game. My mom drove four hours to get here. The scout was going to watch me play. That was my one chance."),
}
ids = {}
for who, (desc, text) in D.items():
    r = client.text_to_voice.design(voice_description=desc, text=text, model_id="eleven_ttv_v3")
    for k, p in enumerate(r.previews, 1):
        open(f"design_{who}_{k}.mp3", "wb").write(base64.b64decode(p.audio_base_64))
        ids[f"{who}_{k}"] = p.generated_voice_id
    print(who, len(r.previews), "previews", flush=True)
json.dump(ids, open("design_ids.json", "w"), indent=1)

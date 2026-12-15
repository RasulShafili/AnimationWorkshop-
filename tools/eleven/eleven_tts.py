"""ElevenLabs TTS helper for our films. Key: ELEVENLABS_API_KEY from Animations/.env (loaded here, never printed).
Usage as module: tts(text, voice_id, out_path, model="eleven_v4", stability=.4, prev=None, nxt=None) -> chars used.
CLI: python3 eleven_tts.py voices   (lists premade voices the free plan can use)"""
import sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[2] / ".env")
from elevenlabs import ElevenLabs, VoiceSettings

client = ElevenLabs()


def tts(text, voice_id, out, model="eleven_v4", stability=.4, similarity=.75, prev=None, nxt=None):
    audio = client.text_to_speech.convert(
        text=text, voice_id=voice_id, model_id=model, output_format="mp3_44100_128",
        voice_settings=VoiceSettings(stability=stability, similarity_boost=similarity),
        previous_text=prev, next_text=nxt)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as f:
        for ch in audio:
            f.write(ch)
    return len(text)


if __name__ == "__main__" and sys.argv[1:2] == ["voices"]:
    for v in client.voices.get_all().voices:
        if v.category == "premade":
            L = v.labels or {}
            print(v.voice_id, v.name, L.get("gender"), L.get("age"), L.get("accent"), L.get("description") or L.get("descriptive"), L.get("use_case"))

"""ElevenLabs TTS helper for our films. Keys from Animations/.env (loaded here, never printed):
ELEVENLABS_API_KEY, ELEVENLABS_API_KEY_2, ELEVENLABS_API_KEY_3 ... (one per account). tts() uses the key with the most
characters left and moves to the next key when one runs out of quota.
Usage as module: tts(text, voice_id, out_path, model="eleven_v4", stability=.4, prev=None, nxt=None) -> chars used.
CLI: python3 eleven_tts.py voices   (lists premade voices)
     python3 eleven_tts.py credits  (characters left per key, shown by the key's last 4 chars)"""
import os, sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[2] / ".env")
from elevenlabs import ElevenLabs, VoiceSettings

KEYS = [os.environ[k] for k in sorted((k for k in os.environ if k.startswith("ELEVENLABS_API_KEY")),
                                      key=lambda k: (len(k), k)) if os.environ[k].strip()]
_clients = {k: ElevenLabs(api_key=k) for k in KEYS}


def credits():
    out = []
    for k, c in _clients.items():
        try:
            s = c.user.subscription.get()
            out.append((k, s.character_limit - s.character_count))
        except Exception:
            out.append((k, None))
    return out


_order = None
def _keys():
    global _order
    if _order is None:
        # None = the key may not read its balance (no user_read scope) but can still speak: try it after the known ones
        c = credits()
        _order = [k for k, left in sorted((x for x in c if x[1]), key=lambda x: -x[1])] + [k for k, left in c if left is None] or KEYS
    return _order


client = _clients[KEYS[0]] if KEYS else ElevenLabs()


def tts(text, voice_id, out, model="eleven_v4", stability=.4, similarity=.75, prev=None, nxt=None):
    last = None
    for k in list(_keys()):
        try:
            audio = b"".join(_clients[k].text_to_speech.convert(
                text=text, voice_id=voice_id, model_id=model, output_format="mp3_44100_128",
                voice_settings=VoiceSettings(stability=stability, similarity_boost=similarity),
                previous_text=prev, next_text=nxt))
            break
        except Exception as e:
            msg = str(e).lower()
            if "quota" in msg or "credits" in msg or "voice_not_found" in msg or "401" in msg:
                last = e
                if "voice_not_found" not in msg: _order.remove(k)      # a missing voice says nothing about the credits
                continue      # this account is empty / lacks the voice: try the next key
            raise
    else:
        raise last or RuntimeError("no ElevenLabs key with credits")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "wb") as f:
        f.write(audio)
    return len(text)


if __name__ == "__main__" and sys.argv[1:2] == ["voices"]:
    for v in client.voices.get_all().voices:
        if v.category == "premade":
            L = v.labels or {}
            print(v.voice_id, v.name, L.get("gender"), L.get("age"), L.get("accent"), L.get("description") or L.get("descriptive"), L.get("use_case"))


if __name__ == "__main__" and sys.argv[1:2] == ["credits"]:
    for k, left in credits():
        print("key …" + k[-4:], "balance unknown (no user_read)" if left is None else f"{left} chars left")

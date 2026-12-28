"""Copy our OWN designed cast voices (WIV Ben/Omar/Rosie, account 1) to account 3 from our finished films' lines. Prints voice ids, never keys."""
import json, os, sys, requests
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parents[2] / ".env")
from elevenlabs import ElevenLabs
c = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY_3"]); H = Path(__file__).parent; J = H / "voice_ids_acc3.json"
ids = json.loads(J.read_text()) if J.exists() else {}
for s in ("BEN", "ROSIE"):
    if s in ids: continue
    try:
        with open(H.parents[1] / "longform25/nolook/vo/ref" / f"{s}.mp3", "rb") as f:
            r = requests.post("https://api.elevenlabs.io/v1/voices/add", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY_3"]}, timeout=60,
                data={"name": f"WIV {s.title()} 3", "description": "Synthetic cartoon voice designed by us", "labels": "{}"},
                files=[("files", (f"{s}.mp3", f, "audio/mpeg"))])
        if r.status_code != 200: print(s, "FAILED", r.status_code, r.text[:300]); continue
        ids[s] = r.json()["voice_id"]; J.write_text(json.dumps(ids)); print(s, r.json()["voice_id"])
    except Exception as e: print(s, "FAILED", str(e)[-300:])

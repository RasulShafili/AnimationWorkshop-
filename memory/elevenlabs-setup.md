---
name: elevenlabs-setup
description: ElevenLabs connected 2026-12-15 (free plan, 10k credits/month): key in Animations/.env, helper tools/eleven/eleven_tts.py, eleven_v4 + audio tags
metadata:
  type: reference
---
Owner ran onboarding 2026-12-15. Key in ~/Desktop/Animations/.env (gitignored; never cat it). SDK `elevenlabs` 2.x via pip --user.
Helper: tools/eleven/eleven_tts.py → tts(text, voice_id, out, model="eleven_v4", stability) ; `python3 eleven_tts.py voices` lists premade voices.
Free plan = premade voices only (Voice Library → 402), 1 credit/char on v4, no commercial license (attribution) — Starter $1 first month gives it.
No kid voices among premade: young adult voice + pitch up (asetrate ×1.22) for kids. Audio tags like [quietly] [shy] are not spoken (checked with Whisper).
Whisper check: tools/whisper-venv python + numpy array input (file path input breaks on av version).
UPDATE 2026-12-15: owner bought Starter ($1). Child voices are BLOCKED by ElevenLabs safety even on paid (owner then made the cast 17-year-olds).
House voices saved in account: Narrator = Brian nPczCjzI2devNBz1zQrb; WIV Ben 7KFuQ6QildjS2Dsxi5Fz; WIV Maya dvnSEVCQ6vDz61zZEfSd, WIV Omar DcrNEA3xSROuf66LiMhp, WIV Rosie LiBiN3P3jwZbBz8WCrA5, WIV Tommy eLBeGGwPEgvI0vLVC1v3 (reuse in next films). No audio player on the PC: play with pw-play (wav).
Related: [[nevermiss-project]], [[quality-program]].

2026-12-21: the owner is on the Starter plan (32,907 chars/month). After island the usage is 26,868, so about 6,000 chars are left until the reset on 2027-01-15 (one more film needs about 6.5–8k). `npx @elevenlabs/cli onboard init` reports that the key (last4 c98c) in Animations/.env works. No SDK was installed; our tools/eleven/eleven_tts.py already calls the API.

2026-12-26: account 2 (key …ca5d, 40,000 a month, reset 2027-01-22) was charged about 0.4 credit per character on eleven_v4 (17,700 characters = about 7,100 credits). Check with `eleven_tts.py credits` before telling the owner that credits are short. Nana Margaret works on account 2 by id.

2026-12-27: gullrock voices made; account 2 has 3,078 credits left until 2027-01-22 (0.40 credits per character measured), account 1 has 2 until 2027-01-15.

2026-12-28 17:15: owner gave a THIRD account (key …9d88 = ELEVENLABS_API_KEY_3 in Animations/.env, Starter, 40,000 credits, resets 2027-01-28). House voices copied with tools/eleven/copy_house_voices.py, ids in tools/eleven/voice_ids_acc3.json (BEN, ROSIE; OMAR = premade Harry). After the voices of drawn + sister 34,020 left. At most 3 requests at the same time: run one film's voices_eleven.py at a time.

2027-01-01 23:45: owner gave a FOURTH account (ELEVENLABS_API_KEY_4, Starter, 40,000 credits, resets 2027-02-01) for the night's new film. Our BEN voice copied (voice_ids_acc4.json). enemyking voices: 13,019 characters. Accounts 1-3 are nearly empty (2 / 170 / 3,003).

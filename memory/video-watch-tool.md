---
name: video-watch-tool
description: How Claude "watches" reference videos — tools/watch/watch.py (scene frames + transcript + rhythm stats); Ifology style notes
metadata:
  type: reference
---

Claude cannot play video or hear audio. To study a reference video run
`python3 ~/Desktop/Animations/tools/watch/watch.py URL [--end SECONDS] [--max FRAMES]` → refs_watch/<id>/ with contact
sheets (frame per shot + spoken words), transcript.txt, stats.json (cuts/min, words/min). Third-party `/watch` skill
(bradautomates/claude-video) installed 2026-11-18 at ~/.claude/skills/watch, local engine, captions only — the owner
approved the install. Gemini engine works since 2026-12-08 (key in ~/.config/watch/.env; gemini-2.5-flash + short --start/--end; it invents visuals, fine for audio). watch.py whisper fixed 2026-12-08 (ffmpeg decode, PyAV bug).
Ifology style study: ~/Desktop/Animations/refs_watch/IFOLOGY_STYLE.md. Related: [[longform-cartoon-format]].

2026-11-20: the Gemini key has NO image-generation quota (free tier limit 0 on gemini-2.5-flash-image, 3.1-flash-image,
3.1-flash-lite-image → HTTP 429). Image gen needs billing on the key, or the owner makes images in the Gemini app;
tool ready: longform3d/thoughts/tools/gemini_image.py (key never printed), caption via tools/thumb_text.py.

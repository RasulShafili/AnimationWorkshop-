---
name: posting-cadence-goal
description: Owner 2026-12-03 wants 2–3 long videos per day (competitors post every 6 h); current pipeline makes ~1 long video in 1–2 days
metadata:
  type: project
---
Owner (2026-12-03): "rəqiblərimiz 6 saatdan bir video paylaşır, bizdə gündə 2–3 uzun video paylaşacağıq."
Bottlenecks measured on iq_alien: Chatterbox voice ~2 min per line (59 lines ≈ 2 h), hand-written shots ~200–300 lines of code per film,
QA + fixes several hours, render ~20–40 min. Owner reviews have found 25–50 errors when work was rushed ([[owner-error-list-discipline]]).
**How to apply:** build a reusable pipeline (shot templates, a scene library, voice queue running in the background, automatic QA) before
promising volume; never trade away the QA checklist for speed. Related: [[iq-alien-project]], [[longform-performance]].
**2026-12-03 pipeline built (on [[frozen-project]]):** longform25/pipeline/newfilm.sh + voices.py (background voice queue with Whisper auto-retake) +
qa.py (auto sheets + flags) + per-project tpl.py templates. Measured on frozen: script 15 min, sets+props ~1 h, 121 shots ~2.5 h incl. 3 QA passes,
voices ~1.7 h in parallel. Next speed-ups: reuse fsets/fcast libraries, faster TTS (Kokoro for narrator?) — ask the owner before trading voice quality.

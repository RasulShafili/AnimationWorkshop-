---
name: no-playback-on-pc
description: owner 2026-12-30 - a finished film opens by itself in a video player and starts playing on the PC; never open an mp4 on the desktop, no xdg-open unless the owner asks to see it
metadata:
  type: feedback
---
Owner, 2026-12-30: "sən filmi hazırlayırsan, amma hazır film birdən video oynadıcıda açılır və oynamağa başlayır, onu deyirəm" (it must not).
**Why:** it is loud and disturbs, also at night. Search of my own logs: I ran xdg-open about 30 times (mostly thumbnails, once a loop over $f), our scripts and helpers never; which call opened the mp4 is not proven.
**How to apply:** never xdg-open / play an mp4. Give the path instead. Pictures only when the owner says "göstər". Night jobs run with research/night_dec30/bin first in PATH (blocks players). YouTube pages in Chrome: pause + mute at once. Related: [[pinned-comments]], [[youtube-upload-chrome]].

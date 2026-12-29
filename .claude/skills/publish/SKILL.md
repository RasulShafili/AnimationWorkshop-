---
name: publish
description: Publish finished videos: long films on WhatIfVille through YouTube Studio, other posts through Buffer; check that each post really went out, and handle long-form YouTube uploads (no Shorts/teasers since 2026-12-06). Use whenever the owner says "paylaş" or asks about posting times/status.
---

# Publishing
- **Only when the owner asks.** ≥3 h between posts. ≤5 hashtags. English captions; first caption line = YouTube
  title (≤100 chars).
- `python3 share_video.py <topic-id> <video.mp4> <caption.txt> [services]` — default youtube,instagram,tiktok;
  give e.g. `tiktok` to add one platform to an already-posted topic. It polls Buffer for 2 min and prints
  `[SENT] link` / `[ERROR] reason` per platform and records memory_db.json. Never print the Buffer token.
- If Instagram says "Buffer has lost authorization": the owner must Refresh/Reconnect the IG channel in Buffer;
  check `channels{isDisconnected}`, then repost with `instagram` only and fix the history entry.
- **YouTube via Buffer = Shorts only** (≤3 min, vertical; Buffer appends #Shorts unless `LONGFORM=1`). Long videos:
  owner uploads in YouTube Studio from `~/Desktop/YouTube_uzun_videolar/<name>/` (see cartoon-longform skill §7).
- Best time for long-form: 14:00 and 22:00 Baku (2 films a day since 2026-12-29); or check Studio → Audience → "When your viewers are on
  YouTube". Shorts any time with the 3-hour spacing.
- Status of a public video: `~/.local/bin/yt-dlp --skip-download --dump-json URL` (view_count, like_count,
  availability, chapters, subtitles).

## YouTube tags (2026-11-23)
Buffer's YoutubePostMetadataInput has NO tags field (only title, categoryId, privacy, madeForKids, notifySubscribers,
embeddable, license, isAiGenerated) → tags cannot be sent with the post. Write a tags.txt per video (one comma line per
upload, < 500 chars: topic words, the science terms, "what if …", format words) in the upload folder; the owner pastes it
in YouTube Studio → Details → Show more → Tags.

## YouTube daily limit (2026-11-24)
Buffer allows 2 YouTube posts per day on this channel; a third returns `[ERROR] youtube: The daily posting limit…`.
`dailyPostingLimits(input:{channelIds:[…]}){isAtLimit limit sent}` can still say `isAtLimit: false, sent: 1` while the post is
refused (rolling 24 h window, confirmed 2026-11-24: refused at 17:37, accepted at 17:57, 5 min after the older post turned 24 h) → don't hammer; retry `youtube` only, once, 24 h after the older of the last two posts.
`share_video.py` prints `[OK] posted to 3/3` even when one platform errored: trust the `[SENT]`/`[ERROR]` lines, not the count.
2026-11-28: refused again with only ONE YouTube post in the previous 11 h (chase 21:52 UTC → bear 08:53 UTC refused) →
the limit is not simply "2 per rolling 24 h"; assume at most 1 Buffer YouTube Short per ~24 h and post YouTube-only ≥24 h
after the last accepted one. Instagram can stay "sending" > 2 min: poll the post id again before calling it failed.

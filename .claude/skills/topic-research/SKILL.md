---
name: topic-research
description: Size up a video topic on YouTube before making it, by checking demand, saturation and what the best videos do, with no API key. Use when choosing the next long-film topic (`outliers.py --long`, `long_outliers.py`, then `tools/title_clones.py`), when the user asks "what should we make", to compare several "what if" ideas, or to check a topic isn't already done (memory_db.json).
---

# Topic research

## START HERE since 2026-12-31: real numbers first (study: `research/deep_dec31/REPORT.md`, 1,542 channels)
1. `python3 tools/wave_radar.py` (10 s): films of 31 big what-if channels from the last 3 days, sorted by how far above their
   own level they are. A small channel's film on a topic that is hot NOW gets about 1.57x [1.33-1.86] the channel's other films.
   That speed itself (0-2 days) matters is likely but not proven; a boost to 10k+ views is not proven. Take the topic, never the
   film: own story, own characters. `!` = breaks an owner rule, `IP` = borrowed characters (both: do not use; the flag is only a word list, check yourself).
2. Prefer a topic with a second person and a feeling (innocent crush 1.5x views, unwanted child 2.4x, bully, scary/cold girl, mafia/assassin/police).
   Weak: "every day / every time", infinite IQ, time stop, perfect luck/skill/copy, a power alone.
3. `tools/demucs-venv/bin/python tools/title_score.py "T1" "T2"` (needs the local data in research/deep_dec31): drop titles under about 50.
4. `python3 tools/title_clones.py "T1"`.
AI judges: they cannot tell which script or picture won (first 2 min: 0.45-0.55 = coin) and they overrate OUR scripts (8.3 vs 6.8 for
real hits). Their score must not decide; use them only to find errors. Thumbnails: AI is right in about 70-78 % when asked "which one GOT the views".

```bash
python3 ~/Desktop/Animations/.claude/skills/topic-research/research.py "what if friction disappeared" "what if oxygen doubled" --n 25
```
Metadata only (yt-dlp flat search), nothing is downloaded. It prints per query: median/top views, number of Shorts and
their median, the top 6 videos, and whether a matching topic is already in `memory_db.json`.

## How to choose
- Run 4–8 candidate topics in one call, then pick by: **top views high** (proven curiosity) and **Shorts median low or
  few Shorts** (no strong Short exists yet = room for ours). Many Shorts with tiny views means a flood of low-effort
  copies: only go there with a clearly new angle (ground-level consequences, a viewer test, a counter-intuitive fact).
- Read the top titles: the winning *question* wording is the hook for frame 1.
- Never copy a specific channel's video, characters or look; take the question, not the execution (see [[vary-each-video]] memory).
- Facts still need checking against real sources before writing the script.
- Our own results beat YouTube's: also check Buffer metrics (avg watch, shares) of our past posts.

## Outliers (added 2026-11-12) — use this FIRST when picking a topic
`python3 outliers.py "what if shorts" "what happens if you" "human body facts shorts" --n 15 --channels 22 --per 40 --min 30000 --ratio 3`
Searches the queries, takes the channels behind the results, lists each channel's latest Shorts and flags those with
views ≥ `--ratio` × the channel's median (its "usual"). An outlier means the topic/packaging travelled, not the
channel's fan base. Pick from these, then give it our own angle (×2-every-2-seconds, a ground-level twist, a
"send this to X" target). Never copy the video itself. `--kw` limits titles to our niche (`--kw any` disables);
`--channel URL` scans a channel directly. Takes 3–8 min (yt-dlp, no API key).
First scan (2026-11-12): nuke a hurricane 21×, Voyager on an alien planet 7×, nails growth 7.4× (4.6M), Milky Way ×
Andromeda 4.4×, hantavirus 4.1×, "black hole star" 3.4×, "can Earth run out of water" 3.2× (4.1M).

## Long-form scan (2026-11-25)
`python3 long_outliers.py out.json` searches 12 what-if queries, scans the top 70 channels' /videos tab and prints title-filtered outliers
(views ÷ channel median); then check upload date + subscribers of the hits with yt-dlp: a young video on a tiny channel is the real signal.

## Long-form scan 2026-12-07 (young hits on small channels)
Speak Every Language 172k/2 d (7.7k subs) · Muscles Double Every Day 1.34M/6 d (8k subs, 3 min) · Breathe Underwater
Forever 228k/3 d (391 subs; 3rd hit for this topic) · Second Heart 701k/13 d (7.7k subs) · Woke Up Inside a Sperm Whale
74k/2 d (1.3k subs) · Random Animal Power 204k/16 d (4.8k subs). Infinite-IQ-in-X and crush titles are still everywhere.

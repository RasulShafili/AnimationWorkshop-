---
name: thumbnail-style
description: House thumbnail style for every long YouTube video on WhatIfVille — two thumbnails per film, drawn by us (Codex image tool) in the V4 look (`PROMPT_V4.md`, Ben from refs/ben_reference.png), plus the topic's winning visual hook found by scanning outlier thumbnails. Use whenever a long video needs a thumbnail, at packaging time, when the owner says "tumbnail" or "thumb", or when CTR is low and a new variant is needed.
---

# Thumbnail style (house rules, owner 2026-12-06: "use this every time")

**Every film gets TWO thumbnails in the V4 style, drawn by us** through `tools/cxrelay.sh` (owner 2026-12-30). Files: `research/thumbs_v4/<film>_a.png`, `_b.png`.
**Since 2026-12-30 (owner): the people must be the FILM's own cast** (round head, short spiky hair, big eyes; refs research/thumbs_v4/filmcast), TOI look otherwise; **hands WITH fingers in thumbnails**, round balls only in films. The scene may be one that is not in the film. Model jobs: research/durable/job_thp_tensec.txt (draw), job_thf_tensec.txt (hands).
For secret-power films use the type the owner liked most: relaxed hero + one huge heavy thing with a number + a second person who knows.

## V4 = RIVALS FORMULA — DEFAULT since 2026-12-23 (owner approved)
Rules: `PROMPT_V4.md` (drawn by Codex via tools/cxrelay.sh, examples research/thumbs_v4). Huge smug Ben, bright, crisp ink, 1-3 giant words, one physical proof, shocked others.
Rivals' data: research/thumbs_rivals (scan.py, sheets.py). Everything below is older; the simple style is superseded.

## SIMPLE HOUSE STYLE — older, 2026-12-22 only (replaced by V4)
Prompt = `PROMPT_SIMPLE.md` (COMMON block) + one scene paragraph; examples `refs/house_simple_2026-12-22.jpg`; Ben = `refs/ben_reference.png` in EVERY picture.
Formula: very big top text (quote or `∞ SPEED`, white + one yellow part, <= 3 words) · Ben (light round head ~45 % of height, smug, blue hoodie,
pink neon rim) on one side · 1-3 others reacting · ONE glowing pink proof object · dark navy blurred background · nothing else.
Rejected the same day: anime faces with screaming mouths and LED boards ("look very bad"), then cinematic anime posters (owner wants no anime).
AI jurors do not replace the owner's taste. Picture must be true to the film; never show the opposite power.
Codex draws each new picture with a slightly different Ben: always give ben_reference.png and say "SAME Ben". Take the craft of a channel, never its characters or jokes.

Take a channel's craft, never its characters or a frame composition.

## Step 1 — scan the topic's outlier thumbnails (5 min, every video)
The outlier list from `topic-research/long_outliers.py` already holds the video ids. Download 6–9 thumbnails of the
same format and look at ONE contact sheet:
```bash
D=<scratchpad>/thumbs; mkdir -p $D; cd $D
for id in ID1 ID2 ...; do curl -s -o $id.jpg https://i.ytimg.com/vi/$id/hqdefault.jpg; done
# then PIL: crop each to 16:9, 480x270, 3x3 grid → sheet.jpg (≤1440 px wide), Read it once
```
Write down: the **one visual device** most winners share (e.g. number tags above heads), colour code, layout
(who stands where), the proof object, how many words. Save the sheet in `refs/` with the date + topic.
Take the device, never a channel's characters or a frame copy.

## Step 2 — the prompt = PROMPT_V4 + topic device + 2 variants
Attach `refs/ben_reference.png` and start from the common block in `PROMPT_V4.md`.
Then per variant: **Scene** (who, where, what is happening — the frozen moment of chaos), **the topic device**
(from step 1), **bubble text**, and "Nothing else written."

## Rules that decide CTR (from our own results)
- **Thumbnail answers the title** (never-forget got 0.6% CTR with a mood shot): title = question, thumbnail = the
  proof/answer, power visible on screen.
- **One idea**, ≤4 words, the bubble states the emotion/twist ("HE CHEATED.", "I SEE IT ALL."), not the topic words.
- **Contrast in one glance:** two people side by side whose difference IS the title (smart-looking 72 vs quiet 181).
- Bright saturated background (dark purple vanishes in YouTube dark mode). Crowded, detailed corners.
- Hero = our light-skinned lead, cast mixed skin tones, no near-black skin hex on bodies (new films: skin-toned heads).
- 2 variants (A = strongest answer to the title, B = a different moment or proof) for YouTube "Test & compare";
  check CTR after 24–48 h, < 2% → swap.

## Gemini gotchas
- Refusal "third-party content providers" = the prompt named a channel, a style ("like top What If channels"), a
  brand or a real agency. Never do that; say "my own original characters", "police".
- If it adds text: "remove all text except the bubble and the number tags". Faces small: "zoom in, crop tighter,
  faces twice as big". Misspelled bubble: regenerate or ask the owner to fix in Gemini; meme spellings the owner
  chose on purpose stay (e.g. "DIHSIPLINE").
- Upgrade trick: give Gemini the best first result back + "remake it ultra-detailed, lower angle, bigger hero".

## Topic devices found so far (add one line per scan)
- 2026-12-06 "See everyone's IQ / wealth / height / rating" (ConChaser 3.6M, 2.5M, 1.9M): a glowing neon number tag
  with a small down-arrow above EACH head — green = high, red = low — the low number on the cool/popular kid, the high
  one on the quiet hero; a proof prop (paper with red F vs A+); school hallway/classroom, hero in a yellow hoodie;
  2–3 tags max. Sheet: `refs/outliers_2026-12-06_see-everyones.jpg`.

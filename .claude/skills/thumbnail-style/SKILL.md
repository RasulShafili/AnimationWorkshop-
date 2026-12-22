---
name: thumbnail-style
description: House thumbnail style for every long YouTube video on whatif.lab_daily — writes the Gemini prompt (glossy 3D black-head look from refs_watch/THUMBNAIL_STYLE_REF.png) plus the topic's winning visual hook found by scanning outlier thumbnails. Use whenever a long video needs a thumbnail, at packaging time, when the owner says "tumbnail", "thumb", "Gemini prompt", or when CTR is low and a new variant is needed.
---

# Thumbnail style (house rules, owner 2026-12-06: "use this every time")

The owner makes the image himself in the free Gemini app. **My job = a prompt file, not a render**
(`<project>/gemini_thumb_prompt.txt`). Render nothing unless he asks.

## BEAUTY FIRST 2026-12-22 (owner verdict; wins over everything below)
The owner REJECTED the "agent council" thumbnails ("what are these, they look very bad") although 4 blind AI jurors had put them first:
screaming giant mouths, an ugly tired Ben, flat empty background, clumsy giant LED boards. **AI jurors do not replace the owner's taste.**
1. Quality bar = `YouTube_uzun_videolar/island/thumbnail_A/B` and `loser/*.png`: cinematic light (warm source against a cool world, rim light,
   haze), deep painted place, handsome calm confident Ben at 40-50 %, one breathtaking impossible moment, elegant neon sign of the place.
2. No wide open mouths, bulging eyes, meme faces or melting-shoe gags in the foreground. No empty flat backgrounds.
3. Contradiction by a split picture (small lonely Ben in the rain + sign | big confident Ben in golden light + sign) or two neon lines.
4. Ben waist-up at eye level/slightly low, face big. Not from above, not full body with a tiny head.
5. Signs and props must be true to the film; never show the opposite power (fire round Ben reads as his aura).
6. Prompt: `research/thumbs_dec22/COMMON_V2.md` + one scene paragraph (`v2_*.txt`), Codex image tool via cxrelay, ~4 min per picture.
   Look at the sheet next to the island pictures before showing. V2 result awaits the owner's verdict.

## MIKO LANE — DEFAULT since 2026-12-20 (owner: "copy power thumb not professional, looks like AI trash; we need Miko-style thumbs")
Reference sheet: `refs/outliers_2026-12-20_miko_thumbs.jpg` (Miko's top 9, 0.3–8.2 M views). What makes them work:
1. **Hand-drawn 2D anime/cartoon ILLUSTRATION**, not a glossy 3D render: crisp confident black lineart, cel shading
   with soft gradient shadows, painterly detailed background, dramatic warm light + neon accent. Glossy Pixar 3D and
   "AI sheen" (plastic skin, mushy details, random sparkles) = the rejected look.
2. **One hero, BIG and CLOSE** (head+torso fill 40–55 %, often a low or 3/4 angle), with a **smug, half-lidded,
   unbothered face** — he does the impossible thing as if it's boring.
3. **One absurd PROOF action** that IS the title: a finger holding up a boulder, eating cereal while the floor cracks,
   lounging on a pile of knocked-out rivals with spiral eyes, a 1000 LB ankle weight sinking into concrete.
4. **Number/word lives IN the world**, not as an overlay: a glowing red LED wall panel "100x", a neon sign, a glowing
   speech-bubble tag with a heart. 0–3 words. **No big top title quote** (that is our old style).
5. Physical consequences everywhere: cracks, debris, dust, sweat, steam, speed lines — detailed, not random sparkles.
6. Bright, saturated, high contrast; one dominant colour + one neon accent; rival/other characters smaller or cut by
   the frame edge.
Our cast stays ours (black ball heads, white eyes, our hero's hoodie colour) — take the craft, never Miko's character
(white head + purple curl) or a frame composition one-to-one.
COMMON STYLE block for this lane replaces the 3D block below:
```
=== COMMON STYLE (Miko lane) ===
YouTube thumbnail, 16:9, 1280x720. Professional hand-drawn 2D anime-cartoon illustration, like a key frame from a
high-budget animated series: crisp confident black lineart with varied line weight, cel shading with soft gradient
shadows, richly painted detailed background, dramatic lighting with one neon accent colour. NOT a 3D render, no
plastic skin, no glossy AI sheen, no random sparkles, no blurry details, no extra fingers.
Characters (my own original characters): perfectly round glossy BLACK ball heads with no facial skin detail, big white
cartoon eyes with black pupils (expressive lids), white mouth shapes, stylish drawn hair, normal human bodies with
correct anatomy and five-finger black hands.
Composition: the hero BIG and CLOSE in the foreground, low 3/4 camera angle, filling about half of the frame.
At most 3 words in the whole image, and only as an in-world glowing sign, screen or neon tag.
```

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

## Step 2 — the prompt = COMMON STYLE + topic device + 2–3 variants
Always attach `~/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png` as the style reference (and a cast still if
the cast must match). Paste this block first, unchanged:

```
=== COMMON STYLE (paste at the start of every variant) ===
YouTube thumbnail, 16:9, 1280x720. Glossy soft 3D render like a premium animated movie still (Pixar-like).
Characters: round, smooth, MATTE JET-BLACK heads with no skin detail, huge glossy white cartoon eyes with black pupils
and a white highlight, expressive white mouths, thick stylish 3D hair, big rounded black hands. Warm orange rim light
on every head. Thick tactile clothes (fleece hoodies, knit sweaters, denim, patched fabric), one bright saturated
colour per character (yellow, blue, green, red, purple, orange).
The hero is in the CENTRE, big (head ~40% of the image height), with a calm/smug or shocked face; 3–4 side characters
around him react (pointing, laughing, hand over mouth, sweat drop). Bright warm room or hallway with big windows,
soft bokeh background, a real-looking story prop in the foreground. Crowded, no empty space, comic effects
(yellow shock ticks, motion lines, sparkles, ?!). Bright, never dark.
A white rounded pill speech bubble with a thick black outline at the top centre, 2–4 bold black words, the key word
highlighted in green. No other text, no watermark, no logo, no channel name.
These are my own original characters.
```
Then per variant: **Scene** (who, where, what is happening — the frozen moment of chaos), **the topic device**
(from step 1), **bubble text**, and "Nothing else written."

## Rules that decide CTR (from our own results)
- **Thumbnail answers the title** (never-forget got 0.6% CTR with a mood shot): title = question, thumbnail = the
  proof/answer, power visible on screen.
- **One idea**, ≤4 words, the bubble states the emotion/twist ("HE CHEATED.", "I SEE IT ALL."), not the topic words.
- **Contrast in one glance:** two people side by side whose difference IS the title (smart-looking 72 vs quiet 181).
- Bright saturated background (dark purple vanishes in YouTube dark mode). Crowded, detailed corners.
- Hero = our light-skinned lead, cast mixed skin tones, no near-black skin hex on bodies (heads are the black style).
- 2–3 variants (A = strongest answer to the title, B = cold-open moment, C = climax) for YouTube "Test & compare";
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
- 2026-12-13: owner now wants the FLAT-2D illustration look (thick outlines, cel shading, neon colours, hero pink rim glow), not the glossy 3D block below — see memory thumbnail-prompt-only.

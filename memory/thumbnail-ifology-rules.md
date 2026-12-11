---
name: thumbnail-ifology-rules
description: Long-form thumbnails = a dedicated dramatic illustration + 2–3 word giant outlined text ("TOO SLOW."), not a frame from the video
metadata:
  type: feedback
---
Owner 2026-11-20 showed Ifology thumbnails (1M/799K/607K views): "thumbnail is everything; it doesn't have to show
things from the video". Pattern: ONE idea; the character big, mid-action, power visible (speed trail, glowing eyes,
punching a truck); dark saturated background with neon/glow; a 2–3 word caption ending in a full stop ("TOO SLOW.",
"PAUSED.", "I ALREADY WON.", "TOO MUCH.") in yellow or white with a thick black outline — it states the emotion/twist,
not the topic.

**Why:** our thumbnails were calm video stills; CTR decides whether a long video gets shown at all.
**How to apply:** build a separate thumbnail scene (Blender toon, dramatic pose, neon dark backdrop, glow) and add the
giant outlined text in post (PIL); make 2–3 variants for YouTube "Test & compare". Our own characters only (never
their black-head design — EXCEPT since 2026-11-29 the owner adopted the black-head Infinite-IQ look as our house style, see [[infinite-iq-reference-style]]). Extends [[thumbnail-matches-title]].

2026-11-20 workflow that WORKED (owner chose the free path): I write a prompt + give a reference render of our hero
(gemini_prompt/PROMPT.txt + leo_reference.jpg); the owner generates it in the Gemini app (free), drops it in
~/Downloads; I crop to 1280×720 and add the caption with tools/thumb_text.py. Result thumb_C_gemini_too_loud.jpg looked
far better than our Blender thumbnails — prefer this for every long-form. Ask for "no text" (AI misspells), leave the
left 40 % calm for the caption.
Upgrade trick that worked (2026-11-21): give Gemini the first good result as a composition reference + "remake it
ultra-detailed": bigger/lower-angle hero, extreme expression, 12–15 swirling bubbles with readable icons, sound waves
into the ears, neon rays → thumb_F_gemini_too_loud_v2.jpg (best so far). Prompts: ~/Desktop/YouTube_upload_thoughts/gemini_prompt/.
2026-11-28 (mafia_baby): owner rejected my "simple" concept prompts and showed the target: CROWDED ultra-detailed
scenes (every corner full of props: gold, cash, toys, food), glossy chibi characters, comic effects everywhere (yellow
shock ticks, motion lines, sweat drops, ?!), frozen-chaos action, bright lit rooms, a big white speech bubble with
2–3 words ("I HEARD THAT!", "CAN'T SEE ME!"). Prompts now ask Gemini for the bubble itself; if it misspells, cover it
with tools/thumb_bubble.py (and tools/thumb_mark.py for a red circle + arrow). Keep OUR cast designs, never their
black-head style. Prompts: YouTube_uzun_videolar/mafia_baby/gemini_thumbnail/ (A KEEP TALKING..., B I CALLED THEM.,
C KISS IT.).
Gemini refusal "interests of third-party content providers" (2026-11-28) = prompt named "like the top What If channels"/FBI/mafia. Never reference other channels/styles or real agencies; say "my own original characters", "police", "crime family".

**Meme spellings are deliberate (2026-11-29):** the owner chose "DIHSIPLINE" (+ rose emoji) for the discipline thumbnail —
an internet meme spelling, not a typo. Don't "correct" odd spellings/emoji in the owner's thumbnails; ask if unsure.

**2026-12-04 owner style ref for Gemini thumbs** (copy in YouTube_uzun_videolar/parentskid/style_reference.png): glossy soft 3D render, round matte-black heads,
big glossy white eyes, orange rim light, thick tactile fabrics (knit/fleece/denim), warm window light + bokeh, white pill speech bubble with black outline at top.
Parentskid layout the owner asked for: hero in the center, split screen, dad (chad face) big on the left with a simple blurred background, mom as the popular girl on the right.

**2026-12-06 HOUSE THUMBNAIL STYLE (owner: "all our thumbnails must be in this design/texture — this is what gets views"):**
reference = ~/Desktop/Animations/refs_watch/THUMBNAIL_STYLE_REF.png ("NET WORTH: $4B" — hero eating noodles, friends pointing and laughing).
Every Gemini thumbnail prompt must ask for this exact look: glossy soft 3D (Pixar-like) render; round smooth matte-black
heads with big glossy white eyes and expressive white mouths; hero in the center, big, calm/smug face; 3–4 side
characters around him reacting (pointing, laughing, hand over mouth); thick tactile clothes (fleece hoodies, knit, patched
fabric), bright saturated colours per character (blue, green, red, purple, orange); bright warm room with big windows,
soft bokeh background; a real-looking prop in the foreground (food, object of the story); white rounded pill speech
bubble with thick black outline at top center, 2–4 bold black words with a green/coloured highlight on the key word.
Attach THUMBNAIL_STYLE_REF.png to Gemini as the style reference each time.

2026-12-10 owner update: thumbnails should now follow the 2 new refs ("i love you, baby." red carpet / "it's a billionaire?!" hospital):
huge quote across the top (white + one YELLOW key word, curly quotes, thick outline), hero large in the center with a neon PINK rim light,
a shocked adult cropped at the edge (sweat drop, wide eyes), a magical sparkle/glow effect from the hero's hand/prop, dramatic dark
blurred background with camera flashes/bokeh. The owner asks for ChatGPT image prompts now (mayor v2: YouTube_uzun_videolar/mayor/thumbnail_prompt_v2.txt).

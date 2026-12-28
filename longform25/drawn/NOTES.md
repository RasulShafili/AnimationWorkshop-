# Drawn — "What If Everything You Drew Came to Life?"
Status 2026-12-28: script v4 (new opening, new title in lines.py), waits for the owner; BIBLE.md written, seven Codex jobs started 16:31 (places, people, storyboard). No voices yet.
Lane: public big power (the "every third film" control). 1,400 words, about 9:38. Both gates 0 FAIL.

## Hook questions — where each is answered
| Q | asked | answered | % |
|---|---|---|---|
| How can the cat leave the paper? | `c01_n1` | `c01_n2` | 1 |
| Why does the whole town recognise the artist? | `c01_n7` | `c07_n1` | 75 |
| What feeling made the dragon? | `c02_n10` | `c06_n4` | 65 |
| Will he forget his answer about the perfect friend? | `c02_n11` | `c05_n2` | 49 |
| Can two new strokes change a living drawing again? | `c03_n2` | `c07_n12` | 88 |
| Who pays for the second moon? | `c03_n12` | `c04_n7` | 43 |
| Will Ben ever draw his family? | `c02_r1` | `c08_n5` | 96 |

## Changed from OUTLINE_3
- New FEELING RULE: a drawing keeps the feeling you drew it with. It makes every drawing a joke AND makes the plot necessary
  (lonely whale, huge moon, pitying Omar Two, angry dragon). Without it the film was a list of cool things.
- The wonky door is out. New ending: change the dragon's eyebrows with two lines, and he must really not be angry while he does it.
- Omar Two agrees to be torn ("You're so right, Rosie"). This is the comment engine. He comes back, taped, in c08.
- The moon page hangs in the mayor's office, so "why doesn't he just tear it?" is answered and he is guilty by keeping quiet.

## Critique as a bored 14-year-old → what was rewritten
- "Birthday, sister, sketchbook… when does something happen?" → v3: the cat stands up at 0:36. The birthday is told afterwards, in two short memories.
- "Lists of drawings are boring" → each one behaves (hungry sandwich, proud bridge). Two weaker ones were cut (lift, second bike line).
- "Just tear the page" → it ate the page.
- "Just draw something stronger" → knight and second dragon fail in two jokes, 8 seconds.
- "The mayor is a cartoon villain" → he tears up the moon himself.
- Risk that stays: the pier scene has many closes. Keep the head of the dragon in the frame so that it never becomes only faces.

## Critic pass v3 (another writer) → what changed
- The first minute was a birthday. → The film now starts with the cat; pen and sketchbook come after it.
- Hole: he drew with ink all his life ("homework, tables"). → It began on his 17th birthday (c02_n9).
- The eyebrow trick came from nowhere. → He draws brakes on the runaway bike in c03_n2: a joke first, the solution later.
- "You're just jealous" was a line from every film. → "It's only chairs, Omar." He now talks like the mayor, and notices nothing.
- Omar Two was only funny. → "What if I drew a third moon?" "You're so right, Ben." Now he is dangerous, and Ben is afraid of him.
- Hole: a dragon was loose and Ben sat in a café. → It hides in the sea, everybody looks for it, and the mayor doesn't cancel.
- The doorbell joke was already in Island (crab doorbell), the duck in Ranked Zero. → a sleeping pony, a suspicious sandwich.
- Readers: kid would leave in the birthday scene (gone); parent at "You can't even draw!" (short, he pays for it); rival creator would copy the
  feeling rule; editor: ten drawn things need ten good designs, the film is only as good as they are.

## Care
Omar Two's page: no pain, he is calm, and he returns. The dragon leaves through an OPEN studio window. Mrs. Bell is never in danger.
Fact in `c04_n4` is simplified and true: tides come from the pull of the moon (and the sun).

## Comments
Dilemma (pinned): "Omar Two was alive. Was Rosie right to tear the page?" Second: "What would you draw first?"
Comment moment: `c02_o2` at about 1:44.

## Package
Titles: 1) What If Everything You Drew Came to Life? (41) 2) What If Your Drawings Came to Life and Had Feelings? 3) What If You Drew a Better Best Friend?
Description:
> A dragon made of ink is wrapped around the lighthouse. Twenty thousand people are staring at it, and then at you. Because you
> drew it. Everything you draw comes to life, with the feeling you had when you drew it. And you were very angry.
>
> Was Rosie right to tear up Omar Two? Tell us in the comments.
>
> Is any of this real? The pull of the moon really makes the tides. Two moons would make them bigger and stranger. Please don't draw one.
>
> #WhatIfVille #WhatIf #Drawing #Superpowers #Animation
Tags: what if, drawings come to life, magic pen, everything you draw, superpowers, ink dragon, best friend, drawing story, two moons,
brother and sister, animated story, WhatIfVille

## Voices (ElevenLabs characters, not generated)
N 6,208 · BEN 246 · OMAR 245 · ROSIE 143 · BELL 112 · OMAR2 92 · MAYOR 78 · HOST 57 → cast 973, all 7,181.
OMAR2 = Omar's own voice, slower, perfectly even, a little reverb-free "radio" tone (audio_cfg pitch −1). New: MAYOR cheerful
man 55, BELL dry warm woman 70, HOST over-bright TV woman.
Whale song: synth or a CC0 recording (Freesound), quiet bed.

## Finished 2026-12-28 19:06
9:51 (17,744 frames), package ~/Desktop/YouTube_uzun_videolar/drawn (thumbnails drthA, drthB still queued). Full QA 215 shots 0 hits; 32 sounds compared with the picture, 5 moved (LATE in audio_cfg.py). master: silence at 317, 334, 355, 370, 377, 476, 512, 579 s = pauses after emotional lines, checked by the lead.

- 2026-12-28 21:10: OMAR + ROUND HANDS (owner): new Omar from la_cast.py (plain ears, flat-top cut, squarer jaw), every drawn finger replaced by lib_anime/la_hands.py, whole film rendered again (`render --force`, log omar_render.log). The badly drawn fingers inside Ben's drawings are story and stay.
- 2026-12-28 22:00: Thumbnails: drawn_b "I DREW THAT" first, drawn_a "IT HAS HANDS" second.
- 2026-12-28 22:07: ON HOLD with healer (drawings that come alive; the owner's tawhid worry). Not re-rendered yet: the old frames are still there, code is fixed. Do not upload before the owner's word.

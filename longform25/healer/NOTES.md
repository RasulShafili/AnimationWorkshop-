# Healer — "What If You Secretly Healed Everyone You Touched?"
Status 2026-12-28: script v4 (new opening, new title in lines.py), waits for the owner; BIBLE.md written, seven Codex jobs started 16:31 (places, people, storyboard). No voices yet.
Lane: secret power. 1,400 words, about 9:34. Gates: `check_script.py` and `research/backlog/storyboard_check.py` = 0 FAIL.

## Hook questions — where each is answered
| Q | asked | answered | ~% by words |
|---|---|---|---|
| How can one boy heal three hundred people? | `c01_n7` | `c07_n12` | 85 |
| Will Rosie learn why he slept four days? | `c02_n10` | `c05_r1` | 52 |
| Why does a man count the beds? | `c03_n14` | `c04_n6` | 39 |
| What happens when he runs out? | `c01_n6` | `c06_n6` | 62 |

## Changed from OUTLINE_2
- Paper wristband → six-fingered glove: it hides the hands, it is on screen all the time, and it is funny.
- New: the PRICE list (knee = yawn, leg = nap), so the viewer can do the sum for 300 people himself.
- New: the chain is planted as Omar's pizza joke (c03_n8 / c03_o3) instead of coming from nowhere.
- Rosie does not delete the live video, for the kids in the other beds, not for views. She is right and wrong at the same time.
- Voss is not a villain: he counts. His rule changes at the end (paid for EMPTY beds), which really solves the problem.

## Critique as a bored 14-year-old → what was rewritten
- "Hospital = sad and slow": c02 was cut from 253 to about 215 words; the first heal is at 0:58 and is a joke; the ward is a drum solo, not tears.
- "Why doesn't he just heal a few people?" → c04_n7 answers it before the comments do.
- "He healed everybody, where is the problem?" → the price list comes at about 2:35, before the turn.
- "The ending is just more power" → he does nothing new. He asks for help; the price is shared (300 yawns).
- "Sister cries, brother cries" → sorry scene is three short lines with a joke ("Nine times").
- Risk that stays: c04 is the quietest minute (3:31–4:36). Cut fast there and keep the sandwich beat short.

## Critic pass v3 (another writer) → what changed
- Rosie exposing her brother on purpose was the turn of Ranked Zero. → Her puppet show is live; she only fails to delete it.
- Omar arriving at the last second with the kit was the turn of three other scripts. → He comes back on day two, still angry, with sandwiches.
- Hole: how does a boy who can't stand get from the hospital to the river? → Omar takes the brake off the bed.
- "You've never asked for help" was also the point of Last Place. → "Everybody has taken your hand. Nobody has ever held it."
- The quiet chapter 4 gets one more turn of the screw: Ivy says good night to his shoes. Amara is not called back.
- Nia can run the marathon because of him; that is why she is on the bridge.
- Readers: kid would leave in c04 (no joke for 40 s; still the weakest minute); parent stays; rival creator: "hospital thumbnails are hard";
  editor: closest to Ranked Zero (small Rosie hurt, cruel line, public proof). Do not publish the two next to each other.

## Care
No real illness is named, nobody in a wheelchair is "fixed" as a message (Pike has a bad hip), no blood, no medical advice.
The fall of the bridge is seen from far away; everybody survives.

## Comments
Dilemma (pinned): "If healing everyone closed the hospital and cost your best friend's mom her job, would you still do it?"
Comment moment: `c02_r1` at about 1:33.

## Package
Titles: 1) What If You Secretly Healed Everyone You Touched? (49) 2) What If Your Touch Healed Everyone, but Cost You? 3) What If You Could Heal Anyone but Yourself?
Description:
> A bridge has fallen, three hundred people are hurt, and the ambulances are on the wrong side of the river. You can heal anyone
> you touch. You've hidden it for eleven years. And every time, it takes something out of you.
>
> Would you still heal everyone if it closed the hospital? Tell us in the comments.
>
> Is any of this real? Hiccups that last for years are: Charles Osborne from Iowa had them for about 68 years. The rest is made up.
>
> #WhatIfVille #WhatIf #Superpowers #SecretPower #Animation
Tags: what if, healing power, secret power, healed everyone, healing ability, hidden power, superpowers, hero story, brother and sister,
hospital story, underestimated hero, animated story, WhatIfVille

## Voices (ElevenLabs characters, not generated)
N 6,383 · ROSIE 380 · OMAR 244 · BEN 139 · AMARA 64 · VOSS 49 · PIKE 32 · IVY 20 → cast 928, all 7,311.
House voices: BEN, OMAR, ROSIE, N = Eric (ids in rankzero/voices_eleven.py). New: PIKE old loud man, AMARA warm woman 45, VOSS dry
man 50, IVY small child. Megaphone lines: `c03_o2`, `c07_o1`, `c07_o2` (band-pass filter in audio_cfg).
- 2026-12-28 18:16 lead round 1: all chapters except c07 looked at; fixes in LEAD_FIX1.md done by the lead (wrist grab close-up, BEN6 + ROSIE3 pyjamas in the memory, torn knee, reception with the parrot, empty CARDS stand, chair for Omar, bubbles off faces). Renders he_rfix, he_rfix2; afterwards force `render --shots c06_r2 c06_n9 c06_n10_01` (Rosie breathes). Audio mixed: -22.43/-48.13/-48.11. Next: c07 look, full QA, synccheck, assemble, master, thumbs hethA/B, package.

## Finished 2026-12-28 18:42
9:32 (17,159 frames), package ~/Desktop/YouTube_uzun_videolar/healer, thumbnail "NOT ME"; second one (job hethB2) queued. master silences = planned pauses.

- 2026-12-28 21:10: OMAR + ROUND HANDS (owner): new Omar from la_cast.py (plain ears, flat-top cut, squarer jaw), every drawn finger replaced by lib_anime/la_hands.py, whole film rendered again (`render --force`, log omar_render.log). The six-finger gloves are story and stay.
- 2026-12-28 22:00: Envelope hand (c04_n4_01) also made round. Thumbnails: "NOT ME" first, healer_b2 "ME NEXT!" second.
- 2026-12-28 22:00: ON HOLD. The owner asked if a boy who heals by touch is shirk/magic; they will ask an imam first. Do NOT upload or schedule before their word. Possible changes: a line that the power is a gift from God, 'Saint' out of the hospital name.
- 2026-12-28 22:03: owner's decision: NOT published.

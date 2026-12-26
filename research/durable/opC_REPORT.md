# WhatIfVille opening losses | opC | our films only

MEASURED — The supplied median watching falls from 90% at 5s to 76% at 15s,
62% at 30s, 43% at 60s and 32% at 120s. Much of the loss precedes any rewind.
The clearest extra loss is around the return to the past. Future promises hold relatively well.
GUESS — Keep one promise from Hook v3. Test removing the mandatory reset first.

## MEASURED — how to read the numbers
OURS.txt has 10 curves (98–3,161 views), 9 timed scripts, 194 lines.
Copypower has no lines. It contributes to the baseline only. No invented timings.
Unit = percentage points of remaining audience lost per second. Positive means worse.
For each 5s bin divide reported conditional loss by five and take the other nine films' median.
Average that baseline over the exact overlap of each line with each bin.
Subtract from supplied line loss/s. Weight by seconds, never views. Omit silence before line one.
Use last reported rate to 120s for final lines. Their actual ends are unknown.
LOO = minimum and maximum after dropping each film and rebuilding baselines. No confidence intervals.
Rounded input, medians and averaging mean results need not center on zero.

## PATTERN — hand coding
One main function per line. All non-narrator speech counts as dialogue, including news.
Jump covers major time resets and replay. A passing age or date can stay under joke or action.
Prophecy includes forward teasers. Fun means playful use of the ability.
Event is separate. A concrete change, discovery or decision counts, including one in speech.
Descriptions, promises and repeating a known state generally do not. This is a reading of the
script, not a count of movements. Mixed lines and clipped text make some calls uncertain.

## MEASURED — loss above expected
Class                 Lines Films   Extra     LOO range
Action now              30    9    +0.124    +0.008 to +0.151
Power for fun            9    4    +0.008    -0.033 to +0.020
Danger                  12    7    -0.010    -0.125 to +0.061
Premise                 19    9    -0.055    -0.104 to -0.046
Prophecy                10    8    -0.177    -0.277 to -0.117
Jump                     9    7    +0.461    +0.340 to +0.584
Backstory / identity    25    8    +0.105    -0.027 to +0.202
Routine                  3    3    +0.178    -0.091 to +0.381
Joke                    20    7    -0.002    -0.135 to +0.083
Dialogue                51    9    +0.008    -0.055 to +0.030
Emotion                  6    5    +0.251    -0.012 to +0.360

MEASURED — Equal film weights give jump +0.510, prophecy -0.209 and action +0.065.
Using 5s bins for observed loss too gives +0.482, -0.149 and +0.130 respectively.
Dialogue vs 143 narrator lines gives -0.055 [-0.098, -0.013]. Small relative advantage.
No-event second or later (69) vs first or isolated (38) gives -0.025 [-0.081, +0.021].
Equal film weights reverse that contrast to +0.064. No reliable two-line penalty.
Start-to-start seconds include pauses. Text truncation makes word counts unreliable.
Under 4s (68), 4 to under 8s (86), 8s+ (31) give +0.080, +0.049, +0.055.
Long minus short -0.026 [-0.033, +0.114]. Excludes nine final lines. No clear length rule.

## MEASURED — does loss accelerate at the first dated rewind?
For each film take 10s after minus 10s before the line start. Subtract the same change
at the same clock time averaged over Language and Youtuber (no explicit dated reset).
Average once per rewind film. Brackets give LOO including removal of either control.
Hidden 44.9s +0.843, Lastplace 37.3s -0.070, Loser 28.2s +0.212,
Rankzero 29.7s +0.041, Heavyhouse 38.1s +0.420, Nevermiss 20.7s +0.744,
Backpack 13.5s +0.255. Backpack's own loss slowed slightly, controls slowed more.
All seven +0.349 [+0.259, +0.439]. Using 5s each side +0.529 [+0.388, +0.651].
Only “Three weeks earlier” (3 films) +0.365 [+0.126, +0.527] over 10s each side.
Nevermiss and Backpack rewind partway through a line. Moving both to the next line
gives +0.319 [+0.232, +0.384]. Excluding both gives +0.289 [+0.151, +0.390].
Counting Youtuber's prior life at 27.3s as a rewind gives +0.325 with Language alone.
Language also recalls infancy. There is no clean randomized no-flashback comparison.

PATTERN — 6/7 adjusted changes positive. In 3/3 exact phrase sheets the setting also
changes (Hidden to alarm, Loser to party, Rankzero to school chores). Language shows
the airport search and resolution in one location. Eight measured scripts have matching
sheets. Heavyhouse lacks one. Nolook has no curve. Stills cannot time viewer exits.

GUESS — Viewers may accept the promise and leave when the film postpones its answer.
The words, scene change, preceding low loss and next beat travel together. We cannot
isolate them, infer individual exits from net curves, or separate topic, audience and device.
Action can follow a reset. Its excess shrinks to +0.008 without Backpack. Keep testing it.

## GUESS — next cut to test
0–5s Show who is in trouble and what Ben can reach. Make both readable in one wide shot.
5–15s Let Ben try the ability. Show a visible change and one character reacting to it.
15–30s State one rule and one consequence. Pay off the first attempt before leaving the scene.
30–60s Stay with the consequence. If history matters, reveal it through an object Ben uses now.
60–120s Give Ben a second choice. Let someone else respond and change what he must do next.
Test matched cuts with the same opening and payoff, varying the reset. Compare 10s either
side and retention at 60 and 120s. These data give no reason to mandate shorter lines.

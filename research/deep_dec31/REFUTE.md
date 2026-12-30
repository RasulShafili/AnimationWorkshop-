# REFUTE: independent check of the lead's claims (2026-12-30)
Data: chn/ only. 1,267 of the 1,542 channels are at least half "what if" titles with films over 200 s. Own code is in `ref/`.
Brackets are 95 % intervals from a bootstrap by channel. "10k" = the film or channel passed 10,000 views.
"No hit yet" = films made before the channel's first 10k film. This is the fair test for a small channel.

## Problems in the data that touch everything
- **Ages are wrong above 28 days.** YouTube says "1 month ago" for 30-59 days, and the file stores that as 29.8 days.
  So the lead's "under 32 days" group is really "under 60 days": 167 of its 387 channels are 30-59 days old.
- Discovery has bias in both directions. Search shows successful films more often (share too high). Known strong channels were
  removed first (share too low): 132 young ones with 10+ films sit in ch/, and 124 of them have a 10k film.
- We see views today, not views on the day of upload. Deleted films and closed channels are not visible.

## 1. "35 % have a 10k film, 17 % a 100k film; we are a bit above the median": WEAK (number right, label wrong)
| Channels with 10+ films | n | 10k | 100k |
|---|---|---|---|
| lead's group (really 0-59 days) | 387 | 35.9 % [31-41] | 18.6 % [15-23] |
| really under 30 days | 220 | **21.8 %** [16-27] | **10.9 %** [7-15] |
| really 30-59 days | 167 | 54.5 % [47-62] | 28.7 % [22-36] |
| lead's group, not counting the films that found the channel | 387 | 30.7 % [26-35] | 12.1 % [9-16] |
| lead's group + all young channels from ch/ (upper limit) | 519 | 50.7 % | 33.7 % |
- Our place STANDS. Against 65 channels that started 14-20 days ago (10+ films) we are at percentile 62 for total views (8,425 vs
  median 4,398), 63 for best film and 57 for median film. Among similar-age channels without a 10k film: percentile 93.

## 2. "Breakouts come early; rare after 21 films": numbers STAND, "early chance / penalty" is FALSE
- Median first 10k film = number 3 (quartiles 1 and 7.5; 183 channels). Chance that the next film is the first 10k film:
  film 1: 9.9 %, film 2: 4.5 %, 3-5: 3.4 %, 6-10: 2.1 %, 11-20: 2.2 %, 21-40: 0.8 % [0.2-1.7] (only 5 hits).
- **Selection explains it.** I shuffled film order inside each channel. The first film is the hit in 26 % of cases, shuffled 28 % [23-34].
  First hits come slightly LATER than chance (relative position 0.30 vs 0.26 [0.24-0.29]), not earlier.
- A model with a fixed quality per channel and no penalty predicts 8.7 % for film 1, 2.1 % for film 8 and 0.6 % for film 30: close to the data.
- No sign of a penalty. This data cannot fully exclude a small one.
- After 21 films without a 10k film, 5 of 51 channels got one later. If their best film was 1k-10k (like us): 4 of 14. Best under 1k: 1 of 37.

## 3. Topics: WEAK as a whole (some parts stand, two are false)
Ratio = 10k share of the topic / all other films, only "no hit yet" films. "Adjusted" = percentage points, all films, controlled for film age,
length, film number, language and search discovery.
| Topic | n | 10k | ratio | adjusted | same channel, topic vs other films | verdict |
|---|---|---|---|---|---|---|
| infinite IQ | 455 | 2.4 % | 0.66 [0.29-1.10] | -9.2 [-12,-6] | x1.0 | WEAK: bad between channels, average inside a channel |
| every day / every time | 628 | 2.2 % | 0.60 [0.32-0.95] | -7.4 [-10,-5] | x0.8 | **STANDS** |
| secret training | 251 | 4.4 % | 1.22 [0.59-2.02] | -0.2 [-4,+4] | x1.4 | **FALSE**: average or a little better |
| strength / training | 689 | 3.2 % | 0.88 [0.50-1.30] | -3.4 [-6,-1] | x1.2 | WEAK: about average |
| known worlds (borrowed) | 617 | 10.5 % | 3.53 [2.65-4.59] | +21.4 [16,27] | x1.4 | **STANDS**, strongest topic effect |
| family member as character | 177 | 13.0 % | 3.84 [2.43-5.56] | +24.2 [15,32] | x1.6 | only with a borrowed or folklore figure |
| same, NO borrowed figure | 104 | 2.9 % | 0.96 [0.00-2.17] | +1.7 [-3,+7] | x1.2 | **FALSE**: average (only 3 hits) |
| crush / romance | 569 | 7.6 % | 2.30 [1.62-3.19] | +7.6 [3,13] | x1.5 | **STANDS**, also without borrowed figures (2.99) |
| school | 256 | 3.1 % | 0.86 [0.33-1.53] | +3.3 [-2,+9] | x1.4 | WEAK: better views, no better 10k chance |
Family rows leave out "trains you" titles. Non-English titles are only 65 of 10,512: no effect.
One channel gives 27 % of all IQ hits and one gives 24 % of the non-borrowed family hits; the other rows are at 12 % or less.
Worse than anything the lead named: time stop / loop (2.1 % of all films, base 13.7 %), mind reading (3.9 %), perfect skill / luck / copy (6.4 %).

## 4. "More uploads per day do not go with a breakout": STANDS
- 541 channels with exact dates (4-13 days old): rank correlation of upload rate and best film = 0.01 (p 0.79).
  10k share: 0.5-0.9 a day 21 %, 0.9-1.3 a day 25 %, 1.3-2 a day 20 %, over 2 a day 10 % [0-24] (n 21).
- Rate BEFORE a hit (first 5 days, no hit there): later hit 6.8 % / 5.9 % / 5.9 % / 3.3 % for 1-2 / 3-4 / 5-6 / 7+ films. Flat.

## 5. Eight topic groups without borrowed characters
Sorted by the fair number: each channel has one vote. Base for all non-borrowed films: 8.9 % [7.6-10.3]; "no hit yet" base 3.0 %.
| Group | films | channels | 10k per film | 10k, one vote per channel | no hit yet (films) |
|---|---|---|---|---|---|
| 1 cold / mean / popular girl | 61 | 22 | 49 % | 33 % [16-52] | 33 % [8-75] (12) |
| 2 marriage, wife, husband, roommate | 72 | 52 | 32 % | 27 % [16-39] | 21 % [9-33] (44) |
| 3 born / grew up in an extreme place | 76 | 60 | 18 % | 20 % [10-30] | 6 % [0-14] (50) |
| 4 mafia, assassin, police, hacker | 131 | 102 | 24 % | 19 % [12-27] | 10 % [4-18] (79) |
| 5 bully | 111 | 77 | 23 % | 16 % [9-24] | 10 % [3-18] (59) |
| 6 raised by people / crowds / criminals | 117 | 83 | 14 % | 16 % [8-24] | 6 % [1-12] (83) |
| 7 your crush | 862 | 191 | 18 % | 15 % [11-20] | 7 % [5-10] (487) |
| 8 reborn / baby | 550 | 241 | 16 % | 14 % [10-18] | 6 % [4-9] (378) |
- Safest: crush and reborn (many channels, narrow intervals). Groups 1 and 2 look best but are small. Groups overlap (1, 2, 5 with 7).
- These are the best of about 38 groups, so expect the real numbers to be lower. Topic order is fairly stable between two halves of the channels (rank corr. 0.71).
- Left out: "you become / are born a girl" (36 %, but one channel has 61 % of the hits); "raised by animals" (14.5 % [6-26], 36 channels).

## 6. What the lead missed: film length and the level of the last films
- **Length.** Inside the same channel, a film twice as long gets about x1.6 views (log2 +0.69 [0.51-0.86], 575 channels, controlled for film
  age and number). It holds for 5-20 min without compilations (+0.65) and on channels without a hit (+0.60 [0.36-0.85]).
  Channels with a median of 11-14 min: 48 % [39-56] have a 10k film; 9-11 min: 37 % [29-45]; 7-9 min: 29 % [20-38]; 20-40 min: 26 % [13-39].
  Our median is 9.3 min. This is a correlation: longer films may also be the better-made ones. A test at 12-14 min is cheap.
- **Level of the last 5 films** (median views, no hit yet) goes with the next five films containing a 10k film: under 30 views 0.3 %, 30-100 5 %,
  100-200 12 %, 200-500 26 % [17-36], 500-1500 44 %. Part of this is look-back: a hit also lifts older films.
  Ours is 416 (films 3+ days old). Closest group (11+ films, best 1k-10k, last five at 150-800): 5.0 % per film [2.4-8.9], 12 hits in 238 films.
- Copying the words of another channel's earlier 100k film gives no clear gain (3.9 % vs 2.7 % "no hit yet", intervals touch).

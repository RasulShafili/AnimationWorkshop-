# Night analysis 30->31 Dec 2026 (owner: work alone until 08:00, find the REAL reasons we stay small; both channels may be read, change nothing)
Scripts: h1/h2 harvest, d1 discovery, ages2 base rate, b1 breakout, b2-b4 topics, m1 title model, t1/t2 blind tests, r1 scores, j1 AI-judge accuracy. Blind lab: ~/blindlab (jobs, out). 
Facts so far:
- Studio 30 Dec: 87.3K impressions, CTR 5.2 %, AVD 2:51 (films 1:24-2:53 = 16-31 %), 33 subs, 99.2 % new viewers, 92.7 % of watch time Suggested. believe on IFJitsu (32.7K subs): 28 impressions in 3 h 44.
- 1,542 random what-if channels of the last month. Young + 10 films: 35 % have a 10k film, 17 % a 100k film; ours total 8.4K = a bit above median, no breakout. First hit is film #3 (median); after 21 films without: 4 of 56; but if best was 1-10k (like us): 7 of 19.
- Uploads per day: hits 0.70, none 0.76 -> more films does not help.
- Topics, share >=10k on small channels (base 13 %): known world 41 %, school 20, crush 17, raised by 16, stronger/training 10, IQ 8, every day/time 8, secret trainer 5.5, reborn 5. Our films sit in the worst groups; "pretending to" 25 % = our best film hidden.
- AI judges (Codex) choose the video with 10x more real views in only 40-46 % of pairs (coin 50), Claude 62 %. They like our titles, thumbs and scripts more than real hits. => AI taste must not decide.
- Picture only (2 blind judges): ours LOSE to hits in closeness 4.3/6.8, emotion 5.2/7.3, character 4.7/6.9, professional 5.8/7.4.
Running: dxREF (refute), M1-M3 (head size per frame), g1.sh (44 small-channel films, first 130 s).
- REFUTE.md (independent): base rate really 0-59 days; under 30 days 22 % have 10k, 11 % 100k; we are percentile 62. Early hits = selection, NO penalty. "every day/time" weak STANDS; secret training average; strength average; IQ weak between channels; family alone average (needs folklore/known figure); crush x2.3 STANDS; bully, mafia, extreme place, marriage/roommate good. LENGTH: twice as long = x1.6 views inside a channel, 11-14 min best; ours 9.3.
- Like rate ours 0.9-1.7 % vs rival hits 0.55 %: people who stay like it. Shorts: 34 % of hits have them, 56 % of nones.
- Our impressions do not follow CTR or watch time (18 films, rank corr. about 0). Last 6 films: CTR 4.2 vs 5.9, watch 117 vs 139 s -> our AI-made "improvements" did not help.
- Head size/emotion measured per frame: no significant difference (big heads 11 % vs 23 %, p 0.07) -> picture is only a hint.
- Running: dxREF2, learned-taste test L0-L3/K11/K31 (key lead_only/pairs_key.json, score with p2.py).
- CORRECTION: AI judges asked "which film GOT the views" (hit >=30k vs miss <300, small new channels, no borrowed characters) are right: titles 66-72 %, THUMBNAILS ALONE 77-78 % (86-94 % when sure), word model 76 %. So thumbnails carry real information. The first test (B/C/K1, "what would you click", old big channels vs new) was unfair: do not use it as proof that AI cannot judge.
- pairs2 / U / W test is INVALID (our titles repeated, judges used the repetition). Fair version: p6.py, ~/blindlab/fair1-6, F/G judges, key lead_only/fair_key.json, score p7.py.
- "but ..." titles: 6.6 % vs 12.5 %, but inside a channel no loss (x1.2) -> not proven. Digits in title: no-hit-yet 2.1 % vs 3.2 %, inside x0.87 -> slightly weak.
- Ideas: I1-I3 (30 titles each) -> judge + word model + clones.
- REFUTE2: romance STANDS (14.9 % vs power alone 3.9 %, inside channel x1.53); person words without romance WEAK for 10k but x1.4 views; pretending WEAK (unseen 0/34), elevator FALSE, unwanted child x2.4 views (hits weak), 12-14 min weak (x1.15-1.23). Odds of our next 10k film: unknown, rough 8 % [0-25] in 10 films.
- FAIR test p7 (6+6 judges): thumbs control 69 %, OURS beat a miss 88 %, beat a real HIT 77 % -> thumbnails not the main cause (caveat: AI judges may like our AI style). Titles: control 52 % (no skill) -> says nothing.
- Twins w1.py: 18 of our topics, we beat 53 % of small channels with the same topic -> average. w2/w3: same title, hit channel's other films median 2,600 vs 39; before first hit 798 vs 70 (first hits only 0-6 days old: 459, no-hit channels 38, OURS films 1-6: 390) -> our start level is like channels that later hit.
- Same-title thumbs: judges 70 % (vote 73 %).
- a1.py first 125 s: wpm, loudness, sentence length same as hits; cuts/min hits 31.5, ours 23.5, flops 17 (n 8/14/10, hint only).
- BIG FINDING (Studio, traffic source table per film): Suggested = 77-95 % of views. hidden: 11.6K of 34K impressions were JUNK (playlists of the drama "The World's Strongest Courier", CTR 0.8 %, 21 s); real Suggested CTR 8.4 %, 2:47. It came out 17 Dec next to IFNation "Reborn 1,000x Stronger" (17 Dec, 537K) and "Body Adapted..." (18 Dec, 1M) which sent the most viewers. heavyhouse: 81 % of suggested from hidden. Last films (sayno, heavier, sister): no parent above 1-2 %.
- WAVE test v1-v4: no-hit channels, no borrowed characters: big same-topic film 0-2 days before = 5.3 % >=10k vs 2.4 %, inside channel x1.76; 2-4 days x1.18; later about 1. Without look-ahead (43 reliably big channels, v4): 4.1 vs 2.7 %, inside x1.48 (0-2 d), x1.30 (3-6 d), x1.04 later, never x0.77. -> speed matters; our films wait for weeks.
- Chance per film for a channel without a hit 2.9 %; 21 films without a hit = 53 % by luck alone.
- Suggested-only CTR: hidden 8.4, language 7.2, lastplace 6.9, nevermiss 6.1, loser 4.5, heavier 4.3, sayno 4.1 -> earlier claim "impressions do not follow CTR" was partly distorted by junk.
- CTR/watch vs impressions, suggested only, 15 films: no relation (rho +0.16 / -0.07); hidden is simply best in both. heavyhouse got its viewers from hidden and they watched 4:53 of 9:29.
- Same-title pairs, first 2 min: cuts/min 24 vs 22.8, ours 21.6; PICTURE judges (4, P1-P4, q1.py): hit vs miss 0.45-0.56 = coin, ours equal to hits -> drawing quality NOT the cause. Notes "jumps/confusing": ours 45 %, hits 22 %, misses 6 % (hint).
- Length: films over 300K median 14.2 min; small 10k+ 13.4; small all 11.4; ours 9.3.
- NEW TOOL tools/wave_radar.py + wave_channels.json (31 channels, 9 s). URGENT fit: lunchchef <-> IFNation "Grandma Secretly Trained You to Be the Best Chef Alive" (30 Dec evening, 181K in 10 h); wrongkid <-> Sardo "Everyone Had a Superpower... Except You!" (0.5 d, 312K).
- Running: twc (whisper of pairs) -> tx.py -> text judges; cx_dxWAVE2 -> REFUTE3.md.
- DONE 31 Dec: REPORT.md, skill topic-research top section, memory real-causes-dec31, tools wave_radar/title_score. The older line 'watch 117 vs 139' includes hidden; without it 128 -> 132 s, CTR 5.6 -> 4.9.

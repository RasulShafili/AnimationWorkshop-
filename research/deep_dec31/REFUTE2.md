# Round 2 — first 10k film
I reused ref/base.py, topics.py and the b5/b6 title rules in ref/round2.py. Data from chn/ only.
Like c3, I used uncapped channels with oldest recorded age below 62, at least half What If / If You.
A–C use films labelled 3 days through one month. One month means 30–59 days, kept in its own group.
Stop at the first film with ≥10,000 views, including it. Count earlier hits even on excluded films.
I removed likely borrowed names with BOR and screened out sleep and compilation titles. Keywords can miss both.
Rates average each channel's share in each group. Short runs ending in a hit can raise these rates.
Adjusted gaps are percentage points from linear models controlling for log age, month bucket, log film number,
first film, search discovery and log length plus over 20 min (length omitted in C).
View ratios compare geometric means of views + 1 within channels trying both, with the same controls.
Each channel gets equal weight per side. Brackets give 95% channel bootstrap intervals, 1,500 draws unless noted.
“Unseen” drops films used to find the channel. This checks search bias but cannot undo channel selection.

## A — STANDS for romance and views, WEAK for other people's 10k advantage
Power alone averaged 3.9%, or 2.5% unseen. The original 17–22% vs 7.6% does not carry over.
- Crush/girl/romance averaged 14.9%. Unseen 13.0% vs power 2.5%, adjusted +9.7 [5.8,13.9].
  Inside 118 channels, unseen views were 1.53× [1.17,1.98]. Against all other unseen titles the gap was +7.4 [3.3,11.9].
- Removing b6 romance words including crush and girl, person titles averaged 6.9%, adjusted +4.2 [1.4,7.1].
  Unseen 2.8% vs 2.5%, +0.6 [−1.5,2.7]. Views still rose 1.41× [1.13,1.75] in 206 channels.
- Unseen person alone and person plus power averaged 2.5% and 2.7%. Adding stranger, bullied and unwanted gave 2.7%.
  A person word can describe you. Requiring “your” or “with” near it gave 2.0% unseen and 1.49× views [1.14,1.91].

## B — Only one clear 10k result, in the opposite direction
Each b5 group vs the rest. Counts are hits/films. The percentages are channel averages.
- Pretend / secretly a — WEAK. 2/48, 5.0% vs 10.1%, adjusted +0.4 [−6.0,8.2]. Views 1.59× [1.11,2.22]. Unseen 0/34.
- Turned into / became a — WEAK. 6/50, 12.2% vs 9.9%, +4.8 [−3.9,15.1]. Views 1.70× [1.03,2.91].
  Without romance, 3/42 and 1.30× [0.73,2.36].
- Elevator / stuck — FALSE. 1/60, 1.0% vs 10.3%, −5.7 [−8.9,−2.2]. Views 0.83× [0.58,1.14].
  Adding locked in with and stuck with gave 1/62. Unseen gap −4.0 [−6.7,−1.1].
- Unwanted / abusive including orphan, adopted, foster and homeless — WEAK for hits, STANDS for views.
  5/33, 16.1% vs 9.9%, +8.3 [−4.1,22.4]. Adding poor child/kid/boy/girl gave 5/35.
  Unseen 2/28, +3.4 [−5.1,15.2], yet 2.39× views [1.48,3.93]. These words cover quite different stories.

## C — WEAK for a target length or ceiling
Minutes exclude the upper endpoint. First compare channels with no hit anywhere in the snapshot.
- 12–14 vs 9–10 gave 1.15× views [0.87,1.51] in 81 channels. Including the whole 14th and 10th minute
  bands (12 to under 15 vs 9 to under 11) gave 1.23× [1.01,1.51] in 177. The result depends on the cut.
- 15–20 vs 9–10 gave 1.41× [1.00,2.02] in 75. Against 12–14 it gave 0.99× [0.77,1.31] in 111.
- Including first hits, 12–14 vs 9–10 gave 1.16× [0.86,1.58] and +1.3 points [−1.9,4.5].
  Moving from 12–14 to 15–20 gave +0.2 [−3.1,3.4]. A plateau fits. A hard limit is unproven.

## D — WEAK scenarios only, in order of next 10 / 20 / 40 films
Of channels with 21 films below 10k, best 1k–under 10k and another upload aged 3+ days, 17 qualified.
Only five had last-five median 150–800 like our ~400. Follow-up stopped at a borrowed/sleep/compilation film.
They had 16, 4, 4, 0 and 7 eligible follow-ups and zero hits. Even in those five the possible shares are
0–80%, 0–100%, 0–100% if missing outcomes can go either way. Our individual odds are unknown.
Across all 17, only one hit (crush, outside our recent-view range), at upload +2 with 12 still observed.
Only 3 reached +10, 1 reached +20 and none +40. Assuming unrelated dropout gives 1/12 by +10.
- Unchanged mix, repeating that same conditional chance every ten films gives 8% [0–25], 16% [0–44], 29% [0–68].
- If better topics doubled the hit rate over time, 16% [0–44], 29% [0–68], 50% [0–90]. This is a what-if only.
These use 1 − (1 − 1/12) raised to the number of ten-film blocks, doubled exponent for the second row.
5,000 channel draws vary only that one event. Intervals miss model uncertainty and cannot capture unseen late hits.
A hit can lift earlier views. We lack views at film 21, equal viewing time and evidence that switching causes a lift.

## E — WEAK for saturation
Adjusted 10k gap vs other titles at 3–10 days minus the same gap at 14–28, using recorded labels.
All 17 b5 intervals cross zero even before allowing for multiple tests. Reborn fell most among larger groups
(19.1% older to 6.4% newer, gap change −12.9 [−27.3,0.2]). School −4.3 [−14.2,4.2], raised by −12.1 [−38.8,8.3].
Crush rose from 7.7% to 12.7%, change +6.0 [−4.1,15.7]. Strength +3.2 [−1.6,8.5], IQ +0.3 [−5.8,6.5].
Secret training had 194 newer films vs just 5 older. Supply looks up. Different channels and viewing time obscure demand.

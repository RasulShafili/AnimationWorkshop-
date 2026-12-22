# Report: critic (2026-12-22)

## Ready: v3 of all four scripts
| film | words | est. | shots | cast / all characters | gates |
|---|---|---|---|---|---|
| lastplace | 1,399 | 9:35 | 188 | 1,019 / 7,325 | 0 FAIL, 0 FAIL |
| nolook | 1,400 | 9:31 | 171 | 751 / 7,211 | 0 FAIL, 0 FAIL |
| drawn | 1,400 | 9:38 | 172 | 973 / 7,181 | 0 FAIL, 0 FAIL |
| healer | 1,400 | 9:34 | 172 | 928 / 7,311 | 0 FAIL, 0 FAIL |

`lines.py`, `storyboard.md` and `NOTES.md` of each film are in step. Each NOTES.md has a section "Critic pass v3": hole → fix.

## Biggest changes
- lastplace: Rosie no longer stands by for six hours; she carried 50 people unseen. His legs give up, he waits for the noise, nothing falls.
  He walks the last 98 metres (running would stop the world, so he would always win). He lies to Dot and has to own up.
- nolook: "leave proof up there" and "test it alone" are answered. Omar stays. Max admits the only lie he ever told.
- drawn: starts with the cat (0:36, before about 1:16). Brakes drawn on the bike prepare the eyebrow ending. "What if I drew a third moon?"
- healer: the show is live, Rosie only fails to delete it. Omar comes back on day two. The bed takes Ben to the river.

## Ranking and biggest weakness
1. lastplace: super speed is familiar; nothing new until the first bow at 3:15.
2. nolook: most original idea, but Ben is passive in chapter 5.
3. drawn: needs about ten good creature designs; most expensive to draw.
4. healer: closest to Ranked Zero; chapter 4 is still the quietest minute. Do not publish it next to Ranked Zero.

## How to use
```
python3 longform25/story/check_script.py longform25/lastplace
python3 research/backlog/storyboard_check.py longform25/lastplace
sed -n '/Critic pass/,/## Care/p' longform25/lastplace/NOTES.md     # why each line is as it is
```
- `research/durable/critic_readers.md`: four readers, the line where each leaves, repeats between the films, fact check.
- `research/durable/critic_v2_backup.md`: the old lines, to take one back with `research/backlog/edit_lines.py`.
- `research/backlog/SUMMARY_AZ.md`: final stories for the owner.

## Not verified
- The four readers are one model playing roles. No real viewer and not the owner has read v3.
- Lengths are estimates; no voices were made. Spoken text was not tested aloud.
- Facts were checked from memory only, no web. All are in critic_readers.md.
- Titles were not compared with YouTube. Run `topic-research` before building.
- Storyboards: the gate checks rows and sets, not whether a picture is good. I rewrote the rows of changed lines and did not redo the others.

## Missing / for the lead
- `longform25/story/BANK.md` was not in my files. Out of date there: "a prank with laces" (lastplace) is now a pair of spare shoes;
  Omar "arrives" with the kit only in drawn. Worth adding: "a joke early is the solution later" (bike brakes), "the helper was there all along".
- All four finals are still a crowd in a public place. The next script should end with nobody watching.
- lastplace has one new speaking voice (DOT, one line) and COACH now has three lines: give COACH his own voice.
- New drawing jobs from v3: sleeping ink pony (drawn), bed ride with Ben sitting (healer), school bag on the weather vane (nolook),
  Rosie carrying an adult and the neat half of the row on the grass (lastplace).

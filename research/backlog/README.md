# Script backlog — 2026-12-22

Files: `PREMISES.md` (6), `CAST_BIBLE.md`, `OUTLINE_1..3.md`, finished script `longform25/rankzero/lines.py` (+ `NOTES.md`).

## Ranking
| rank | premise | type | why |
|---|---|---|---|
| 1 | Ranked Zero at a School for Heroes | secret / underestimated | It hits two of Hidden's suggested source shapes in one title ("ranked the WORST" ability + "School of Heroes") and keeps Hidden's proven engine (the weakest kid is the strongest). The 3 m rule is original and simple to draw. Rosie's exposure and Omar's kit work naturally. → **scripted** |
| 2 | Secretly Healed Everyone You Touched | secret | The healing-ability videos are a direct source of Hidden's traffic. It has the strongest moral twist (healing everyone closes the hospital), which makes a good pinned dilemma for comments. → OUTLINE_2 |
| 3 | Everything You Drew Came to Life | **control** (no secrecy) | The best of the two controls: same cast and school, a public power, a clear escalation ladder and an easy thumbnail. It is ranked into the top 3 because the Round 3 plan runs 2 lane films + 1 control per batch. → OUTLINE_3 |
| 4 | Fastest Human but Always Came Last | secret | It matches Hidden's winning title shape and the Flash outlier (295×), but it is so close to Hidden's structure that it risks feeling like a remake. Post it at least 2 films after #1. |
| 5 | Most Fragile Kid Was Secretly Unbreakable | secret | The comedy and the mum stakes are good, but it is weaker as a single-image thumbnail promise than #1–#4. |
| 6 | Anything You Planted Grew in One Second | control | It is a backup control: the stakes are global rather than personal, which is farther from the cluster. |

Suggested posting order: #1 → #2 → #3 (control), then #4 / #5. Judge each film on impressions at 72 h (≥ 2K = in the
cluster) and comments per 1K views from the pinned dilemma.

## Script check (`python3 longform25/story/check_script.py longform25/rankzero`)
- 99 lines, **1,307 words**, est. 9:00 · **0 FAIL**, 1 WARN (fact-card style on the one real fact, the 2018 Carr Fire fire whirl; kept on purpose)
- Hook v3: cold open 0:00, premise at 0:17, prophecy line in c01, the cold-open frame returns at `c07_n5` (73 %)
- Loops: 4/4 land at 55–83 %. The comment moment, Rosie's dinner question `c02_r1`, is at about 1:31.

## Voice budget (characters)
| voice | chars |
|---|---|
| ROSIE | 252 |
| OMAR | 222 |
| VALE | 110 |
| BEN | 93 |
| BLAZE | 30 |
| **Cast total (ElevenLabs)** | **707** (budget 3,000) |
| Narrator N (Kokoro) | 6,328 |

## Added 2026-12-22 (helper "scripts")
Four finished scripts with storyboards, NOTES (loops, critique, package, voices): `longform25/{lastplace,nolook,drawn,healer}`.
Owner summary: `SUMMARY_AZ.md`. New premises: `PREMISES_20.md`. Patterns: `longform25/story/BANK.md` section 4.
Tools: `storyboard_check.py <film>` (coverage, order, shot length, voice characters), `edit_lines.py <film> <edits.py>` (rewrite lines by id).

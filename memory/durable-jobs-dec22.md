---
name: durable-jobs-dec22
description: 2026-12-22 — hesab2/hesab3 (end 12-24) spend their last limits on permanent libraries (lib_anime cast/moves/fx/sets, pipeline, scripts, sound, proof film); status files and how to resume
metadata:
  type: project
---
Owner 2026-12-22: rankzero is parked (awaiting his review); use up both guest Claude accounts, but only on things that make later films easier and stronger, no filler.
Accounts end 2026-12-24 (owner; hour unknown), so plan everything important to be done by 12-23 evening.
Jobs in Animations/research/durable/: job_<n>.txt, progress <n>.md, result <n>_REPORT.md, flags research/.done_du_<n>, logs research/relay_du_<n>.log.
- hesab2: cast (la_cast/moves/acting), fx (la_fx/objects). hesab3: sets, pipe (fk stale/finish/master + new QA checks), scripts (4 finished scripts), then sound, then proof (40 s test film made only from the library).
- Usage at the start: hesab2 54 % of the week, hesab3 9 %. Check: `CLAUDE_CONFIG_DIR=~/.claude-hesabN claude -p "/usage"`. One free limit reset per account, the owner clicks it in Settings > Usage; then `rm research/limit_hesabN.txt` so the relay goes on.
**Why:** four films = ~42,000 lines of film code (cast, moves, sets, shots), much of it copied from film to film.
**How to apply:** when done, review the reports, look at the sheets, merge into the skills; next film = lines + shots on lib_anime. Unfinished jobs go to Codex with tools/cxrelay.sh and the same job file. Related: [[helper-week-durable]], [[second-account-helper]], [[growth-plan-dec21]].

**Status 2026-12-22 17:15:** ALL durable jobs done: library reviewed (484 approved, 5 weak vehicles: side or 3/4 view only), proof film `longform25/proof_test` OK (38 s, 14 shots, about 13 lines of code per shot against 66 in rankzero). New films: `pipeline/newfilm.sh <name>`, copy the writing style of proof_test, `strict = true`. Lesson: mood names outside la_cast.EMOS draw a neutral face silently.

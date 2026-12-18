# Helper-account week (2026-12-17 → ~12-24): build things that stay useful after the week

Rule: hesab2 / hesab3 (claude -p via tools/helper_claude.sh) spend the week on PERMANENT tools, libraries and docs.
Film-specific work (heavyhouse) only uses them. Every job ends with: code in a shared place + a SKILL.md section + a test.
Source of the priorities: research/error_audit.md (15 recurring error classes, 8 token wasters).

| # | Durable result | Who | Status |
|---|---|---|---|
| A | `longform25/ifn/motionqa.py` — numeric motion/logic gate (walk-in-place, rubber arm, detached prop, floating, seat missing, face cover, cut jump, pop, frozen, bubble flip, edge cut) validated on hidden v2/v3 | hesab2 | DONE 01:13 (21 v3 hits, ~14 % false) |
| B | ONE shared pipeline `longform25/pipeline/` (timeline, render, audio, assemble, short) taking a film arg; per-shot hash → incremental re-render + automatic out/changed.txt; `newfilm.sh` makes a film folder with only lines/cast/sets/shots/config | hesab2 | DONE (filmkit, proven on hidden) |
| C | Acting library v2 with tests: walk/run that travel (walk_dx), sit/stand with real seat, carry, lift-by-collar, kneel, laugh (hands up), pull/push contact helpers (hand anchored to a prop point), both facings; gallery + motionqa clean | hesab2 | partly (acting2.py: heavy walk, crawl, sofa carry… built in heavyhouse) |
| D | Script tools: `story/check_script.py` (word count → minutes, line length, hook rule: questions by 0:20, where each loop closes in %, speaker mix narration/dialogue) + hook/beat bank from STORY_STUDY + our best films | hesab3 | DONE (check_script.py, BANK.md) |
| E | Owner error registry `research/owner_errors/REGISTRY.md`: every owner error ever → check code in motionqa or "visual only"; AGENTS.md shortened to "motionqa must print 0" | hesab3 | DONE 12-17 (73+12 rows, 8 new checks, test_motionqa 17/17; hidden 21→25 hits) |
| F | Asset library growth (assetlib conventions, APPROVED.md): sets/props for house interiors, basement machine room, gym, city skyline, dial/gauges; each with a large review sheet | hesab3 | DONE, pending owner review |
| G | Package tools: description/tags/short_text + thumbnail-prompt generator from lines.py (house rules), one command | hesab3 | DONE (fk package) |

After each job: Claude (main) reviews the report, spot-checks, updates memory/skills, runs tools/sync_github.sh.
Backups: use git commits/tags before fix rounds instead of *_vN.py copies (audit §4.1).

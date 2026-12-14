---
name: codex-helper
description: "Owner's Codex subscription is my helper (2026-12-09) — delegate code/render tasks via codex exec, I keep story + final QA"
metadata:
  node_type: memory
  type: project
  originSessionId: 65bfaf1b-d988-4599-bb37-de3cb73c5a54
  modified: 2026-12-09T12:26:42.834Z
---

Since 2026-12-09 the owner wants me to use their Codex CLI (codex-cli 0.175, logged in, ~/.local/bin/codex) as my assistant in video making.
Rules for Codex live in `~/Desktop/Animations/AGENTS.md`.
Call pattern: `codex exec -C ~/Desktop/Animations -s workspace-write -o <dir>/report.txt "<task>" < /dev/null > <dir>/codex.log 2>&1` (ALWAYS `< /dev/null`: in a background shell codex otherwise hangs forever on "Reading additional input from stdin") in the background. For a follow-up in the same session use `codex exec -c sandbox_mode='"workspace-write"' resume --last -o ... "<fix list>"` (resume has no -s flag; without -c it runs read-only and does nothing). Then read the report and check the contact sheet myself.
First test (longform25/codex_test): 4-s kitchen shot with ifnlib. It came out clean and correct on the first try, using about 73K Codex tokens.

Limit (owner 2026-12-09: "don't let Codex run out, use it at a normal level"). Check usage after each job: newest ~/.codex/sessions/*/*/*/*.jsonl → last `"rate_limits"` (primary = 5 h window, secondary = weekly). Keep the 5 h window under ~70 % and the weekly window to about 14 % per day. If it is higher, do the work myself or wait. One Codex job at a time, and keep the tasks focused (the test used 3 % of the 5 h window and 1 % of the week).

**Why:** this saves the owner's weekly Claude limit ([[token-budget]]). Codex is good at engine/render code.
**How to apply:** I keep the script, story, look decisions and final QA. Codex gets precise tasks: set/prop drawing, shot files, scripts, bug fixes, and first-pass sheet QA. Give it the film folder and the relevant rules in each prompt, and never show its output to the owner without checking it first ([[detail-and-realism-qa]]).

Result 2026-12-09: the whole "invisible" film (engine upgrade + 9 sets + 249 shots + fixes) cost about 35 % of one 5 h window and about 13 % of the week. The workflow is written in the story-longform SKILL §11.

2026-12-14: Codex 0.177.4 now allows `-m gpt-6.3-astra` (efforts low…ultra, persistent) on the ChatGPT Plus account — owner's choice for the asset library; medium is ~1 % weekly per 5–8 assets, ultra ~3 % per single complex asset.

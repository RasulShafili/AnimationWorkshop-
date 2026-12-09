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
Call pattern: `codex exec -C ~/Desktop/Animations -s workspace-write -o <dir>/report.txt "<task>" > <dir>/codex.log 2>&1` in the background, then read the report and check the contact sheet myself.
First test (longform25/codex_test): 4-s kitchen shot with ifnlib. It came out clean and correct on the first try, using about 73K Codex tokens.

**Why:** this saves the owner's weekly Claude limit ([[token-budget]]). Codex is good at engine/render code.
**How to apply:** I keep the script, story, look decisions and final QA. Codex gets precise tasks: set/prop drawing, shot files, scripts, bug fixes, and first-pass sheet QA. Give it the film folder and the relevant rules in each prompt, and never show its output to the owner without checking it first ([[detail-and-realism-qa]]).

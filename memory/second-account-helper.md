---
name: second-account-helper
description: Owner's extra Claude accounts logged in at ~/.claude-hesab2 and ~/.claude-hesab3 (2026-12-17); use it via `claude -p` as a helper like Codex to save this account's limit
metadata:
  type: reference
---
Owner 2026-12-20: hesab2/hesab3 are ONE-WEEK GUEST accounts — subscription ends with the weekly window, so USE THEM TO THE MAX while they exist (keep both busy with queued jobs: sets, FX, shots, QA, durable tools). Set up 2026-12-17 by the owner: hesab2 and hesab3 (both separate accounts, tested). Spread jobs between them; when one hits its limit use the other. Call: `cd <project> && CLAUDE_CONFIG_DIR=$HOME/.claude-hesab2 claude -p "<task>" < /dev/null`
ALWAYS launch via `tools/helper_claude.sh hesab2|hesab3 task.txt log.txt [flag]` (adds --no-chrome: plain claude -p opened Chrome on localhost:9222 each start — owner complained).
(add `--permission-mode acceptEdits` / allowed tools for edit jobs; run long jobs in background with systemd-inhibit).
It has no access to this memory — put the needed rules in the prompt (project skills + NOTES.md it can read itself).
**How to apply:** delegate heavy work (code fixes, renders, bulk frame QA) there or to Codex; keep story + final QA here.
Related: [[codex-helper]], [[token-budget]], [[verify-background-jobs]].
Stopping helpers: killing `claude -p` leaves its children running (2026-12-17: an orphaned filmkit render kept 4 workers / 3 GB RAM
after the owner said stop). Also kill `filmkit|render_hd|motionqa|ffmpeg` processes, then check `free -h`.
Helper hang 2026-12-17: helper looped `until ! pgrep -f "filmkit heavyhouse render"` — pgrep matched its own bash → stuck 40 min.
Check helper transcript mtime (~/.claude-hesabN/projects/*/*.jsonl); if stale, inspect `pstree -p <claude pid>` and kill the stuck child.
Job prompts now say: use pgrep -f "[f]ilmkit" or wait on a PID/done file.
2026-12-18: Chrome tabs "threejs-devtools-mcp" kept opening per helper start (project .mcp.json MCP) → removed it from
Animations/.mcp.json, helpers now run with --strict-mcp-config (no MCPs). Generic relay: tools/relay.sh <job> <name> [first_acc]
(auto-continues across limits; done flag research/.done_<name>); night chain example research/nv_night.sh.


**2026-12-20:** hesab3 lost its OAuth session mid-job. The "Failed to authenticate" error is not caught by relay.sh, which marked the job done. Check job logs for auth errors. The guest accounts are ending; Codex Business seats (tools/cxrelay.sh) take over.

**2026-12-24:** both subscriptions ended (hesab2 and hesab3 answer "plan has ended"). Helpers now = Codex seats only (tools/cxrelay.sh, five seats) until the owner renews.

**2026-12-29:** NEW account hesab4 (Pro, separate account) logged in by the owner at ~/.claude-hesab4, tested through relay.sh; terminal: `claude-hesab4`, new login: `hesab4-giris`. relay.sh uses only hesab4 now and marks "plan has ended". hesab2 + hesab3 retested: plans still ended.

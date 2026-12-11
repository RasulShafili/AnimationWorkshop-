---
name: verify-background-jobs
description: "After starting any background job (Codex, render), confirm it is really working before reporting \"running\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: fc96ec48-a6a4-41bb-9539-ca1a1de29a83
  modified: 2026-12-10T15:26:46.456Z
---

2026-12-10: a Codex job sat 3.5 h on "Reading additional input from stdin" (no `< /dev/null`) while I told the owner it was running. Owner: "bir də belə səhvlər etmə".
**Why:** the owner was asleep and trusted the status; a whole working window was lost.
**How to apply:** always start codex with `< /dev/null` ([[codex-helper]]); right after launching any background job, check its log/output once (a Monitor until-loop that waits for real progress, e.g. log growing or the first tool call), and only then say "running". If a job should have finished and no notification came, check it — don't just wait.

2026-12-11: an unattended Codex chain lost 4.5 h because the PC suspended while waiting out a usage limit — for any long
unattended chain, start `systemd-inhibit --what=sleep:idle` and `--what=handle-lid-switch` holders for its whole duration.

---
name: helpers-ended-dec24
description: Since 2026-12-24 21:00 all Codex seats are out of credits and hesab2/hesab3 subscriptions ended; work alone, check before planning helper jobs
metadata:
  type: project
---
On 2026-12-24 about 21:00 every Codex seat (1-6 and default) answered "workspace out of credits", and hesab2 + hesab3 answered "plan has ended". The relay then waits silently for hours and the unit still looks "active".
**Why:** two jobs-hours were lost because "active" was taken for "working".
**How to apply:** before starting helper jobs run a short test call; check `research/cxrelay_NAME.log` two minutes after the start. No new subscriptions without the owner. Related: [[second-account-helper]], [[verify-background-jobs]], [[agent-panel]].
**Update 2026-12-25:** Codex seats 1-6 answered again and finished three QA jobs; the default seat ~/.codex is limited until 2026-12-27 13:51. hesab2/hesab3 not retested.

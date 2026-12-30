---
name: agent-choice-by-limits
description: Owner's rule 2026-12-30 - choose the helper agent by job difficulty and its 5-hour + weekly limit; use first the one with much quota left that resets soon
metadata:
  type: feedback
---
Owner, 2026-12-30: agent use should depend on how hard the job is and on that agent's weekly and 5-hour limit; the one with much left and close to its end is used first.
**Why:** quota that is not used before the reset is lost, and a hard job on a nearly empty seat is cut off and costs a second start.
**How to apply:** put `LEVEL: hard|normal|easy` into every job file; `Animations/tools/pick_agent.py` decides (cxjobs.sh and cxrelay.sh use it), `pick_agent.py table` shows the state. On the first night the 5-hour window ran out much faster than the week. Related: [[agent-panel]], [[second-account-helper]], [[codex-helper]].

**2026-12-30, later:** the owner leaves the management of the agents to me: take whatever is easiest, fastest and good in quality, and keep the limit rule in mind. No need to ask which or how many helpers.

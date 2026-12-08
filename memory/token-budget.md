---
name: token-budget
description: "owner's weekly limit runs out; keep sessions small (phase per session, contact sheets, QA images in subagents)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: ae8f0af3-1c04-4517-93b2-2d27aa50d9a9
  modified: 2026-12-05T21:39:46.829Z
---

Owner asked 2026-12-06 to cut token use without losing quality. Measured: video sessions reached 500–620K context,
115–143M cache-read tokens each, 60–146 images left in context. Rules now in Animations/CLAUDE.md "Token budget".

**Why:** every call re-sends the whole context; images and logs stay in it forever.
**How to apply:** one session per phase with state saved in NOTES.md, frames as one contact sheet, bulk frame QA in a
subagent that returns text, tail/grep tool output, short replies. 65 global three.js skills were moved to
~/.claude/skills-off and Animations three.js skills to Animations/skills-off/ (git mv back if a three.js job comes). Related: [[keep-skills-updated]], [[detail-and-realism-qa]].

2026-12-08 (strength QA): owner said again "too many tokens" after 1 QA subagent + 4 fixer subagents × 2 rounds (~1M subagent tokens).
Next time: ONE fixer subagent for all files (not 4), QA only HIGH items in round 2, verify fixes myself on one small sheet, no 3rd round.

2026-12-08 owner: "40% of my WEEKLY limit went in 20 minutes" (strength QA: 1 QA agent + 4 parallel fixers × 2 rounds ≈ 1.3M tokens).
RULE NOW: never launch parallel subagents. At most ONE subagent per phase, and ask the owner before launching it.
Fix small lists myself in the main session (grep the shot, edit, one small sheet). Tell the owner the expected cost before any big step.

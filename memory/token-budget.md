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

---
name: agent-panel
description: GTK4 "Agent Paneli" desktop app (tools/panel/agent_panel.py) shows Codex seats/Claude helpers working + limits + RAM + film flags; Codex seat relay tools/cxrelay.sh
metadata:
  type: reference
---
The owner asked on 2026-12-20 for a PC panel that shows which agents work and their limits. It is in `Animations/tools/panel/agent_panel.py`, opened from the launcher ~/Desktop/agent-panel.desktop or the app menu entry "Agent Paneli", and refreshes every 5 s.
- **Codex seats:** ~/.codex plus ~/.codex-seatN. It shows the 5 h and weekly % from the newest session's rate_limits, and reads the busy/limit files research/.cxbusy_*, cxlimit_*.
- **Claude helpers:** hesab2 and hesab3, from research/limit_*.txt and relay logs.
- **Also shown:** cx*/rel_* scopes with their RAM, Chrome/memguard state, and the current film's .done flags. The film list is hard-coded for loser, so update it for each new film.

The owner has 2 ChatGPT Business workspaces (5 Standard seats each, free for a month from 2026-12-20). `tools/cxrelay.sh <task> <name>` runs a Codex job on any seat that has quota and rotates when a seat hits its limit. The workspace blocks device-code login, so the owner logs in each seat once with `tools/seat_login.sh N`. It uses the browser login and opens it in an incognito Chrome window. Seats 1–6 were logged in on 2026-12-20 (~/.codex is a seventh). Related: [[codex-helper]], [[ram-share-chrome]].

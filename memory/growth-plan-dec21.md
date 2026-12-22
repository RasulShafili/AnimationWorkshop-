---
name: growth-plan-dec21
description: Channel growth plan from the 2026-12-21 agent brainstorm (owner said "do all of it"): 48h cadence, hidden-power lane 2 of 3, opening gate, Kokoro narrator, ledger
metadata:
  type: project
---
Agent brainstorm 2026-12-21 (Claude-hesab3 + Codex 1-6, thread in Animations/research/brainstorm/thread.md). Owner: "hamısı məsləhətdirsə başla, sənə buraxıram".
Decisions:
- Cadence: one film every 48 h at 22:00 Baku (3/week), Shorts stay paused. Replaces 1/day ([[daily-quality-cadence]]).
- Topics: 2 of every 3 films in the "secretly overpowered / underestimated hero" lane (Hidden Strength = only Suggested hit, 19.8K imp); 3rd = big power without secrecy (control). No copying Miko compositions (weights, bracelet, holding a building).
- Opening gate: thumbnail promise on screen by 0:05, premise clear by 0:15 even muted; targets 70 % @0:30, 42 % @2:00.
- Recurring cast: Omar = only one who knows, absurd excuses + growing emergency kit; Rosie has agency (may expose Ben). Standalone titles, no "Part 2". Pin a dilemma question; end screens chain related films.
- Voice: owner heard A/B/C on 2026-12-22 and chose ElevenLabs for everything (Kokoro rejected). Owner is buying a second ElevenLabs Starter on another account → ELEVENLABS_API_KEY_2 in Animations/.env (eleven_tts.py rotates keys by credits left).
- Thumbnail must match the film's look (anime thumbs + anime film).
- Ledger: Animations/research/ledger.csv, main metric = impression-attributed watch min per 1K impressions (target 180).
- Queued 2026-12-21: Codex handover test (research/handover_after.sh, after island) before Claude guests expire 12-23; script backlog job on hesab2 at 02:12 (research/backlog/). Studio "top 10 videos that suggest Hidden" research still TODO (needs Chrome).

Studio data 2026-12-21 23:00 (research/brainstorm/SUGGESTED_HIDDEN.md): Hidden was suggested by hundreds of videos (top source 0.4 %) in one cluster = secret/underestimated power stories (Mafia boss pretending, roommate secretly ninja, "my ability ranked worst", crush hid iron weights), "In This World/Town" 1-hour compilations, French "Et si" channels. 8.5 % views from others' "World's Strongest Courier" playlists. New ideas: first-person title shapes ("My X is ranked the worst… but"), a 1-hour compilation of our films. Owner liked the findings ("əla").

STATE 2026-12-21 23:05 — owner said stop everything (lesson). TOMORROW resume, in order:
1. Island: isC1+isC2 done; restart final job `tools/cxrelay.sh research/job_isD.txt isD` (killed mid-run), then own QA, show owner. Film is for 2026-12-22 evening.
2. Owner picks voice A/B/C in ~/Desktop/ses_testi (not answered yet).
3. Restart script backlog (`tools/relay.sh research/job_backlog.txt backlog hesab2`) and the Codex handover test (research/cx_handover_task.txt) — Claude guests expire 12-23.
4. Then: 1-hour compilation test, ledger fill.

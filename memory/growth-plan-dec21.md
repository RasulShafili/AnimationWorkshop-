---
name: growth-plan-dec21
description: Channel growth plan from the 2026-12-21 agent brainstorm (owner said "do all of it"): 48h cadence, hidden-power lane 2 of 3, opening gate, Kokoro narrator, ledger
metadata:
  type: project
---
Agent brainstorm 2026-12-21 (Claude-hesab3 + Codex 1-6, thread in Animations/research/brainstorm/thread.md). Owner: "hamısı məsləhətdirsə başla, sənə buraxıram".
Decisions:
- Cadence: ONE VIDEO A DAY at 22:00 Baku (owner 2026-12-22: "gündə bir video edirik"; replaces the 48 h plan of 12-21), Shorts stay paused. Rankzero SCHEDULED 2026-12-23 22:00 (youtu.be/O_ipmvlMQGU); lastplace SCHEDULED 2026-12-24 22:00 (youtu.be/7eQARRD7XS8). 25 Dec slot is empty: next script nolook proposed, waits for "nolook başla".
- Topics: 2 of every 3 films in the "secretly overpowered / underestimated hero" lane (Hidden Strength = only Suggested hit, 19.8K imp); 3rd = big power without secrecy (control). No copying Miko compositions (weights, bracelet, holding a building).
- Opening gate: thumbnail promise on screen by 0:05, premise clear by 0:15 even muted; targets 70 % @0:30, 42 % @2:00.
- Recurring cast: Omar = only one who knows, absurd excuses + growing emergency kit; Rosie has agency (may expose Ben). Standalone titles, no "Part 2". Pin a dilemma question; end screens chain related films.
- Voice: owner heard A/B/C on 2026-12-22 and chose ElevenLabs for everything (Kokoro rejected). Owner is buying a second ElevenLabs Starter on another account → ELEVENLABS_API_KEY_2 in Animations/.env (eleven_tts.py rotates keys by credits left).
- Thumbnail must match the film's look (anime thumbs + anime film).
- Ledger: Animations/research/ledger.csv, main metric = impression-attributed watch min per 1K impressions (target 180).
- Queued 2026-12-21: Codex handover test (research/handover_after.sh, after island) before Claude guests expire 12-23; script backlog job on hesab2 at 02:12 (research/backlog/). Studio "top 10 videos that suggest Hidden" research still TODO (needs Chrome).

Studio data 2026-12-21 23:00 (research/brainstorm/SUGGESTED_HIDDEN.md): Hidden was suggested by hundreds of videos (top source 0.4 %) in one cluster = secret/underestimated power stories (Mafia boss pretending, roommate secretly ninja, "my ability ranked worst", crush hid iron weights), "In This World/Town" 1-hour compilations, French "Et si" channels. 8.5 % views from others' "World's Strongest Courier" playlists. New ideas: first-person title shapes ("My X is ranked the worst… but"), a 1-hour compilation of our films. Owner liked the findings ("əla").

STATE 2026-12-22 05:45 (replaces all older STATE lists):
- Island: v2 FINISHED and delivered 2026-12-22 08:15 (8:40, two fix rounds after visual QA), APPROVED by owner 2026-12-22 ("video əladır"), SCHEDULED on YouTube for 2026-12-22 22:00 Baku (youtu.be/DBJVCp0Qr8M, 3-thumb A/B: IQ split, king, day split). Lesson: motion QA 0 hits is not enough, always do visual QA per shot against its line.
- Next film rankzero ("Ranked Zero at a School for Heroes"): owner said on 12-22 "give the helpers the next job": rzK cast (hesab2), rzA sets (hesab3), rzB FX (Codex). Voice NOT made: owner has not signed off the script text yet. All voices ElevenLabs.
- Codex handover test runs (cxrelay handover) -> research/HANDOVER_GAPS.md.
- Helpers now default to Opus 5.6 (HELPER_MODEL in tools/relay.sh + helper_claude.sh).
- Claude holiday promo: 2x usage 12-21 23:00 -> 01-04 04:00 Baku, 5 h + weekly, Pro included, account must be created before 12-21 22:00 Baku (all three are). One limit reset per eligible plan, by hand in Settings > Usage, expires 12-25 11:59 Baku.
- ElevenLabs key 2 is in .env and TTS works; it lacks user_read, so `credits` shows 0 for it. It was pasted in chat; owner advised to rotate it.
- Sculta (3D modeller) tested 2026-12-22; owner decided: NOT needed, do not propose it again. Test files: Animations/sculta_test, ~/Desktop/Sculta_test.
- Rankzero: v1 FINISHED 2026-12-22 11:20 (9:16), package + 3 thumbnails (A rank1 vs rank0, B fire, C school) in YouTube_uzun_videolar/rankzero, awaiting owner review, nothing posted. Known leftover: small grey ladder on the c05 rolling kit vs yellow in c03. Useful tools: rankzero/out/lead/stale3.py (parallel stale check), asm.py (faster assemble), check_master.sh.
- Side project (separate from the films): ~/ticaret-botu = paper-trading crypto bot (fake money only), owner asked 12-22 "to see if income is possible"; backtest 2025-26 averaged -23 %. Continue it in its own chat (`cd ~/ticaret-botu && claude`), judge after 2-3 months.
- Crypto bot: owner 12-22 said leave the coins as they are (4 coins, no 16-coin account); focus on YouTube.

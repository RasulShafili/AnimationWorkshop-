# Solo handover test · 2026-12-22

**Incomplete.** Five locally voiced lines, real timing, nine authored shots and the audio mix exist.
No picture render began. No motion QA, final MP4, contact sheet or visual sign-off yet.
Render wall time and peak RAM are unmeasured. The configured limits are not measurements.

## Problems and decisions in execution order

- AGENTS assumed a Claude lead, named the old channel, prescribed classic heads and recommended copying
  grandma. The memory index names WhatIfVille for long form. The brief selected solo work, island anime
  and a 30-second test, overriding the usual episode length and chapter structure. I used a single
  present-tense incident, a lunar projection and Omar's sneeze as the cover story. I kept speech in bubbles.
  The explicit edit assignment allowed the two doc changes. I skipped CLAUDE's sync/push step under the
  workspace no-push rule. The restricted reading list excluded the separate reel-qc skill and owner registry.
- The user bus socket exists, but the inherited cgroup reports max for both memory limits.
  `systemd-run --user --scope -p MemoryHigh=2.5G -p MemoryMax=3.5G true` failed with
  “Failed to connect to user scope bus via local transport: Operation not permitted”.
  Automatic approval review rejected the escalated probe, the scoped run.sh render --workers 1 --dry-run
  and the complete finish.sh invocation before launch, each with “approval request failed”.
  No host authorization was available. The monitored fallback was not authorized. This remains open.
  Even QA and dry runs can draw frames, so I did not run them outside the scope.
- Initial `ls -d longform25/handover*` found no project, as expected. Created it with
  `longform25/pipeline/newfilm.sh handover_test`. The default four workers exceed the brief.
  Set workers=1 and pass --workers 1 separately to QA. fk all uses qa --changed and inherits the
  independent QA default of two. QA can print errors and exit zero. finish.sh checks the JSON as well.
- No recipe tied Kokoro to filmkit. I chose am_puck for Ben and bm_fable for Omar alongside the requested
  am_fenrir. voice.py groups by speaker, uses numbered outputs without combined-file gaps and converts
  to 16 kHz mono PCM for vo16. ONNX warned it could not persist a telemetry ID and used an in-memory ID.
  Synthesis succeeded. No paid API. First takes at speed 1.03 ran short. I expanded the teacher beats
  and used 0.97. No independent listening test.
- `../pipeline/fk . timeline real` failed with ModuleNotFoundError for faster_whisper. The initial
  .venv path search found no matching module. An older skill paragraph points to tools/whisper-venv.
  Putting its bin directory first for timeline only worked offline. The first real run gave 27.05 s
  and base.en hallucinated an extra “The” after line one. The cached small.en model matched all 85
  words after punctuation normalization. Five WAVs total 25.1520625 s. I chose 0.76 s gaps and a
  1.0479375 s lead. The final gap counts. The result is exactly 30 s. Recompute after any retake.
- Island imports flat dependencies and changes sys.path. I imported island.cast via its package, exposed
  its sibling dependencies and restored the new film first to avoid loading someone else's shots.
  Disabled bytecode writes. Confirmed classroom marks, heights and rig names through imports.
  BEN and IS_OMAR have different naming conventions. No other film was edited.
- I placed a wheeled cart in the aisle, chose camera centers and bubble sides from world coordinates,
  and tightened dialogue framing to avoid adjacent heads. The repair runs 11.53 to 14.53 s across
  the close-up and relight cut. The intended hand target tracks the plug. Actual IK contact, arm
  occlusion, pin legibility, teacher turn, tissue and paper placement, bubble fit and head crops still
  need inspection. check.py substitutes a mock for the drawing context and rig. It cannot validate pixels.
- The scaffold SFX directory did not correspond to this new film's assets. I reused the island sound bank
  with room tone plus pop, boltsnap, catch, chime, paper and bell. I chose cue fractions and gains
  from the locked cuts. Filmkit excludes score in the first and last minute, so this test uses no music.
  Audio measured 30.000 s, 48 kHz stereo, −14.2 LUFS integrated and −1.6 dB true peak via ffprobe and
  ffmpeg ebur128. Encoded loudness remains unknown.

## Reproduction and outstanding checks

From the root, after scaffolding and authoring, the successful production commands were equivalent to

```bash
cd longform25/handover_test
export PYTHONDONTWRITEBYTECODE=1 HF_HUB_OFFLINE=1
python3 voice.py
PATH=../../tools/whisper-venv/bin:$PATH ../pipeline/fk . timeline real --model small.en
../pipeline/fk . audio
PYTHONPATH=../pipeline python3 check.py
ffprobe -v error -show_entries stream=duration,sample_rate,channels out/audio.wav
ffmpeg -hide_banner -i out/audio.wav -af ebur128=peak=true -f null - 2>&1 | tail -12
for f in run.sh finish.sh qc.sh; do bash -n "$f"; done
```

All 900 pose inputs, line tokens, dialogue envelopes, intended plug targets, audio length and six cues
passed the local checks. Shell syntax passed. The pending command from the root is
`bash longform25/handover_test/finish.sh` with authorized user bus access. The wrapper checks limits
in bytes, records elapsed time and process RSS, then prints cgroup memory.peak in bytes. Report the
render scope separately. Inspect every frame hit, review the 14 selected 640 px tiles and QC log,
fix and rerun before delivery. These scripts have only been syntax checked.

## Doc edits

- AGENTS.md now assigns solo ownership when requested, distinguishes classic and anime heads, updates
  the channel and shared engine, and clarifies assigned doc edits and restricted checklist access.
- .claude/skills/cartoon-longform/SKILL.md now includes a solo runbook covering import order, Kokoro
  indexing, Whisper PATH, exact duration math, shot splitting, SFX routing, worker flags, scope
  preflight, memory measurement, QA JSON checks and encoded visual/audio review.

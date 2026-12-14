---
name: quality-program
description: Owner 2026-12-13 — quality over everything: build a 200-item approved asset library, AI-generated backgrounds (Codex image_generation), dialogue-heavy scripts; no paid voice
metadata:
  type: feedback
---
After the luck film the owner said we never reach IFNation in picture, script or sound; visible errors (fake truck, shadows
under cars, goal missing a post) make viewers leave in 5 s; "Claude starts from scratch every time". Decision: do ALL of
(A) a permanent asset library — up to 200 props/vehicles/sets, each approved once at large size, films only compose from it;
(B) backgrounds made with an image model (Codex CLI has `image_generation` enabled; no Gemini API key yet — owner can provide);
(C) scripts with much more character dialogue, less narration; (D) my QA at FULL size for the first 60 s + every wide, watch with
sound before delivery. NO paid voice (no money) — improve free TTS instead. No time limit; owner will just look at the assets.
**Why:** quality is the only thing that matters to him; time and my effort are not the constraint.
**How to apply:** never show sheet-size-only QA again; build/extend the library instead of drawing props per film. Related:
[[detail-and-realism-qa]], [[token-budget]] (still: one Codex job at a time), [[codex-helper]].
State 2026-12-14: luck film done; next = vehicles batch (assetlib/SPEC.md), then image-gen background test. Steps in longform25/luck/NOTES.md "NEXT SESSION".

2026-12-14: Codex gpt-6.3-astra (ultra) now works; FIRST APPROVED ASSET = box truck v1 (assetlib/vehicles/box_truck.py, registry assetlib/APPROVED.md). Owner: "mükəmməldir". Astra-ultra quality = the bar for the library; use `high` when weekly Codex limit is tight.
2026-12-14: ~80 library assets built overnight+morning by Codex astra medium via assetlib/driver.sh (jobs/*.txt queue), each sheet QA'd by subagents + fix jobs; gallery assetlib/gallery.html; interact.py = cast↔asset helpers (seated pose still being fixed). Lesson: always render the same cast member standing next to a seated one — seated legs/torso errors are invisible otherwise.

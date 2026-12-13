---
name: thumbnail-prompt-only
description: For long-video thumbnails the owner wants only a Gemini PROMPT from me — don't render thumbnail images in the engine
metadata:
  type: feedback
---
Owner 2026-12-06 (shift): "sən mənə prompt ver, şəkil hazırlama, sadəcə prompt". He makes the thumbnail himself in Gemini.
**Why:** engine thumbnails weren't clickbait enough; Gemini gives the crowded glossy look he wants.
**How to apply:** follow the Animations skill `thumbnail-style` (prompt template + outlier scan). At packaging time write one strong clickbait Gemini prompt (show the hero's powers, crowded chaos, huge face, red arrows/circles, big 2–3-word text, bubble) — see [[thumbnail-ifology-rules]], [[thumbnail-matches-title]]. Skip thumb.py renders unless asked.

**2026-12-13 update:** owner said the AI (Gemini/ChatGPT) thumbnails look "a bit AI slop"; wants the flat-2D neon reference look
(thick outlines, cel shading, hero chest-up with pink rim glow, big quote white + yellow word) but in OUR style. Test: engine-drawn
thumbnails via Codex (longform25/backpack/thumb.py, codex_thumb.txt + codex_thumb2.txt), REJECTED same day: "zibil kimi və mənasız" — flat, empty, no stakes. Don't draw thumbnails in the engine again;
back to image-model prompts, but in the flat-2D illustration look of the owner's reference (not glossy 3D) with a clear stakes moment.

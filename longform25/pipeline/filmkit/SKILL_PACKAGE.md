<!-- To append to the filmkit section of .claude/skills/cartoon-longform/SKILL.md (helper had no .claude write access). -->

- **Package** (`$FK $F package [--dest DIR] [--force] [--no-copy] [--chapters] [--cfg F]`, code `filmkit/package.py`):
  writes `~/Desktop/YouTube_uzun_videolar/<film>/` title.txt, description.txt (hook + "Would you…? Tell us in the
  comments." + `#WhatIf #AnimatedStory #<Topic>` + "Is any of this real?" facts; NO chapters unless `--chapters`, owner
  rule 2026-12-12), tags.txt (… except ben, animated story, cartoon story, whatifville; ≤ 500 chars), short_text.txt
  ("In this town, everybody …. Except Ben." + 4 hashtags), gemini_thumb_prompt.txt (neon-night STYLE BLOCK + Hero/Girl +
  A/B/C variants), chapters.txt (from out/global.json, kept for reference), and copies out/final.mp4 as "<title>.mp4",
  out/SHORT*.mp4 and final_sheet.jpg (out/final_sheet.jpg, else a 4-column ffmpeg sheet every 15 s).
  Creative copy comes from a `[package]` table in film.toml (or `<film>/package.toml`, or `--cfg`): hook, question,
  topic, town, tags, facts, hero_look, girl_look, mood, `[[package.thumb]]` {label, top, yellow, where, scene,
  bubble_from, bubble}. Template = `filmkit/examples/hidden_package.toml` (reproduces the published hidden package).
  Missing fields are DRAFTED from the film (hook ← short/lines.py pitch, town/hero ← "In this town…/Except X.", looks ←
  lines.py "Cast:", thumb scenes ← chapter comments HOOK / middle / CLIMAX) and listed as `DRAFT` — rewrite those,
  especially thumbnail top text (≤ 4 words that ANSWER the title) and facts. Checks: title ≤ 60, ≤ 5 hashtags,
  non-Latin characters. Existing package files are never overwritten without `--force`.

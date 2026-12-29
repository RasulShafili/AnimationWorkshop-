## Sound verdict

**Keep our audio engine.** WhatIfVille already has better controls for clear dialogue and quiet backgrounds. TOI’s biggest advantage is checking whether the opening sounds too busy.

### Where ours is better

- **Dialogue clarity.** We lower background audio by 7 dB during speech and reduce sound effects separately. TOI lowers music by about 4 dB and applies special ducking to its whisper effect.  
  `filmkit/audio.py:177–199` · `scripts/mix.py:134–136,176–179`
- **Emotional range.** Our specification puts background sound 12–19 dB below speech, depending on the scene. TOI uses a fixed 20% music target. Keep our quieter tense scenes.  
  `story-longform/SKILL.md:136–138` · `references/sound.md:33–34`
- **Mastering.** We use two-pass loudness normalization and check the finished video. TOI also checks loudness and has a slightly stricter final peak limit. No major upgrade needed.  
  `filmkit/audio.py:202–217` · `filmkit/master.py:102–105` · `scripts/merge.py:19–28`

### Where TOI is better

- **Opening discipline.** TOI warns above five sound moments in the first 20 seconds and recommends two to four. Our mixer reports levels and saves cues but lacks that opening warning.  
  `scripts/mix.py:184–192` · `filmkit/audio.py:194–201`
- **Deliberate silence.** TOI explicitly removes music and ambience before important hits. Our master flags silence lasting 0.8 seconds.  
  `references/sound.md:17–19` · `filmkit/master.py:17,105`
- **Voice pacing.** TOI shortens internal pauses to 0.22 seconds. We trim recording edges. Automatic trimming could damage Ben’s emotional pauses.  
  `../voice-cleanup/SKILL.md:8–17` · `filmkit/voice.py:30–35`

I reviewed text only using `find`, `rg`, `grep`, `sed` and `nl`. Nothing edited or executed from the reference. I did not listen to finished mixes. Sound may affect early retention, but this evidence cannot explain the drop or low CTR.

### Three most useful changes

1. **Small — Opening sound check.** Warn above five effect moments in 20 seconds. Aim for two to four meaningful sounds.
2. **Small — Use brief silence.** Remove beds for 0.3–0.6 seconds before the opening surprise. Resume quietly. No pouring sounds or loud music.
3. **Medium — Voice pacing check.** Flag unusually long pauses in the first 30 seconds for human review. Preserve intentional dramatic pauses.
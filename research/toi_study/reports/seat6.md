# TOI skill security audit

**Overall verdict — unsafe to install directly.** Useful as a reference. I found no clear evidence of malware, credential theft, hidden prompts, deliberate obfuscation or data uploads.

I scanned all 47 requested files as text. Nothing from the package was executed or edited. Dependencies and binary assets remain unverified.

### Verdict by folder

Paths below are relative to `refs_watch/toi_skill/`.

| Folder | Verdict | Evidence |
|---|---|---|
| Root | **Unsafe** | `run.sh:10` launches six Codex sessions using local accounts and writes reports. |
| `reports/` | Safe | Six empty Markdown files at inspection. |
| `toi-style/` | Safe with conditions | `package.json:1` permits dependency updates. No lockfile found. |
| `toi-style/scripts/` | **Unsafe** | `setup.sh:4-9` installs packages, bypasses Python system protections and extracts unchecked GitHub downloads. |
| `toi-style/engine/` | Safe with conditions | `render.js:3,10` executes project JavaScript and defaults to all CPU cores. |
| `toi-style/library/` | Safe | Local drawing modules only. `world1.js:2-3`. |
| `toi-style/projects/` and all three subfolders | Safe with conditions | Executable stories. Review before loading. `example_mind_reader/story.js:2-4`. |
| `toi-style/assets/` and `sfx/` | Safe with conditions | Verify sound rights. `sfx/README.md:2`. |
| `toi-style/references/` | Safe with conditions | `animation-camera.md:39` recommends deleting renders. |
| `make-toi-thumbnail/`, `agents/`, `assets/` | Safe with conditions | Implicit activation enabled. `agents/openai.yaml:13`. |
| `voice-cleanup/` | Safe with conditions | FFmpeg overwrites output files. `SKILL.md:68`. |

**Injection risk:** `scripts/qc.py:8` inserts a project path directly into executable JavaScript. No obvious shell injection found. `scripts/merge.py:29,38` deletes temporary audio and replaces final output.

**Copyright:** Sounds claim CC0, but original licences need verification. No project-wide licence found. `toi-style/SKILL.md:10` assumes character ownership without proof. Keep Ben.

**Ours is already better** for opening decisions because our rule uses ten actual retention curves (`story-longform/SKILL.md:225-229`). Nothing here proves better CTR.

### Three most useful changes

1. **Small** — Keep TOI outside active skill folders. Borrow ideas manually.
2. **Small** — Test TOI’s first-frame contradiction with Ben (`SKILL.md:61`).
3. **Medium** — Build a verified sound library recording source, licence and attribution for every clip.
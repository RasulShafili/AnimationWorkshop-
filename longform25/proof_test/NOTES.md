# proof_test: NOTES

filmkit + lib_anime. Guide: "From script to upload, alone" in .claude/skills/cartoon-longform/SKILL.md.
Cast/moves: lib_anime/README_CAST.md. Sets: sets_lib.py. Effects/objects: README_FX.md. Sounds: sfx_library/_shared/README.md.

## Commands (from the repo root)
    FK=longform25/pipeline/fk; F=longform25/proof_test
    $FK $F timeline fake && $FK $F render --fake-ok && $FK $F sheet     # draft before the voices; look at out/sheets
    $FK $F voice ; $FK $F voice --go ; $FK $F timeline real            # plan, make (free), align
    $FK $F finish                                                      # stale, render, qa, sound, video, checks

## Facts / design choices
- 14 shots, 10 lines, 108 words. Evening park (crowd, healed shin), day park (wheelchair, soup pot), hospital at night (seated dialogue).
- PIKE and RUNNER are library extras named in cast.py; PIKE speaks with bm_george.

## Bugs found
See research/durable/proof.md. Still open: PIKE's sideburn looks like a strap; the hospital night is bright.

## What this is
PROOF of the shared library (2026-12-22): 38 s from the opening of `healer`, 14 shots, only lib_anime + filmkit + shared sounds, Kokoro voices.
Not for publishing. Use it as the example for a new film. Report: research/durable/proof_REPORT.md, log of the fixes: research/durable/proof.md.

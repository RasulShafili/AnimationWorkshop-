# @NAME@: NOTES

filmkit + lib_anime. Guide: "From script to upload, alone" in .claude/skills/cartoon-longform/SKILL.md.
Cast/moves: lib_anime/README_CAST.md. Sets: sets_lib.py. Effects/objects: README_FX.md. Sounds: sfx_library/_shared/README.md.

## Commands (from the repo root)
    FK=longform25/pipeline/fk; F=longform25/@NAME@
    $FK $F timeline fake && $FK $F render --fake-ok && $FK $F sheet     # draft before the voices; look at out/sheets
    $FK $F voice ; $FK $F voice --go ; $FK $F timeline real            # plan, make (free), align
    $FK $F finish                                                      # stale, render, qa, sound, video, checks

## Facts / design choices

## Bugs found

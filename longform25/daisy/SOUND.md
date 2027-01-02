# Daisy sound and picture contacts

Run from the workspace root.

    cd longform25/daisy
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    ulimit -v 1500000; python3 audio_cfg.py 0 9999

Use `python3 audio_cfg.py contacts` for every onset in seconds from the line's first word and from film start. Omit arguments for counts and snap alignment assertions. Two numeric arguments select a range. The check uses 45-second blocks and writes no media.

## Picture handoff

These are planned contacts on the real VO timeline. Match the action to the onset. Verify against finished frames before mastering.

| Line | Offset | Film seconds | Action |
|---|---:|---:|---|
| c01_n5 | 1.660 | 34.761 | Case foot on desk |
| c05_n7 | 2.620 | 472.611 | Wood bends only |
| c06_p3 | 2.340 | 539.791 | Plum breaks pencil between sentences |
| c07_n12 | 1.730 | 707.081 | Ball meets masonry, bricks follow 80 ms later |
| c07_c5 | 1.750 | 782.676 | Chain strains after Stop |
| c07_n25 | 5.590 | 872.325 | Last bricks |
| c07_n25 | 5.760 | 872.495 | Clock bell |
| c07_n27 | 6.690 | 892.707 | Halves meet |
| c08_n8 | 3.150 | 974.854 | Ben alone |
| c08_n9 | 3.828 | 979.482–980.694 | 29 classmates, after narration |

The solo and rain occupy separate gaps. Leave the intervening narration bare. Each break combines a shortened crack, bamboo and wood rattle. The rain varies pitch, pan and spacing with a fixed seed. No breath sample. The pause gives the solo space.

## Mix

Filmkit loads audio_cfg and applies design once at Mix.write. Leave film.toml score empty. SCORE and notes() play an original A4 to F♯5 question over quiet piano. The D5 answer first sounds between the repeated Please and Stop, then at the join. Both c08 phrases are complete. The last minute stays unscored.

CONTACTS uses chapter_line and sound:offset or sound:word+offset. The first word is the default anchor. Whole-line holds and room cuts preserve VO. The chain dies before c07_n19 and both backing buses stay empty through its first 1.05 seconds. Indoor air drops for Crow. No continuous crowd. The pot uses muffled bubble pops. No scissors action appears in this storyboard.

The full numeric pass measured active voice, bed and foley at −22.5, −48.1 and −48.1 dBFS. The checker rejects overlapping aligned words on pencil snaps, VO above −50 dBFS RMS during critical effects and nonzero backing in holds. Rerun after any alignment change. Filmkit targets −14 LUFS during mastering. Check the finished master separately.

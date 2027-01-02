# Enemy King sound

From the workspace root, run the in-memory check with no playback or media output.

    cd longform25/enemyking
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 FK_WORKERS=2
    ulimit -v 1500000; python3 audio_cfg.py 0 9999

Replace the range with `contacts` to list every foley onset as a line offset and film time. Omit arguments for counts. The range check works in 45-second blocks. Filmkit imports audio_cfg and applies the design once at Mix.write. Leave film.toml score empty. No separate music or effects files need to be rendered.

## Direction

B4 falls to G4 and reaches C5 on the third pull. The ordinary two-pull attempt in c02_n7 leaves C5 out. In c01_n3 and c08_b1 the short cloth and note pairs are the only music at the edges of the film. Mum ties the boot in c07_n26 over a separate piano phrase. The drop of the iron crown clears both backing tracks through the verdict. All other holds preserve the final voice recordings and mute the backing from last word end to next word start.

The source is the shared effects library plus the repository's room and piano synthesis. The low outdoor layer is bed_stream with a higher cutoff in the storm. No crowd track. CONTACTS entries use offsets from the first aligned word or a named word with +delay. The final words.json must agree with the real global.json. The synthetic piano phrases are original to this film.

## Contact handoff

Offsets in seconds from the line's first word. These are sound onsets. The small percussive peaks follow by roughly one frame.

| Line | Offset | Contact |
|---|---|---|
| c01_n2 | 3.94 | Helmet settles over eyes |
| c01_n3 | 7.42, 7.98, 8.65 | Clover pulls |
| c01_n5 | 10.07 | Crown on board in rule insert |
| c02_n2 | 14.21 | Last helmet |
| c02_n3 | 1.96 | Water |
| c02_n6 | 0.77, 1.69, 2.62 | Plates |
| c03_n3 | 2.35 | King in shallows |
| c03_n6 | 7.38, 8.25, 9.03 | Trips over statue |
| c04_n5 | 4.48 | Rufus plants foot |
| c05_n4 | 0.21, 0.97, 2.18 | Matching knots |
| c06_k2 | 0.12, 1.84, 3.33 | Clover pulls |
| c07_n4 | 4.28, 5.63, 6.05, 6.46, 6.88, 7.71, 8.13, 8.54 | First fracture and travelling breaks with space for the standing post |
| c07_n8 | 5.91, 6.26 | Plank gives, leg enters water |
| c07_n10 | 6.19, 6.28, 8.68 | Crown hits, rolls, plops |
| c07_n15 | 1.86, 3.00, 4.07 | Loop in hand |
| c07_n16 | 2.10, 6.07, 6.25 | Splash, cloth, creak |
| c07_n18 | 5.08 | Bertram's crown |
| c07_n23 | 3.26, 4.96, 6.22, 7.08, 7.90, 9.18 | Mud spray follows the shot's word triggers |
| c08_b1 | 0.12, 1.58, 2.71 | Clover pulls |

## QA

Measured on the 945.673 s real alignment with final vo16 and filmkit ducking. Active voice −22.6, bed −48.0 and foley −48.0 dBFS. 332 foley events, 99 notes. The check rejects any cue starting within a hold, any backing sample there, or a full hold lacking more than 150 ms of contiguous digital silence across all three tracks.

Compared selected contacts against available c01, c04, c05 and c07 shot code and registry timings. Chapters 2, 3, 6 and 8 use planned storyboard contacts. Check the final rendered picture and mastered levels separately. No listening pass.

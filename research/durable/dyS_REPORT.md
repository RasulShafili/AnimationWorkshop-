Daisy audio handoff

Ready in longform25/daisy/audio_cfg.py and SOUND.md. Progress in research/durable/dyS.md.
Existing film.toml score stays empty to avoid duplicate scoring. Voices untouched.
Run from workspace root.

    cd longform25/daisy
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    ulimit -v 1500000; python3 audio_cfg.py 0 9999

Also ran python3 audio_cfg.py and python3 audio_cfg.py contacts.
Checked filmkit audio.data loading, word slices, real VO tails and 45-second in-memory mixes.
986.184 s, 148 VO files, 320 events, 64 note attacks, 13 holds with zero backing.
Active RMS dBFS voice −22.5, bed −48.1, foley −48.1. No close-line warnings.
All 31 snaps clear aligned speech. Critical sample checks passed after moving impacts past VO tails.
Plum 539.791. Ball 707.081. Chain 782.676. Bell 872.495. Halves 892.707.
Ben 974.854 before n9. Class 979.482–980.694 after n9. Breath is a pause.
The score resolves on Crow's repeated Please, the join and both c08 phrases.
No scissors action found in the script or board, so no separate snip.
Final shot contacts unavailable. Match picture to SOUND.md and recheck sync.
No listening, picture QA, rendered audio or measured master LUFS. Filmkit target remains −14.

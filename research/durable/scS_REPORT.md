# scS handoff to Claude
Ready in longform25/scared/audio_cfg.py and SOUND.md. Progress in research/durable/scS.md.
Kept film.toml unchanged. Its existing empty score is correct for the word-timed Python score.

    cd longform25/scared
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    ulimit -v 1500000; python3 audio_cfg.py 0 9999

Ran python3 audio_cfg.py for counts, short range previews and full numeric preview in 45 s blocks.
Ran inline Python checks of library transients, word anchors, filmkit module hook, holds and stereo energy.
Real alignment 926.676 s, 309 foley events including hill layers, 164 note attacks.
Active RMS dBFS after ducking measured −22.5 voice, −48.1 bed, −48.3 foley.
All ten intentional holds zero both backing buses. No full-line proximity warnings.
Right reply has three hits with 11.5 times more energy on the right.
SOUND.md lists exact door and reply anchors for picture sync.
Final question uses knocked / door / three. Final VO ends 0.50 s before timeline end.
No changes to voices, picture, timeline or shared engine. No downloads.
Unverified by ear and against rendered picture. No master written, so final −14 LUFS and true peak remain unmeasured.
Lead should expect deliberate long gaps in the master silence check.

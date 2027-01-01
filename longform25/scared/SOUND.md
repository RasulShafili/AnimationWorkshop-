# Whitepan sound

    cd longform25/scared
    export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    ulimit -v 1500000; python3 audio_cfg.py 0 9999

This checks the real VO mix in 45-second blocks without writing audio. Omit both numbers for counts, or use 785 830 for the hill. Rerun after realignment. Filmkit loads audio_cfg through its audio module and applies design once at Mix.write. Keep film.toml score empty to avoid a second score. The shared master targets −14 LUFS.

CONTACTS uses shortened line IDs and word:sound pairs. A trailing digit selects a repeated word, as in run2:feet. FX sets library category, speed percent, cutoff Hz, length in seconds and gain. The library door recording contains multiple hits. Only the first .255 seconds at 79% speed survive. The last 75 ms taper away.

| Door | Spoken anchors | Seconds in current alignment |
|---|---|---|
| c01_n2 | knock / Three / times | 8.860 / 9.800 / 10.080 |
| c03_n12 | same | 239.104 / 239.964 / 240.244 |
| c07_n6 | same | 669.873 / 670.833 / 671.133 |
| c08_n7 | same | 899.042 / 899.982 / 900.262 |
| c08_n10 | knocked / door / three | 921.776 / 922.536 / 922.936 |

SCORE starts a D major piano and music-box phrase at each listed word. Its three upper notes follow the opening knock spacing. First and last minutes stay unscored. ROOMS carries indoor air, soft street wind and an 88 Hz motor with two harmonics. No crowd loop. House 12 exhales from noise to chimney. The salt uses filtered low rumble. The pump cuts on stops at 611.973 and briefly returns on starts.

Milo strikes metal on knocks / Three / times. Six objects enter on the six names, then share seven pulses between Nine and knocking. The right reply uses sound / Three / Three at 818.925, 820.265 and 821.725. The wind bus is muted there even if the cue log lists a loop.

holds() zeros both backing buses. VO stays intact. Expect intentional quiet after c01_n2, c02_n8, c03_n12, c04_n4, the snip before c05_b4, c06_n13 stops, c07_n14, c07_n17, before c07_m2 and after the final three hits. Compare master silence warnings with the printed windows. The last alignment leaves 0.50 seconds after the last spoken word.

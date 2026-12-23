# Sayno picture review, c03 and c04
Files edited in longform25/sayno are shots_c03.py and shots_c04.py.
Review log, defect list and handoff are research/durable/snqB{,_findings,_REPORT}.md.
No shared library, script, timing, voice or other chapter edits.

## Recheck from workspace root
```sh
export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 1500000
longform25/pipeline/fk longform25/sayno qa --stride 1 --shots c03_n1_02 c03_n4_01 c04_n2_02
```

## Findings and verification
Times are shot seconds. Four samples include first, thirds and last. Strips are eight consecutive frames.
| # | Result | Picture checks and remaining limits |
|---|---|---|
| 1 | Fixed | c03_n1_02 four + strip 1.23. Pike carries seven boxes before gym. The bus briefly masks him. |
| 2 | Fixed | c03_n4_01 four + strip .43. Ben taps the lid twice. |
| 3 | Fixed | c03_n5_01 four + strip .90. Wider staggered claps and cheers. Shirts 1–11, some hidden by teammates. |
| 4 | Fixed | c03_n9_01 four + strip 1.12. Passing van hides a comic jump cut. |
| 5 | Fixed | c04_n2_02 four + .72, 1.00, 1.33 strips and 1.20 enlarged. Question, TOK, salute, both grip keys at cut. |
| 6 | Fixed | c04_n2_01 four + 1.28 strip. Lapels open faster. Eye direction still subtle. |
| 7 | Fixed | c04_n2_02 four + 2.35 strip. Bakery recedes at edges. Short drive after officer. |
| 8 | Fixed | c04_n7_02 four + 1.74 strip and 1.88 enlarged. Brief coast after push, cushion behind chin. |
| 9 | Fixed | c04_n8_01 four + .42 strip. Shorter dip keeps both hands on cover below title. |
| 10 | Fixed | c04_n8_03 four + .95 strip to n9 first. Bin, book angle and exposed corner match. |
| 11 | Fixed | c04_n9_01 four + 2.13 strip through last frame. Camera follows sleeve, face stays hidden. |
| 12 | Fixed | c03_b2_01 and p1_01 four + salute strip 1.14. Rebuilt after accidental replacement. Poses differ from originals. |

## Checks and limits
Inspected four rendered frames for each of 54 shots with lines, first/last cuts including c02 and c05,
selected enlarged stills and adjacent strips of fast action. Used temporary PIL sheets and nlqA_tools/preview.py.
Ran fk . render --no-overview --shots with full IDs for 12 changed shots only. FK_WORKERS=1.
All 12 passed explicit stride 1 checks. New POP waiver on c04_engine covers the intentional internal cut
from officer to Omar at 1.33 s. The cut preserves shot IDs and word timing. Existing waivers retained.
Shared pending run also flagged c07_b1_01, c08_n1_02 and c08_n2_03. Those are outside scope and may since have changed.
MAY, team numbers and entries 408–412 already correct. Retained the baker’s tired eyelids.
Still-frame review only. No audio, assembly, package or continuous playback.
Final fk . stale --shots c03 c04 found 0 stale and 0 missing. Final fk . qa --stride 1 --shots
ran all 54 IDs in eight batches with zero unwaived hits, including the chapter boundary.

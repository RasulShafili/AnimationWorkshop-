Reviewed all eight chapter sheets, 246 shots, two pictures per shot, against the spoken lines and waiver notes.
Ranked findings in research/night_dec30/rev_weakest.md. Start with the broken continuity of the rescue cable.
Sheets are research/night_dec30/rev_weakest_c01.jpg through rev_weakest_c08.jpg, 1600 px wide.
Used python3 -B with filmkit core.registry() for frame starts and wordsheet.py for chapter pairs.
Used ffmpeg for resizing and eight-frame strips of suspect shots. Inspected sheets and strips visually.
Example from workspace root to check the bare cable end
ulimit -v 1500000
head -5 research/night_dec30/rev_weakest.md
ffmpeg -v error -threads 1 -start_number 14952 -i longform25/weakest/out/frames/%05d.jpg -vf "select='not(mod(n,10))',scale=390:-1,tile=4x2" -frames:v 1 -threads 1 /tmp/weakest_release_check.jpg
Sampling can miss brief defects. Perspective and implied time between cuts may explain the two tentative findings.
No audio, continuous playback, automated rig QA, build, render or film edits. Strips are temporary under /tmp.

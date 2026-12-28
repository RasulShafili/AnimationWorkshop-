grfH | Gull Rock c12 | render complete
Changed longform25/gullrock/shots_c12.py and added an optional guard cap offset in gr_people.py.
Progress and decisions in research/durable/grfH.md.
From the workspace root
    ulimit -v 1500000
    export FK_WORKERS=1
    longform25/pipeline/fk longform25/gullrock sheet --shots c12 -n 3

Reused shots_c08.memory, the chapter cast, marked places and recorded words.
Omar's rain jacket, Arthur boarding and waving to Elsie, dry Holt, arriving rows,
Finch's run and Tina's step, sunrise, handoff, guard reactions and 000 are in place.
Viewed all draft rows, seven adjacent frames for 20 motion shots and correction stills.
Ran serial /tmp/grfH.py and /tmp/grfHcheck.py, fk qa --shots c12 --stride 1 --workers 1.
Final QA 63 shots, 5973 samples including boundary checks, 0 hits with documented exceptions.
These include offscreen plate coordinates, miniature ferry, passing faces, edges and bent elbows.
Checked free -m (4042 MB available), ran fk render --shots c12 --workers 1.

Limits for the lead
- The rear rows are simplified. The close-up crowd uses a still softened layer.
- The hill and ferry use compressed perspective. Elsie and the rail grip read small.
- Sunday stays frontal. Kevin appears with Tina in the yard. The tuba cap snag is still absent.
- No audio review, movie playback, assembly, packaging, upload or changes to another chapter.

Recovery after interruption
- Compared frame timestamps with shots_c12.py. Kept 35 complete shots.
- Ran fk render --shots <28 IDs> --workers 1 --no-overview for 1921 frames.
- python3 /tmp/grfh_review.py checked all 5971 JPEG headers and timestamps.
- Viewed two rendered samples per shot. Holding added blue lids before n19.
- Switched earlier expressions to worried. Includes Tina at opening and Ben at count.
- fk qa --shots <IDs> --stride 1 --workers 1 passed 9 + 1 shots, zero hits.
- Rendered those 10 shots again (973 frames), checked times and viewed 30 samples
  with python3 /tmp/grfh_final.py. Holt now dry until n19.
- Full chapter QA was before the expression pass. Only changed shots retested.
- A pale disc remains visible in the dawn sky before the warm light at seven.

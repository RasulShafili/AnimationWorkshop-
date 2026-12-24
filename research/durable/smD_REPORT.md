Strongmom c07 | helper smD
51 storyboard shots 140–190 in longform25/strongmom/shots_c07.py
No shared kit edits. Decisions in research/durable/smD.md.
Use from the workspace root
export FK_WORKERS=2; ulimit -v 1500000
longform25/pipeline/fk longform25/strongmom qa --shots c07 --stride 1 --workers 1
longform25/pipeline/fk longform25/strongmom sheet --shots c07

QA and review
- Initial fk qa --shots c07 --stride 1 found 388 hits. Fixed staging and retested by shot group.
- All 51 shot IDs passed at stride 1 across those groups with documented WAIVE entries.
- Cache misses record background rigs in surface coordinates. Exceptions cover the phone banks,
  clipped diners, interior floor, airborne sprint frame, intentional ticket crops, tiny paper and holds.
- Checked four preview frames per shot alongside words and seven adjacent frames for 30 motion beats.
- Rechecked the changed stone, finger approach, bubble and ticket. M2 and B3 use word-driven custom bubbles.
- E7 uses the live tower lean. The tip can leave the picture on tight crops.

Lead review priorities
- 144/161 use the kit tower. Its sideways fall is stylized. The wide catch is small.
- 152–153 crew cross the front and cut outside. Saw geometry is simplified.
- 166–168 use Ben's sleeve and fingertip with Mom's face in close-up.
- 170/186 show representative first and last evacuees. Neither wears the planned hat or apron.
- 181 is a cuff insert. 183 uses facial acting without a whale banner.
- No playback with audio, assembly, package or upload. Cross-chapter changes by other helpers need final film QA.

Render verification
- free -m showed 3896 MB available. fk render --shots c07 --workers 2 finished all 3988 frames.
- Personally inspected all nine pages from fk sheet --shots c07, four rendered frames per shot.
- fk stale --shots c07 --workers 1 checked all 51 shots. Zero stale or missing at check time.
- Final fk qa --shots c07 --stride 1 --workers 1 exited 0. 3990 records including two adjacent cut samples, zero hits with documented waivers.

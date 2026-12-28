Gull Rock • grfC • chapters 1–3
Edited longform25/gullrock/shots_c01.py, shots_c02.py, shots_c03.py.
Progress and decisions in research/durable/grfC.md. No shared engine changes.
109 shots, 7,415 unique rendered frames in longform25/gullrock/out/frames.
Chapter 1 opens on the bending bars inside. Reverse view uses a local rear pose,
a raised knee and a side pocket for the jam. I omitted the optional clock.
Covered the cell door behind his head. Enlarged the jam in the strength shot.
Chapter 2 shows four riders hiding, the boy watching and a rolling hat.
Ben picks up a bill under police observation and releases it into the bag.
The wedding print uses younger sepia portraits. The rope lifts off a post.
Chapter 3 separates the riders and shows fingers curl short of the knob.
Changed expressions, gutter and bread grips. Ben holds the spoon above the bowl.
Tina's bowl stays on the table and the porridge cracks around the upright spoon.

Example from workspace root
ulimit -v 1500000
export FK_WORKERS=1
longform25/pipeline/fk longform25/gullrock sheet --shots c01 c02 c03 -n 3

Checks
Single-process draft.py frame calls and custom PIL sheets with narration.
fk qa --shots per chapter --stride 1. Corrected the tram walk zone and elbow hits.
fk render --shots per chapter --workers 1 --no-overview after free -m.
fk sheet -n 3 plus three rendered frames per shot and 35 seven-frame motion strips.
Checked the pending IDs using --shots to exclude the other helpers' chapters.

Limits for lead review
c01_n1_02 and n4_01 use a stylized rear pose. The inward move ends on the sill.
c02_n3_03 implies the full passenger load with the nearest two benches.
c02_n7_02 uses simplified local portraits. The wet hems are small on screen.
Checked sampled frames and motion strips, no continuous audiovisual playback.
No changes to voices, timing data, shared sets or other chapters. No assembly or upload.
Final pending checks passed all 109 shots at stride 1 with zero hits. Extended and rechecked the c03_n3_02 sleeve after strip review.

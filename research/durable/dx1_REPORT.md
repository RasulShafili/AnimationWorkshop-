# dx1 — Daisy c01 and c02
Working report. Check dx1.md for the current validation state.
Edited longform25/daisy/shots_c01.py, shots_c02.py and dy_kit.py.
The shot modules register automatically. Optional S(..., bubble_at=(x,y,size)) overrides the line pin for one angle.
Three-line review example (run from the repository root)
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    python3 longform25/pipeline/dupshots.py longform25/daisy
    longform25/pipeline/fk longform25/daisy qa --workers 1 --stride 1 --shots c01 c02 --out /tmp/dx1check
c01 — isolated the apology, bowed the boy and directed his eyes at his desk.
Gave the case a desktop, shadow and clear silver bird, moved Crow’s words onto the board.
Reversed the row coverage together from the ear reveal through the drop and Monday pickup.
Kept the bible’s adjacent seats. The profile compresses their depth and can still read as consecutive desks.
The jam, bitten toast, crew cut, dot, crow shadow and empty hand were already fixed in the source.
c02 — the egg reaches the mouth before the cut surface and yolk appear on withdrawal.
Removed both customers, raised visibility of Plum’s pencil, replaced the corridor fir posters.
Added rails, braces and table legs behind and around the shoes.
Reframed the ruler and request, used the reverse to show Remy looking down to the hood tip.
Kept the lead’s feathered rumour and the existing short speech groups.
Limitations — no full film render, playback, audio sync, assembly or delivery packaging.
The near pot and ladle frame Remy’s arrival. In the reverse Plum is occluded by the hood.
The fall strip showed a branch crossing the face. It now passes behind him.
Checked fresh serial filmkit drafts, three frames per shot with aligned words and six-frame strips of the faster beats.
Used current source sheets because the old rendered JPEGs predate the repair. No changes to those frames.
Weak spots — the egg contact is small in the wide shot. The shoe insert is still a stylised cutaway.
Final validation — 34 c01 and 52 c02 shots covered by fk qa --shots in serial batches, stride 1.
Two cut findings and the intermediate elbow issue were corrected. Last six-angle run returned 0 hits, 551 frames.
No new waivers. Existing chapter waivers still apply. No c01/c02 IDs remained in qa_pending.txt.
dupshots.py reported 374 shots and 0 shown more than once. Camera endpoint ratios all ≤1.25.
Local QA logs /tmp/dxqa1*.txt, /tmp/dxqa2n*_.txt and superseding /tmp/dxqaend.txt.
Visual sheets /tmp/dxf0–14.jpg, corrections /tmp/dxh0.jpg, dxi0.jpg, dxj0.jpg, dxk0.jpg.
Ten-frame detail check /tmp/dxcontact.jpg shows lip contact and later yolk.
Lead should check the finished render for continuity at the c02/c03 cut.

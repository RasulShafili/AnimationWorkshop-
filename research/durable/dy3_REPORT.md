# Daisy c03 · helper handoff
Source is longform25/daisy/shots_c03.py, loaded through the existing chapter registry.
46 shots from Tuesday morning to the silent doorway. Uses final global and word timing.
No shared files or other chapters changed. Progress in research/durable/dy3.md.

## Use from workspace root
    export FK_WORKERS=2
    ulimit -v 1500000
    longform25/pipeline/fk longform25/daisy qa --shots c03 --stride 1 --workers 1 --out /tmp/dy3verify

## Checks
Final fk stride 1 in seven sequential batches covered 46 shots, zero hits and no chapter waivers.
python3 longform25/pipeline/dupshots.py longform25/daisy found zero c03 repeats.
Used sequential filmkit core.render_frame previews with sheet.spoken, three frames per shot.
Reviewed all eight pages against VISUAL_QA and owner checks, plus 19 six-frame strips.
Temporary JPGs in /tmp/dy3p[0-7].jpg. dy3rev0.jpg supersedes n6_02, n7_02, n12_03, n13_02.
The full initial QA flagged Lena's elbow and face and two static Crow poses.
Turned her shoulders, added breathing to Crow, used child eyes in HAND. Six-shot retest clean.
Lead 22:50 requests handled. Sign stays in frame, approach stays to Crow's right,
letter suppressed on the street, seated back and high knees visible through wider gap.
Rechecked those four shots visually and via fk, 349 frames clean.

## Limits
n2_03 fly and n10_02 yellow pencil among forty are small. Check readability after encoding.
n13_02 is a brief rear view through a narrow door. The next shot gives the full chair reveal.
No final render, playback, audio sync, assembly or packaging performed. Lead owns these.

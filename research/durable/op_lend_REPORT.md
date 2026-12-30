# Lend opening review
Ready in research/openings/dec30/REVIEW_lend.md and lend_sheet1.jpg through lend_sheet3.jpg. No film edits.
Three-line use example for the lead, from workspace root
    cd research/openings/dec30
    cat REVIEW_lend.md
    ls -lh lend_sheet{1,2,3}.jpg
Read sheets left to right, ten seconds per row, starting at 0, 50 and 100 s.
Used grep, sed, ffprobe, ffmpeg select/tile and silencedetect, Python JSON and Pillow checks, and manual image inspection.
Checked 75 samples, native details at 0, 17, 46 and 90.9 s, sofa boundary frames, later callbacks, word gaps and runtime.
Two proposed trims save 6.80 s. The first requires extending the sofa shot. No full line needs removal.
No playback, recut, new render, motion QA or measured retention test. Join sound and between-sample continuity remain unverified.

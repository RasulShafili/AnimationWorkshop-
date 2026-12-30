# bg5 — Bodyguard c06
Ready for the lead’s render. 43 shots in longform25/bodyguard/shots_c06.py.
Progress and per-shot checklist in research/durable/bg5.md. No shared edits.
Filmkit discovers the chapter automatically. Verify from the project root with

    ulimit -v 1500000
    export FK_WORKERS=2
    longform25/pipeline/fk longform25/bodyguard qa --shots c06 --workers 1 --stride 1

The final timing files were present. All 43 shots passed stride 1 in groups,
including retests after edits. Zero waivers. The pending queue was empty.
I used single-process filmkit.core previews instead of the four-worker draft tool.
I reviewed 11 three-frame line sheets at /tmp/bg5-0.jpg through /tmp/bg5-10.jpg
and 27 eight-frame strips in /tmp/bg5-s0.jpg through s5 and /tmp/bg5-x0.jpg.
These are temporary files on this machine.
I checked the wall reveal, noon/one lunch comparison, hands, faces, speech,
door swing, locker catch, ice samples, route, lanterns and transition.
The flag gets its own close-up before the bed reveal. The wide lake uses
399 simplified moving walkers and Toby. The close shot uses nearby townspeople.
The tap and listening shots start under Grandpa’s second sentence.
Only his first sentence has an on-camera bubble. His voice continues off camera.
n3_01 samples the full cafe banks continuously and costs extra CPU.
Weakest beats are b1 (already seated on the steps) and n8_02 (a short
stylised catch). The dog handoff is a shared hold on the last frame.
No film render, sound, playback, assembly or packaging. No rendered frames
were available for fk sheet. Final playback and mixed dialogue remain unverified.

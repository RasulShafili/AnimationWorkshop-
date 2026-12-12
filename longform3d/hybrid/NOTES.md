# Hybrid 2D/3D test (2026-12-12) — IFNation look: real 3D set + 2D IFN cast as billboards
Reference studied: youtu.be/vPH0iWGX3OY (IFNation 1096, refs_watch/vPH0iWGX3OY). Their sets are real 3D (perspective
changes on dolly shots, 3D desks/cars), flat soft colours, AO, NO outlines, DOF blur on foreground; cast = flat 2D
cut-outs standing in the 3D set (glossy ball heads give the "3D face" feel).
Pipeline: chars.py (ifnlib draw_char -> transparent PNG per frame, 800x1200, HS 900 px, feet y 1140) ->
scene.py (Blender: sets3d bedroom rebuilt 4x7 m with a door on the right, billboards = emission+alpha image sequences
with LOCKED_TRACK to camera, soft floor-shadow decals, Standard view transform so 2D colours stay exact, camera
dolly+orbit 28 mm f/2.2) -> Colab T4 (1.36 s/frame at 1080p, 288 frames in 6.5 min) -> ffmpeg vignette + light grain.
Walk: plane moves H_m * pose['travel'] per frame (feet locked). Full-body shots need ~4 m camera distance -> rooms 7 m deep.
Lessons: posters/window at y 1.73 were buried in the back wall face (1.70) -> keep wall props in front of the face;
props from bedroom_dressed collide with new layouts -> check stills first (blender -- still renders 4 frames at 50 %).
Output: out/hybrid_test.mp4 (12 s, no audio). Owner verdict 2026-12-12: APPROVED ("əla, mükəmməl, super") — use for the next films.

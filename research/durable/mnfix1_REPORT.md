Midnight shared kit ready. Existing calls and defaults preserved.
Files in longform25/midnight
mn_kit.py, KIT.md and assets/kit_{cast,examples,expressions,faces,pairs,palms,photos,polite,props,turns,unpair,wrists}.jpg
Progress in research/durable/mnfix1.md. No chapter or cast.py edits.

Re-render guide
- palm draws the left hand, preserving light, ink and digits. Both messages checked.
- watch and detail affect Ben’s visible wrist throughout. Re-render all visible watches.
- Frame.arm_around keeps the watch on the sleeve during the shoulder wrap.
- acting, expression, _expression_mouth and _milk_face affect laughing, relief, heartbroken, forced, milk and stranger.
- Include promise_left (80), promise_right (15 and 177), c07 reactions and the final laugh.
- UNPAIR and _reflection affect preview (12) and c07_n8. Re-render both.
- Use fresh processes to load the kit. The pen comes from the right in c01. c05 uses rig l for the pen.
- c01 clasp uses rig r for the watch. c03 wrist is thumbless.

Example inside a c07_n8 action with s and mn_kit imported as q
    with q.Frame(s) as f:
        q.UNPAIR(f)
        f.seat("BEN","left",over=dict(face_yaw=0,blink=0,mouth=0,look=(0,0)))

Checks from longform25/midnight with ulimit -v 1500000 and OPENBLAS_NUM_THREADS=1
- python3 _mnfix1.py motion initially imported the older live kit in the examples and reported one hit.
- Retested with sys.modules["mn_kit"] bound to the staged copy, then moved it into place.
- python3 mn_kit.py examples motion passed all ten 90-frame fixtures at stride 1, zero hits.
- ../pipeline/fk . qa --pending --stride 1 exited 0 with an empty queue.
- ../pipeline/fk . sheet --shots kit_ found no registered kit shots. No chapter frames available.
- Reviewed the JPGs including both facings with and without glasses, neutral/bored/stranger,
  palms, wrists, examples and 640-wide UNPAIR at preview, zero, frame 16 and frame 35.
- Final chapter timing, contacts, crops and any new hand inserts still need review after render.

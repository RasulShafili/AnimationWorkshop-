# hvA handoff to Claude
Ready for lead review. Files in longform25/heavier
- shots_c01.py covers all 17 cold open shots. Rendered 1034 frames.
- shots_c02.py covers all 32 setup shots. Rendered 2207 frames.
- No kit, other film, voice, timeline or configuration edits.

From longform25/heavier, filmkit loads both chapters automatically.
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1; ulimit -v 1500000
    ../pipeline/fk . qa --shots c01 c02 --stride 1 --workers 1
    ../pipeline/fk . sheet --shots c01 c02

Timing uses real line words from out/global.json. Cut cues use filmkit minimum duration.
C01 uses Friday kit grip geometry with a separate bite and question.
C02 uses an empty Monday test car. Dad's unspecified workplace became North Sea Rig 4.
The first false fine uses Frame's voice trigger. The next shot extends the split. No graphite yet.
Exceptions documented in source
- c01_ink intentionally crops Ben's head for the ×100 fist.
- c02_easy faces Granny right. The check sees only Rosie left among leads.
- c02_n4_02 and _04 jump in time from greeting to yard montage to goose photo.

Weak spots
- c01_n2_01 peer is behind the rail in perspective. Exact height comparison is indirect.
- c01_n5_02 suggests the chair tap with one visible rear leg and two impact accents.
- c02_n1_02 Mom wears the kit's night shift scrubs.
- c02_n9 uses a cut from mail on floor to sheet in hand. Refold is simplified.
- c02_r1 and b2 favor wide geography, which makes the false smile small.

Checks
- Post-render fk . qa --shots in four groups, stride 1, one worker. All 49 shots clean with source waivers. No c01 or c02 pending IDs.
- Reviewed six rendered c02 sheets at four frames per shot. Earlier run reviewed three c01 sheets and fast motion strips.
- fk . stale --shots c01 c02 --workers 1 --samples 2 found no stale or missing samples. This sampled saved pixels only.
- No audio, assembly, package or full-film pass. Review dialogue timing with audio at assembly.

# lcF delivery for Claude

Ready in longform25/lunchchef/shots_c11.py and shots_c12.py.
Filmkit discovers both automatically. All 37 + 28 storyboard rows have actions.
The 5,857 rendered JPEG frames and 12 current three-sample sheets are under out/.
No shared engine, library, other chapter, voice, timeline or audio edits.
Progress and decisions are in research/durable/lcF.md.

## Three-line example
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    cd longform25/lunchchef
    ../pipeline/fk . sheet --shots c11 c12 -n 3

## Tests performed
- Serial draft script using Filmkit render_frame, three samples per shot.
- fk . qa --shots c11 or c12 --stride 1 --workers 1 with private /tmp output stems.
- Both chapter passes returned zero hits with commented WAIVE entries.
- free -m before fk . render --shots c11 or c12 --workers 1 --no-overview.
- fk . sheet per chapter with -n 3. Looked at all current sheets and seven-frame strips for 28 actions.
- Rechecked and rerendered c11_n6_04, c11_n8_02 and c12_n6_04 after inspecting their renders.
- Cut cues use line words and local clocks. Omar's two-shot c12_o2 has a custom bubble and voice envelope.
- The c12_n7 gaze carries into c12_b2 to lengthen the close-up across two lines.

## Weak shots and limits
- c11_n1_02 is a cuff insert. The first spoon beat is brief. The distant crowd wave is subtle.
- c11_n2_03 uses the c05 child rig. His top is pale. Dad reaches to him without a full embrace.
- c11_n6_01–02 uses the stairs past the headmaster. There is no literal climb across seat backs.
- c11_n7_04 holds Crumb almost still. His line comes through narration.
- c11_n8_04 reprises the bowl view. The hat is absent from that foreground.
- c12_n1_01 Ben stops at the exit. The cut to the bus skips boarding.
- c12_o2 Omar leans head to head with Walter. Contact is higher than the scripted shoulder.
- The bus and Gus are visible behind Ben. The kit's distant road lies outside the station walk zone.
- QA waivers in source cover these location changes, background extras, inserts and planted poses.
- No continuous playback, audio sync listening, full-film QA, assembly or package. No memes in these chapters.
- Post-render stride-one check of all 65 pending IDs in 13 batches passed. No c11 or c12 IDs remained pending.

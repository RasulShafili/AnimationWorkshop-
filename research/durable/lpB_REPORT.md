# Last Place — lpB handoff
The live checklist is research/durable/lpB.md.
Files assigned in longform25/lastplace are shots_c03.py and shots_c04.py.
Chapter files load through shots.py. Use the approved timeline and voice files.

    cd longform25/lastplace && ulimit -v 1500000 && export FK_WORKERS=2
    ../pipeline/fk . render --workers 2 --shots c03 c04
    ../pipeline/fk . qa --shots c03 c04 --stride 1 && ../pipeline/fk . sheet --shots c03 c04

Watch points in c03
- The sack race uses staggered hops. The bags cover feet. Ben pulls a red lace while three bows appear in succession.
- The pool start is a stylized jump from blocks. The cleaner and the mattress get separate angles.
- The violin and hands are small. Lunch uses a single run past the fountain, jog, then a held pigeon reaction.
- Rosie stays in the same yawn on the stairs. She finishes it in real time. Her eye glints are subtle.
- The change of shoes uses a leap and a cut to a trip. The loose pair returns as a flashback.
Motion mask exceptions cover runners on painted lane extensions, a driver inside the tram and swimmers in water.
No edits to voices, timeline, scripts, other chapters or shared modules. No sound, assembly or package.

Chapter 4
- 22 shots. Cue splits include a search reaction, baby's laugh, Ben's silence after the envelope and the continuous dusk walk.
- Both the full pass and the 11 corrected shots passed stride 1 with zero hits.
- The hill camera follows downhill(x). Dot rides the fitted bike with yellow trim and a POST basket. The wheel and crank share travel.
- The tram driver is clipped inside the cab. The walk mask flag at (922,627) is waived for the reverse run.
- Dot's automatic bubble is pinned left in shots_c04.py for c04_p1_01 only. No edits to film.toml.
- The slip behind the fence is implied with a bell and envelopes. Only one envelope pickup is shown.
- The mime and policeman share one wave. The pigeon gets a separate stare. The sign placement uses a cut.

Verification
- Rendered c03 (30 shots) and c04 (22), then 11 revised c04 shots. All 4,054 JPGs present, 03669 through 07722.
- fk . qa --shots at stride 1 yielded zero hits for c03 (2,503 frames), c04 (1,555), revised c04 (767). Counts include adjacent frames.
- Checked assigned pending IDs separately because the shared queue included other helpers' chapters.
- Reviewed fk sheet pages against spoken lines, four frames per shot. Rechecked after correcting the leaf over CAREFUL, bubble tail and letter grip.
- Chapter 3 also waives the rotated floor-run elbow. Ben's legs still pedal in the prone pose.
- Weak details include the small violin, the brief mime reaction and the partly occluded puddle reflection. The pram is already turning downhill at the freeze.
- No continuous playback or mixed audio check. No audio, assembly, package or publication.

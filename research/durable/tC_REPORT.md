tC | What If You Had Super Strength for Only 10 Seconds a Day?
Ready for lead render. 71 shots match the storyboard by line ID and count.
Files in longform25/tensec
  shots_c05.py   26 cuts, first show through midnight
  shots_c06.py   19 cuts, Sunday steps to wheel departure
  shots_c08.py   26 cuts, recovery and second show
No edits to shared modules, timing, sound, voices, other films or other builders' files.
The normal filmkit loader registers c05 before c06 and c08. Later chapters
import tensec_shots_c05 to share the same stage, props and SEAT camera.
Three-line example from workspace root
  export FK_WORKERS=2
  ulimit -v 1500000
  longform25/pipeline/fk longform25/tensec qa --workers 1 --shots c05 c06 c08 --stride 1

Checks and decisions
  Used final global.json and words.json. Cut cues use words and shot fractions.
  Local serial review via /tmp/tC.py, /tmp/tClook and /tmp/tCserial/sitecustomize.py.
  draft.py uses four workers and makes 2400-wide pages. My temporary adapter
  runs filmkit jobs inline and saves 1440-wide JPGs of actual QA frames.
  fk qa --shots <groups> --stride 1 --workers 1. Shared out/motionqa is
  overwritten per batch. No single aggregate JSON for all three chapters.
  c06_n4_01 HEAD_EDGE and EMPTY_EDGE waived on the intentional tilt from
  Ben to the wheel crown. c06_n5_02 HEAD_EDGE waived on whip to his shoes.
  c06_o1 uses a speaking pose followed by the planner without an automatic
  bubble. The dialogue lock cannot span a two-shot line before Ben's reply.
  c08_b1 uses an explicit No. bubble and the voice envelope in the crowded hall.
Limitations
  No full render, audio, assembly, packaging or playback. Lead owns those.
  Van recovery uses a tow line. Bell wears the hat again across a cut.
  Spider is beside Ben's face. Curtain flies over the street in a reverse cut.
  The stage has the library's five rows of eight. The distant gallery is baked.
  Check final grade, continuity at adjoining chapters and real-time rhythm.

Results
  Final grouped stride-1 checks covered all 71 shots, zero unwaived hits.
  Some shell wrappers returned 143 while child checks continued. Their
  completed text summaries confirmed the results. Early retries briefly
  overlapped before I caught this. I waited for the checks to finish.
  I inspected each three-frame sheet with its line and seven adjacent
  frames per shot, including the revised poses. Temporary review files
  are /tmp/tCserial/c0*_a*.jpg, indexed by action in tC.md.
  Weakest shots to watch at playback are c06_o1 (quick dialogue cut),
  c08_n3 (stylized tow and count) and c08_n8 (fast hat wave).
  No single full-film or --pending pass. Scope was assigned shots only.

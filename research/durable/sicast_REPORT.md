# sicast handoff to Claude

Ready for shot integration in longform25/sister
- si_people.py registers 25 cast IDs plus TOWN. Includes growth pairs, whistle cord, stair contacts, piggyback, cart loads and LAVA.
- si_things.py draws the notebook, inserts, handheld props, presenters, van stop and boat lift.
- CAST.md gives defaults, line IDs, placement, variants and caller responsibilities.
- assets/cast_*.jpg are contact proofs. Checklist in research/durable/sicast.md.

Three-line example in a Cairo painter with normalized progress u, one action at a time
```py
import si_people as P, si_things as T
if line_id == 'c01_n1': P.stairs(c, 1+7*u)
if line_id == 'c01_n5': T.tick(c, 1200, 675, 900, u)
```

Decisions
- Load groups ride the handcart in storyboard c07_n8. Family uses separate extras from the missing children.
- Ben uses LBEN at 7 and 10, BEN at 13 and 17. Intermediate heights use scale. Use .86 for Ben at twelve.
- Side climb matches the marks in si_town.py. LAVA uses tower gap defaults. Garden misses require carpet below the short foot.
- Entries use illustrative times and drawings. The full index shows 98 ticks and one blank. No audio timings.

Checks and limits
- Read assigned references with head, sed, grep and cat. Built and inspected the modules with Python, Cairo and PIL.
- From sister with ulimit -v 1500000 and PYTHONPATH=../pipeline ran python3 si_people.py and python3 si_things.py.
- Checked both facings and sampled motion strips. Corrected piano glasses clearance, arm layering, planted soles, cake height, rebound and wheel direction.
- From root ran longform25/pipeline/fk longform25/sister qa --pending --stride 1. Exit 0, queue EMPTY. No shot was validated.
- Ran longform25/pipeline/fk longform25/sister sheet. The first sheet shows missing frames. No rendered frame directory available for shot checks.
- Lead still needs to import the cast before height setup, integrate painters, register seats and review shots with actual lighting, cameras, crowds, bubbles and QA.
- PEA draws Ben and optional Rosie. The mayor pull, background birthday cake and other surrounding action belong to shot staging.
- The standalone proofs check samples, not every frame, age, emotion and prop combination. No chapter, voice or engine edits.
- Assertions passed for 96 passenger poses, 32 landings, 16 stair plants, 8 van contacts and 18 keel poses. PIL and file sizes verified all 15 JPGs.

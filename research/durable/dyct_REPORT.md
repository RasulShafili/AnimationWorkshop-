# Daisy cast handoff to Claude

Ready in longform25/daisy/dy_people.py, CAST.md and 19 assets/cast_*.jpg files.
The API registers 14 principals, 28 classmates, 40 city adults and 20 old classmates.
See cast_lineup, cast_threshold, cast_faces, cast_crow0 through cast_crow3 and cast_ref.
Both lead reviews applied, including the larger head, wider shoulders, worried raised hand,
folded legs and coat in front and profile, plus Dot's red ties at the ends of her plaits.
The latest head-size direction supersedes the original 1/6.5 request.
CROW7 and PLUM7 heights are my choices of 1.22 m and 1.20 m.
For c01_n7 start Ben .704 Crow heights forward. For c03_n14 draw the .38 m seat first.

```python
import dy_people as P
r = P.person(c, 'CROW', x, floor, t, d, k, 'tiny', view='side', hand=1)
b = P.person(c, 'BEN', bx, floor, t, -d, k, 'scratch', pencil_ear=True)
```

Commands run under ulimit -v 1500000 with FK_WORKERS=2
- Read files with sed, grep, head and tail. Used Python and sed for local edits.
- PYTHONPATH=../pipeline python3 in daisy for Cairo reviews, cast_sheets(), extras() and check_cast().
- 3,264 cases passed across 102 rigs, two facings, 16 move samples each.
- After the last size changes, repeated 96 cases on Crow, Crow7 and Remy.
- Tested dy_kit.rig_of and hand_path on seated Crow both ways at 0, .55 and 1.
- Checked door clearance numerically and verified all cast JPG dimensions and file sizes.
- Inspected mirrored pose samples, close-ups, crowd sheets, lineup, hug and door comparison.
- longform25/pipeline/fk longform25/daisy qa --pending --stride 1 exited 0 with no pending shots.
- longform25/pipeline/fk longform25/daisy sheet generated 44 pages under out/sheets.
  The opening sheet showed missing frames. No chapter-level motion or visual clearance.

Remaining verification
The checks cover sample poses and contacts. I did not inspect all 3,264 combinations by eye.
Confirm furniture depth, hand-to-prop contact and dialogue across rendered shots when available.
The tiny-chair foreshortening is deliberately exaggerated. The scene supplies the chair.
No changes to shared engine files, script, voice files or other films.

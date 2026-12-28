# Healer shared kit handoff

Ready in longform25/healer. Files are he_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py, KIT.md and assets/kit_*.jpg (25 pictures plus a set sheet). Checklist in research/durable/hekit.md.

Three-line action example
    import he_kit as q
    def c07_join(s):
        with q.Frame(s) as f:q.HANDS(f)

Bind this action with q.reprise('he_bank:dusk','c07_join',q.HANDS) at c07_n9. See KIT.md for independent examples and review commands. The examples use repeated line IDs for separate tests. Combine beats and author cues in the chapter.

Frame applies live scenery once, fits cast wardrobe, and checks overrides. Use he_state for custom drawing. Chapter modules own cuts and bubbles. Filmkit loads available shots_cNN files.
TOUCH, HANDS, NOTHING, PLASTERS, BEDS, SLEEP and YAWN use shared views. DRUM, BREATH, YAWN_CLOSE, LINE and RACE are the special scenes.
Use he_out_roof for roof, he_bank_sky for overhead, flash for old bedroom. Dawn maps to sunrise. No missing plate or stand-in.
Match cuts by default. Curtain reveal is optional. Hospital wear begins at c06_n7 after the street collapse. Bare hands override gloves on heal lines. World tint follows stage time and chapter.

Checks run with 1.5 GB virtual memory limit, FK_WORKERS=2, one Python process at a time.
- python3 sets.py baked 57 keys including all 28 distinct storyboard keys. Reviewed assets/kit_sets.jpg.
- he_kit.review(0,9), (9,16), (16,25) via filmkit.film.load('.'). Reviewed 25 full-render samples as JPGs. Checked widths and file sizes.
- Additional in-memory core.render_frame preview at both endpoints for all examples. All 50 returned images. No continuous playback check.
- Inline Python checked all 101 lines across the cast, 1359 aligned words, three wave anchors, and three intentional state/clothing warnings.
- longform25/pipeline/fk longform25/healer qa --pending --stride 1 returned 0 with an empty pending list. This gives no motion clearance.
- longform25/pipeline/fk longform25/healer sheet stopped on c01_b1 in the unassigned starter shots_c01.py. It is absent from v4. No chapter sheet available.

Still open
Only the starter chapter existed at handoff. Replace its sample cuts during c01 authoring, then run chapter QA and sheets. No chapters, audio, voices, shared art or film configuration edited.
Chapters handle shot-specific business including the opening clock, reverse cast angle, shrug after NOTHING, soup hood lift and noodle moustache, and race launch and stop. SLEEP covers the face dip and rebound. Chime belongs to sound.
The bank wide uses the place artist’s distance crowd. Use the close yawn for readable faces. The isolated frames do not validate final edits, bubble clearance throughout speech, continuous grips or synchronisation of sound effects.

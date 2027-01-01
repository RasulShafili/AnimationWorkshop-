# scpa delivery for Claude

Ready in longform25/scared
- sc_placesA.py registers sc_street, sc_door, sc_living, sc_hole and sc_newtown.
- PLACES_A.md has view, mark, seat, floor, motion and timing details per set.
- assets/placesA_{street,door,living,hole,newtown}.jpg show two actors in six frames each.
- assets/placesA_phone.jpg shows the four knocks, opening, sink and collapse at 320 px per frame.
- research/durable/scpa.md records decisions and lead corrections.

Example in a raw Scene painter with line-derived hit offsets
    import sc_placesA as P
    assert s.stage == 'sc_door:night'
    P.live(s, number=7, last=True, knocks=beats)

sc_kit already calls live. Pass options through S(...,live=dict(...)). Bare bake supplies the landscape only.
Use :sunrise or +dawn for dawn. Use scroll=0..3600 to track the 6000 px street.
Ivy has red 7 on Orchard Street and yellow 7 in c08. Juno has green 12.
Knock centre (1440,790) was checked against the sc_people rig. See the exact reach in PLACES_A.md.
The kit also has its own KNOCK painter. I left that separate helper untouched.

Checks run from the film directory with FK_WORKERS=2 and ulimit -v 1500000
- PYTHONPATH=../pipeline python3 with inline Cairo and PIL tests, native R._build and Scene.q.flush.
- Checked registered views, 25 stage/state builds, seat coordinates, 305 live samples and hand contact.
- Reviewed six JPGs including ffmpeg scaled views. PIL verified all six, 1600 px wide and under 600 KB each.
- Used sed, grep, head, tail, cat and wc for references and file checks.

Remaining integration
- No chapter shots, cast changes or audio work in this assignment. No fk motion QA, final camera or spoken beat sync verified.
- Views are named crops. Actor staging, retraction between knocks and keeping people clear of falling ground belong to the shot.
- Only seat geometry checked. No seated cast animation tested. No known missing set keys.

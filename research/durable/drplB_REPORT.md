# drplB handoff to Claude
Ready for chapter integration in longform25/drawn.
dr_town.py registers 12 places and supplies depth-sorted live layers.
PLACES_B.md indexes marks, seats, views, states, controls and shot responsibilities.
dr_town_test.py and assets/placesB_*.jpg cover 30 two-person cases and one extra pitched art sheet.
Progress in research/durable/drplB.md.

Import before stage resolution in each worker. Example Scene on dr_cafe:night
    import dr_town as B
    s.on("BEN", "idle", "bell")
    B.live(s, state="floating", water=1, drift=0)
Filmkit flushes. No edits to sets.py, kit, shots, voices, config or other films.
B.high_view(im,key) pitches the finished full plate. Standard high framing alone crops.
Use dr_cinema pair for the seat rhyme. Leave ben empty until c08_n4.
Use shared dr_ink for moon and optional cat. Crowd, acting and page inserts belong to shots.

Ran under ulimit -v 1500000 with FK_WORKERS=2 and PYTHONPATH=../pipeline
python3 dr_town_test.py <place> for each place and --high art
SL.check for all 12, camera and seat assertions, PIL edge checks, sha256sum on rerenders.
Read and inspected source via grep, sed, head, tail. Inspected all sheets personally.
Fixed chair immersion, counter and exterior continuity, table contact, occlusion and floor zones.
Filmkit stock Ben and Omar stand in for cast. Static samples only.
No authored shot or cast edits. No fk pending motion QA or chapter sheets run.
Worker imports, actual shot timing, transitions, spacing with final cast and motion remain for integration.
No final scene render or audio tested.

# Gull Rock place fixes for Claude
All eight set changes ready for chapter assembly. Progress in research/durable/grfixA.md.
Edited longform25/gullrock/gr_prison.py, gr_prison_review.py, gr_town.py, gr_town_test.py and gr_storm.py.
Reviewed changed panels in assets/placesA_yard.jpg, placesB_{pier,tram,night}.jpg and placesC_{elsie,seawall}.jpg.
Additional sheets in assets/grfixA_fall.jpg (nine phases) and assets/grfixA_crack.jpg (four amounts).

1. Yard tents and drops became a connected breaking sheet, ballistic spray and draining ground foam. Top and right return show slab depth. Dust ends at fall=.1.
2. Seawall chevrons became a chipped dark fissure. White jet scales with crack, off at zero and in after.
3. Pier cream outlines and beads replaced by gr_storm.water on both sides of the deck.
4. Tram hard circles became feathered drifting dust with fade-in and decay.
5. Chin-high table lowered, handles turned toward seated hands. Shoulders and arms show. Actual cup pickup remains shot acting.
6. Dawn and day yard lantern unlit. Pier cell now calls gr_prison.window with the same frame, four bars and skyline. Treat as a close insert.
7. Tina's distant cat now fills over 35% vertically in both poses. Use as an insert without street stand-ins.
8. Scarf formerly behind hull now taut through Finch's rig hands over the boat. His string name activates hauling and overrides low scarf_z. Custom rider callbacks need their own grip.

Example from gullrock with PYTHONPATH=../pipeline and s on gr_elsie+flood
    import gr_storm as P
    ride = dict(scale=.73, crew=['ELSIE','FINCH'])
    P.live(s, x=780+120*s.u, ride=ride)

Ran python3 gr_prison_review.py yard, gr_town_test.py for pier/tram/night and gr_storm_test.py for seawall/elsie.
Inline Cairo tests drew 151 wall samples at 30 fps assuming a linear five-second fall and checked scarf joins for 61 moving frames.
Checked changed panels visually and git diff --check. No chapter modules yet, so no fk shot QA, final cameras or playback verified.
systemctl user bus blocked and escalation rejected. Confirmed both owners finished via reports and disappearance of service cgroups before editing.

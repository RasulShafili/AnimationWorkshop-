# Healer exterior index
- he_bank | wide medium close high fleet hands | day dusk | live(s, join=1, wave=.55)
- he_valley | wide medium close high hill | day | live(s, fall=.5)
- he_out | wide medium close low steps | day dusk storm | live(s, rain=1)
- he_out_roof | wide medium close high edge sofa seat | dusk | live(s, wind=1)
- he_street | wide medium close low queue | day night +withdoor_open | live(s, queue=18)

Import he_outside as B in every worker before stage lookup. Keep SL.bake. Queue B.live once before flush.
Use B.camera(key, view) for starting framing, then drift or push. Use he_bank_sky:dusk wide for the separate overhead projection.
B.marks(key)['stand'], B.marks(key)['seats'] and B.walk(key) give stage pixels. Only roof has seating.
All story progress values are normalized per beat. Water, breathing, linen and lights use the scene clock.

## he_bank
c07_n1 use layout=1, join=0. Cut to layout=0 before advancing join from 0 to 1 at c07_o2.
c07_n12 animate wave from 0 to 1. Use wave 0 at gold (486.58), 1/3 at down (489.86), 1 at candles (492.48).
B.hand_camera(i) returns (cx,cy,width) for fractional grip 0..8. Track i=wave*30-1 clamped to 0..8. Cut to he_bank_sky:dusk wide at down. Keep wave continuous.
c07_n13 keep wave=1 and ease glow from 1 to 0 to retain healed legs.
c07_n14 keep wave=1, glow=0 and animate yawn 0 to 1 to 0. Hold wide at peak.
Water, wreck and six ambulances sort at 650, runners at 950. flash=0 freezes the lights.
blankets=False removes foil. runners=False clears the chain. CHAIN holds the 300 feet coordinates in order.
Use the 1260–1350 foreground for cast at entry, left, center, right. Ten foreground runners occupy this space. Use runners=False for principal inserts.
Stage the named c07_n9 hand inserts with principal rigs separately. No automatic attachment to the first runner.

## he_valley
c06_n10 drive fall from 0 to 1 across the collapse. Hold 1 for the broken span, including c07_n1.
The two spans pivot separately and submerge under spray. River and deck sort at 920.
Use center and right on the left lookout or lookout on the right. Walk across y 1120–1350.

## he_out and he_out_roof
c08_n5 step is pavement at the foot of the stairs. ramp is at the exit. Use center and right for dialogue.
Walk across y 1042–1350. Keep clear of the planter at x 1847–2160 until y 1120.
The stairs and ramp are scenery. Animate explicit feet positions for elevation changes.
Water sorts at 600, storm rain at 2000. Override rain with 0 to dry or 1 to wet.
c02 use he_out_roof:dusk. Sheets sort at 897. wind scales hem travel. Use center and right in front.
Use sofa_l, sofa_c, sofa_r with the sofa move. Follow rooftop walk blocks around table, planters and stair house.

## he_street
c06_n1–n6 use house_street geometry. Stand center and right. Door to path to center follows the garden path.
Walk walk_l to center on pavement, avoiding lamp and hydrant. Keep the right side for the queue.
The line doubles back beyond frame at y 987 and 1100. queue is a count 0–18. shift is horizontal pixels toward the front.
Use he_street:night+withdoor_open for the lit hall. The door is a layer switch.

From longform25/healer run one sheet at a time, replacing bank with valley, out or street.
`ulimit -v 1500000; FK_WORKERS=2 PYTHONPATH=../pipeline python3 he_outside_test.py bank`

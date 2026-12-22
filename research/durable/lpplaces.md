# lpplaces — code, test and inspect each
- [x] Handoff checked. lp_world exists, no lp_places or prior log.
- [x] Read references
- [x] square
- [x] hill
- [x] hall
- [x] street
- [x] aerial
- [x] warehouse
- [x] bank
- [x] pool
- [x] balcony
- [x] tower
- [x] report
Import lp_places explicitly. lp_sets discovers lp_sets_* only. Use LP.live and lp_kit.
Square checked day/night/stop. Fixed bench clearance and facade overlap. takeoff uses world seconds.
Hill checked incl dusk. downhill(x) wheel row. fence and mail_up via extra. Fixed flag mounts.
Hall checked window seats and step2/5. LP.high for steps.
Street checked with driver. tram=False for later shots.
Aerial checked without people at map scale. ROUTE follows streets and middle bridge.
Warehouse checked. Extended floor to door. Engine blocked.
Bank checked. Lowered counter for seated clerk face.
Pool checked. Moved water above tile layer. Seven LP.high blocks.
Balcony checked with bent rail and child scale proxy. Joined rail to slab.
Tower checked. Grip mark at ninth floor, live spill.
Final pass. sets.py now imports lp_places automatically. Rechecked stop sheets with jog, lifted pigeon foot, joined balcony base. flags reserved by LP so use mail_up. Option previews passed.

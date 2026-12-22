# nolook helper handoff

Festival, TV and tower_air now share red brick, cream corner stones, gold-ringed white clock, teal spire and gold rooster. Lowered the upper slit for clock clearance. Kept the rope, balcony, bells and vane anchors.

Seeded clothing, skin and hair decks. Festival pool counts are 18 light, 9 medium, 9 dark. Hall has 22, 11, 11. Individual rows vary. Night faces retain more colour. Day test measured at least 43 white pixels open and at most 2 shut.

Umbrellas retain the .29 s opening and spans of 1, 2, 3.2 and 5.4 m. Use the shot's local cue in seconds. Omar uses his lead hand, with the other free.
```python
import nl_kit as q
with q.Frame(s) as f:
    f.umbrella("omar", size=4, begin=cue_seconds, d=-1)
```

Changed under longform25/nolook
- nl_fest_parts.py, nl_fest_tower.py, nl_fest_crowd.py, nl_fest_test.py
- nl_places_hall.py (pool only), nl_kit.py (umbrella and grip)
- assets/fest_{air,dusk,film,hall,lawn,mic,ots,states,tower,tv,wide}.jpg
- assets/kit_{examples,props,umbrellas}.jpg
- Repo logs in research/durable/nlfix.md and nlfix_REPORT.md

Commands from longform25/nolook, run separately
```sh
ulimit -v 1500000
export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2 PYTHONPATH=../pipeline
python3 nl_fest_test.py gate
python3 nl_fest_test.py closed
python3 nl_fest_test.py film
python3 nl_fest_test.py sheet umbrellas tv
python3 nl_fest_test.py sheet tower wide mic
python3 nl_fest_test.py sheet states ots
python3 nl_fest_test.py sheet air lawn dusk
python3 nl_kit.py examples
python3 nl_kit.py qa
```

Requested suites passed. An initial c07 import error cleared after an external chapter edit. Normal kit runs then passed without bypassing imports.
Used inline Python for counts, hall crop and prop catalog. Reviewed JPGs and full-size details of night eyes, grip, scallops, clock, TV and rope.
The low camera sheet tests Dad, baby and Omar at closed, roughly half, spring and settled positions without flight.
Scope is sets and props. No full chapter render, fk pending shot QA, full-film watcher audit, dialogue retiming or FWUMP audio check. Kit QA covers the ten KIT.md examples. Chapter blocking remains with the lead.

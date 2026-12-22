# nlfest report: festival, crowd, lawn, tower_air of longform25/nolook (2026-12-22)

## Ready (code + look + test)
Film imports only `nl_fest.py`. Pictures: `longform25/nolook/assets/fest_*.jpg` (ots, mic, wide, lawn, air, tower, states, film).
| stage key | what | options of F.play (besides crowd=) |
|---|---|---|
| `festival:night` | WIDE from inside the crowd: backs, lit phones, stage, tower, crane camera | torn, rosie, clock=(21,8), lens=1.35 (camera to the ground) |
| `festival:night+ots` | over the ocean of faces; mark hero = Ben on the boards, seen from behind | - |
| `festival:night+mic` | stage from the front, microphone, TV, tower behind | mic="stand/hand/none", screen="torn/sky/grass/black"/fn, torn, rosie |
| `festival:night+low` | low before the first rows; marks dad, umbrella, omar | - |
| `festival:night+aerial` | hill from above | - |
| `festival:night+field` | launch meadow, coral basket, rope and peg; framing "peg" | up=metres risen (None = gone), threads=3..0, burn |
| `lawn:night` | grass before the stage, crowd behind a rope | cloth=0..1 (balloon sinks like a handkerchief) |
| `lawn:night+tent` | behind the tent, cake stand; framing "eye" | peek=0..1 (girl with open eyes), cake=seconds since he fell in |
| `lawn:night+stand` | sausage stand | - (at dusk Rosie's whole balloon is in the sky) |
| `tower_air:night` | tall scrolling world | h=height of the camera in m, threads=3..0, blow, ladder, torn, sway |
Use `:dusk` for the time before 9:08: tower clocks show 8:10 there and 9:08 at night (`clock=(h, m)` changes it), the balloon is whole.

## Use
```python
import nl_fest as F
def c07_wave(s):                      # phones go dark in a wave up the hill
    F.play(s, crowd=[(0, "look"), (.8, "shut", dict(from_="near", speed=24))])
```
- People first (`s.on("BEN", "talk", "hero")`), then `F.play(s, ...)` once at the end. From behind: `wear=dict(view="back")`.
- Crowd states: look watch laugh flap slow (OPEN eyes), shut shutsmile (closed). One man flaps: `solo=[(-.4, 4.7, "flap")]` (metres).
- Wind in the hair: `gust=1.` or `gust=lambda t: (xm, z, radius_m, 1.2)`, a point that moves with the flyers. Free place in the crowd: `skip=[(xm, z, r)]`.
- Iron rule: `F.eyes_open(s.stage, crowd, s.u)` must be 0.0 while Ben is in the air. It knows the crowd only, not people the shot adds.
- Tower: `from nl_fest_tower import at_air, rosie, fireman, hand`; `s.put(1300, lambda c: rosie(c, s.u, h))` hangs her with her hand on the rope;
  Ben: `M.draw(c, "fly_up", "BEN", t=.., travel=False, **at_air(x_m, y_m, h))`. h=34 edge and Rosie, 28 ladder too short, 53 vane, 7 the start.
- Look: `python3 nl_fest.py look [-s] festival:night+ots@shut` -> /tmp/nlf. Tests: `python3 nl_fest_test.py gate | closed | views | film | speed slow | sheet ots mic lawn wide air tower states`.

## Measured (1920 px, one process, this PC)
- Every view after its first frame: 0.02-0.11 s. First frame of a shot 0.3-3.5 s with baked plates; the first picture after an edit also bakes the plate.
- Wave: about 0.25 s per frame while new pictures are made, then 0.07 s. The slow thank-you flap is the costly one: first frame 9 s, about 0.7 s
  per frame for the first 20 different moments, then 0.08 s; it needs about 210 MB for its picture cache (limit CACHE_MB = 230 per process).
- ots draws about 1,700 people; the rest of the thirty thousand is suggested by the crest of the hill.
- gate OK: marks on the floor, same second = same picture, all eyes shut after a wave, no blue tops, no second coral balloon.
- closed OK: white eye pixels at 260 px, at least 43 with open eyes, at most 3 with shut eyes (36 people of one pool).
- film: 4 frames through the real filmkit Scene and camera were right (assets/fest_film.jpg).

## Not verified
- No moving clip was rendered or watched: motion was judged from single frames. No filmkit motion QA (`fk qa`) was run, the shots do not exist yet.
- Dusk: every view was looked at once (assets/fest_dusk.jpg). In the dusk aerial the string lights are hardly visible.
- Extreme close-ups of single crowd people (more than about 600 px high) were not tried. Use M.draw for a hero face in the crowd.
- The people of the crowd are not rigs: bubbles and motion QA do not see them (`F.get(key).sea().heads()` gives the biggest heads).

## Missing / left to others
- Baby on Dad's shoulders, Omar's umbrella, Alder with crutch, dinner lady, pilot's sausage roll, hand on the microphone: helper nlkit or the shot.
  Marks exist (low: dad, umbrella, omar; field: pilot; mic: nl_fest_mic.GRIP).
- The church here is sandstone with a green spire and a gold cock. I did not compare it with the church of nl_places: check once that both match.
- c08_n1 "empty rope swings": tower_air with threads=3 and no Rosie shows the rope; there is no separate insert.
- The laugh of the crowd is mild (open eyes, open mouth), because the library's laughing faces have closed eyes.

## For a later film
`nl_fest_crowd.Sea(cam, zs, seed)` + `HillCam` work with any camera and are not tied to this story: copy nl_fest_core.py and nl_fest_crowd.py.

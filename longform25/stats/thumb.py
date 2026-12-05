"""thumbnail = the answer to the title: A) Jay sees everyone's game panels in a crowded subway, one red DANGER, his eyes glow;
B) the bridge's own giant panel HP 4% over 3,000 people."""
import sys
from core import *
from slib import *
import sh_d


def big(c, txt, x, y, size, col):
    font(c, size); w = tw(c, txt); x0 = x - w / 2
    for dx in range(-11, 12, 2):
        for dy in range(-11, 12, 2):
            if dx * dx + dy * dy <= 121: text(c, txt, x0 + dx, y + dy + 6, (0, 0, 0))
    text(c, txt, x0, y, C(col))


v = sys.argv[1] if len(sys.argv) > 1 else "A"
f = F(3., 0, 10)
if v == "A":
    c = f.set("subway", (1200, 820, 1.45))
    ppl = [(20 + k, 560 + k * 200 + (100 if k > 2 else 0), 1085 + (k % 2) * 40, dict(face=-1 if k > 2 else 1, expr=["happy", "neutral", "shock"][k % 3], la=DOWN, ra=DOWN)) for k in range(6)]
    out = crowd_people(f, ppl, huds=False)
    for k, (i, x, y, p) in enumerate(ppl):
        r = out[i]; red = 1. if k == 4 else 0.
        d = x_info(i) | (dict(secret="Hasn't showered in 9 days.") if k == 1 else {}) | (dict(secret="Secretly a millionaire.") if k == 3 else {})
        hud(c, r["head"][0], r["top"] - 4, d, s=.9 if k not in (1, 3) else 1.0, t=1.3, red=red, rows=6 if k in (1, 3) else 2)
    rj = f.ch(JAY, 1150, 1135, dict(face=0, expr="shock", la=(.3, .4), ra=(.3, .4)), 420)
    eye_glow(f, rj, 2.0)
    c = f.screen(); big(c, "I SEE YOUR STATS", W / 2, 150, 120, "ffb43a")
else:
    c = f.set("bridge", (1200, 640, 1.05))
    sh_d.bridge_crowd(f, 100, 2300, 18, seed=360, huds=False)
    r_ = random.Random(5)
    for k in range(90):
        x = r_.uniform(60, 2340); y = r_.uniform(640, 720)
        c.new_path(); rrect(c, x - 26, y - 14, 52, 26, 6); c.set_source_rgba(.5, .05, .08, .85); c.fill_preserve(); c.set_source_rgba(1, .3, .3, 1); c.set_line_width(2); c.stroke()
    sh_d.bridge_panel(c, 1200, 600, 2.0, rows=5)
    c = f.screen(); c.rectangle(0, 0, W, H); c.set_source_rgba(1, .1, .1, .08); c.fill()
    big(c, "HP 4%?!", 330, 190, 150, "ff5a5a")
c.restore()
to_pil(f.sf).convert("RGB").resize((1280, 720)).save(f"out/thumb_{v}.jpg", quality=92)

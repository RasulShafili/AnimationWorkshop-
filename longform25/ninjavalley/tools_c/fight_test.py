"""Strip test for nv_fight moves on a plain background: python3 tools_c/fight_test.py <name> [--n 8] [--w 1600]
→ out/v2c/ft_<name>.jpg ; prints ELBOW_BACKWARD hits from the rig arms (motionqa.elbow_backward)."""
import math, sys, argparse
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "ifn")); sys.path.insert(0, str(HERE.parent / "pipeline"))
import cairo
import ifnlib as I
import motionqa as MQ
import cast as CA
import nv_moves as MV
import nv_fight as NF
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser(); ap.add_argument("name"); ap.add_argument("--n", type=int, default=8)
ap.add_argument("--d", type=int, default=1); ap.add_argument("--cell", type=int, default=400)
ap.add_argument("--times", default="")
a = ap.parse_args()
d = a.d
hb = 420.
S = {  # name: (dur, fn(t) → move, crop (x0, y0, x1, y1) world)
 "spar": (2.0, lambda t: NF.spar_round(t, 1300, 1000, hb, d=-1 * d, stage=2), (500, 400, 1700, 1300)),
 "fight": (2.6, lambda t: NF.staff_fight(t, 900, 1000, hb, 1250, 940, d=d, stage=4), (600, 400, 1600, 1100)),
 "block": (1.8, lambda t: NF.staff_block(t, 900, 1000, hb, 1230, 940, d=d, stage=5), (600, 400, 1600, 1100)),
 "hop": (2.4, lambda t: NF.boulder_hop(t, [(500, 1100), (800, 1000), (1100, 900)], 380, stage=4), (300, 300, 1300, 1150)),
 "hop2": (1.4, lambda t: NF.boulder_hop(t, [(500, 1100), (800, 1000)], 380, stage=4, two=True, wide=1.3), (300, 300, 1100, 1150)),
 "palm": (2.0, lambda t: NF.palm_stop(t, 900, 1000, hb, d=d, stage=5), (500, 400, 1500, 1100)),
 "ice": (1.8, lambda t: NF.ice_punch(t, 900, 1000, hb, d=d, stage=5), (500, 400, 1500, 1100)),
 "storm": (2.0, lambda t: NF.storm_fight(t, 900, 1000, hb, d=d, stage=5), (500, 400, 1500, 1100)),
}
dur, fn, (x0, y0, x1, y1) = S[a.name]
times = [float(v) for v in a.times.split(",")] if a.times else [dur * (i + .5) / a.n for i in range(a.n)]
W = a.cell; Hc = round(W * (y1 - y0) / (x1 - x0))
cols = min(len(times), 4); rows = math.ceil(len(times) / cols)
sheet = Image.new("RGB", (cols * W, rows * Hc), "white"); dr = ImageDraw.Draw(sheet)
for i, t in enumerate(times):
    s = I.surf(x1 - x0, y1 - y0); c = cairo.Context(s)
    c.set_source_rgb(.93, .95, .97); c.paint(); c.translate(-x0, -y0)
    c.new_path(); c.rectangle(x0, 1000, x1 - x0, 400); c.set_source_rgb(.8, .85, .8); c.fill()
    rigs = {}
    m = fn(t)
    MV.play(c, m, rigs, t)
    for who, rig in rigs.items():
        f = rig.get("face", rig.get("yaw", 0)) or 0
        if rig.get("arms"):
            hs = MQ.elbow_backward(rig["arms"], f if isinstance(f, (int, float)) else 0, rig.get("h", hb))
            if hs: print(f"t={t:.2f} {who} ELBOW_BACKWARD {hs}")
    im = I.to_pil(s).convert("RGB").resize((W, Hc))
    sheet.paste(im, ((i % cols) * W, (i // cols) * Hc))
    dr.text(((i % cols) * W + 6, (i // cols) * Hc + 4), f"{t:.2f}", fill="black")
out = HERE / "out" / "v2c" / f"ft_{a.name}{'_L' if d < 0 else ''}.jpg"
sheet.save(out, quality=88); print(out)

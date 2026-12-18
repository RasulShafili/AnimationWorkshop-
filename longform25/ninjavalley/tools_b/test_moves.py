"""Test renders for nv_moves: per move a 960x540 clip out/moves/<name>.mp4, a motion strip out/moves/<name>_strip.png
(8 frames, 1600 px), motionqa (numeric owner-error checks) + move checks (planted feet world-locked, grips on target).
    python3 tools_b/test_moves.py [name ...] [--both]      (--both = also the mirrored facing, d=-1)
Report: out/moves/report.txt ; sheet of all moves: out/moves/moves_sheet.png (python3 tools_b/test_moves.py --sheet)."""
import math
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "ifn"))
import cairo                                   # noqa: E402
from PIL import Image, ImageDraw, ImageFont   # noqa: E402
import cast as CA                              # noqa: E402
import ifnlib as I                             # noqa: E402
import camera as CM                            # noqa: E402
import motionqa as MQ                          # noqa: E402
import nv_moves as MV                          # noqa: E402

OUT = HERE / "out" / "moves"
OUT.mkdir(parents=True, exist_ok=True)
FPS = 30
# name: (stage, x, floor, h-scale, camera (cx, cy, z) for d=+1)
CFG = {   # name: (stage, x, floor, h-scale, camera (dx, dy, frac): cx = x + dx·h, cy = floor − dy·h, Ben = frac of frame h)
    "fight_stance": (5, 1100, 1150, 1., (.2, .45, .72)),
    "petal_catch": (2, 1050, 1150, 1., (.2, .55, .62)),
    "bamboo_jump": (3, 900, 1150, 1., (.5, .75, .48)),
    "water_run": (4, 500, 1100, .8, (1.4, .9, .30)),
    "waterfall_split": (5, 900, 1150, 1., (.4, .6, .55)),
    "wall_run": (5, 500, 1250, .55, (1.0, 1.9, .20)),
    "catch_person": (5, 1000, 1200, 1., (.2, 1.0, .40)),
    "dodgeball_catch": (4, 1000, 1150, 1., (.5, .45, .55)),
    "block_and_fall": (5, 900, 1150, 1., (.45, .45, .55)),
    "lantern_run": (5, 350, 1250, .62, (1.6, 1.3, .25)),
    "gate_push": (5, 900, 1150, 1., (.1, .5, .55)),
    "hair_cut": (3, 1200, 1150, 1., (-.1, .45, .62)),
    "falls_in_pond": (1, 1150, 1050, 1., (-.2, .4, .50)),
    "training_pushup": (3, 900, 1150, 1., (.4, .2, .62)),
    "meditate": (5, 1200, 1150, 1., (0., .35, .80)),
    # Jun moves: h = Jun's height (hk = Jun / Ben stage-1 height)
    "jun_lean": (1, 1100, 1150, .728, (.1, .55, .70)),
    "jun_point": (1, 1000, 1150, .728, (.5, .55, .70)),
    "jun_spin": (1, 1100, 1150, .728, (.1, .55, .70)),
    "jun_strike": (1, 1000, 1150, .728, (.4, .6, .62)),
    "jun_block": (1, 1100, 1150, .728, (.1, .6, .62)),
    "jun_sweep": (1, 1000, 1150, .728, (.2, .5, .62)),
    "jun_haircut": (5, 900, 1150, .728, (.4, .55, .55)),
}


def background(c, floor):
    g = cairo.LinearGradient(0, 0, 0, 1350)
    g.add_color_stop_rgb(0, *I.C("fde8e4")); g.add_color_stop_rgb(.7, *I.C("f8d3dc")); g.add_color_stop_rgb(1, *I.C("f1c0cc"))
    c.rectangle(-2000, -2000, 7000, 6000); c.set_source(g); c.fill()
    c.rectangle(-2000, floor, 7000, 2000); c.set_source_rgb(*I.C("e7c9a8")); c.fill()
    for i in range(-20, 60):                         # world-locked floor ticks: show any foot slide
        c.new_path(); c.move_to(i * 60, floor + 4); c.line_to(i * 60 - 14, floor + 30)
        c.set_source_rgba(*I.C("b89772"), .7); c.set_line_width(3); c.stroke()


def render(name, d=1, stride=1, video=True, stage=None, strip=True):
    stage0, x, floor, hk, cam = CFG[name]
    stage = stage or stage0
    fn = MV.MOVES[name]
    h = CA.height("BEN", stage) * hk
    if d < 0:                                        # mirror the layout around the world centre
        x = 2400 - x
    cx, cy, z = x + d * cam[0] * h, floor - cam[1] * h, 1080 * cam[2] / h
    N = int(MV.DUR[name] * FPS)
    shot = NS(id=f"{name}{'' if d > 0 else '_L'}", start=0, stop=N, stage="test", action=name,
              line=dict(id=name, who=None))
    recs, issues, frames = [], [], []
    prev = {}
    ff = None
    if video:
        vid = OUT / f"{shot.id}.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "960x540",
                               "-r", str(FPS), "-i", "-", "-pix_fmt", "yuv420p", "-crf", "20", str(vid)],
                              stdin=subprocess.PIPE)
    for fr in range(0, N, stride):
        t = fr / FPS
        sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1920, 1080); c = cairo.Context(sf)
        MQ.begin(fr, shot)
        c.save()
        CM.apply(c, dict(cx=cx, cy=cy, z=z))
        background(c, floor)
        m = fn(t, x, floor, h, d=d, stage=stage)
        rigs = {}
        MV.play(c, m, rigs, t)
        c.restore()
        rec = MQ.end()
        recs.append(rec)
        # ---- move checks (world px)
        for who, feet in m["planted"].items():
            for lab, pt in feet.items():
                a = rigs[who]["ankles"].get(lab)
                if a is None:
                    continue
                err = math.dist(a, pt)
                if err > 2.0:
                    issues.append((fr, "PLANT_OFF", who, lab, round(err, 1)))
                key = (who, lab)
                if key in prev and prev[key][0] == fr - stride and math.dist(prev[key][1], pt) > 1.0:
                    issues.append((fr, "PLANT_SLIDE", who, lab, round(math.dist(prev[key][1], pt), 1)))
                prev[key] = (fr, pt)
        for who, hands in m["grip"].items():
            hh = rigs[who].get("h", h)
            for lab, pt in hands.items():
                hp = rigs[who]["hands"].get(lab)
                if hp is not None and math.dist(hp, pt) > .05 * hh:
                    issues.append((fr, "GRIP_OFF", who, lab, round(math.dist(hp, pt) / hh, 3)))
        im = Image.frombuffer("RGBA", (1920, 1080), bytes(sf.get_data()), "raw", "BGRA", 0, 1).convert("RGB")
        small = im.resize((960, 540), Image.LANCZOS)
        frames.append((fr, small))
        if ff:
            ff.stdin.write(small.tobytes())
    if ff:
        ff.stdin.close(); ff.wait()
    cfg = NS(LEADS={"BEN", "LEO", "MOM", "OMAR", "MAYA", "ROSIE", "JUN"}, AIR_ACTIONS=set(), WAIVE={}, HERO_COL=None,
             ELBOW_BACKWARD=True)
    hits = MQ.analyse([r for r in recs if r], [shot], cfg, stride=stride, fps=FPS)
    if not strip:
        return shot.id, hits, issues, frames
    # strip: 8 frames evenly
    pick = [frames[round(i * (len(frames) - 1) / 7)] for i in range(8)]
    strip = Image.new("RGB", (1600, 450), "white")
    dr = ImageDraw.Draw(strip)
    for i, (fr, im) in enumerate(pick):
        strip.paste(im.resize((400, 225), Image.LANCZOS), ((i % 4) * 400, (i // 4) * 225))
        dr.text(((i % 4) * 400 + 6, (i // 4) * 225 + 4), f"{shot.id} f{fr} {fr / FPS:.2f}s", fill=(60, 20, 40))
    strip.save(OUT / f"{shot.id}_strip.png")
    return shot.id, hits, issues, frames


def summarize(sid, hits, issues):
    lines = []
    for hdict in hits:
        lines.append(f"  MQ S{hdict['sev']} {hdict['check']} {hdict['who']} f{hdict['frames'][0]}-{hdict['frames'][1]}"
                     f" n={hdict['n']} worst f{hdict['worst_frame']}: {hdict['detail']}")
    agg = {}
    for fr, code, who, lab, v in issues:
        k = (code, who, lab)
        a = agg.setdefault(k, [fr, fr, v, 0]); a[1] = fr; a[2] = max(a[2], v); a[3] += 1
    for (code, who, lab), (f0, f1, v, n) in agg.items():
        lines.append(f"  MV {code} {who}.{lab} f{f0}-{f1} n={n} max={v}")
    return f"{sid}: {'OK' if not lines else str(len(lines)) + ' hits'}\n" + "\n".join(lines)


def sheet(picks):
    """picks: [(name, PIL frame)] → moves_sheet.png, 4 columns × 400 px."""
    cols = 4; rows = math.ceil(len(picks) / cols)
    sh = Image.new("RGB", (1600, rows * 240), "white")
    dr = ImageDraw.Draw(sh)
    for i, (name, im) in enumerate(picks):
        x, y = (i % cols) * 400, (i // cols) * 240
        sh.paste(im.resize((400, 225), Image.LANCZOS), (x, y))
        dr.text((x + 6, y + 226), name, fill=(40, 20, 30))
    sh.save(OUT / "moves_sheet.png")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or list(CFG)
    both = "--both" in sys.argv
    MQ.install(None)
    rep = []
    picks = []
    for nm in names:
        for d in ((1, -1) if both else (1,)):
            sid, hits, issues, frames = render(nm, d)
            s = summarize(sid, hits, issues)
            print(s, flush=True)
            rep.append(s)
            if d > 0:
                picks.append((nm, frames[int(len(frames) * .55)][1]))
    with open(OUT / ("report.txt" if not args else "report_partial.txt"), "w") as fh:
        fh.write("\n".join(rep) + "\n")
    if not args:
        sheet(picks)

"""v2 (owner 2026-12-18 'arms fold backward'): every move at stage 1 and 5, both facings, with ELBOW_BACKWARD on
every 2nd frame. Sheet out/moves/v2_sheet.png (row = move: s1 R, s1 L, s5 R, s5 L; frame = worst elbow hit, else the
pose peak at 55 %), parts v2_sheet_{1,2,3}.png for full-size viewing, report out/moves/v2_report.txt.
    python3 tools_b/v2_sheet.py [move ...]"""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_moves as TM
from PIL import Image, ImageDraw
TM.MQ.install(None)
names = sys.argv[1:] or list(TM.CFG)
rows, rep = [], []
for nm in names:
    cells = []
    for st in (1, 5):
        for d in (1, -1):
            sid, hits, issues, frames = TM.render(nm, d, stride=2, video=False, stage=st, strip=False)
            eb = [h for h in hits if h["check"] in ("ELBOW_BACKWARD", "ELBOW")]
            fr = dict(frames)
            pick = eb[0]["worst_frame"] if eb else frames[int(len(frames) * .55)][0]
            im = fr.get(pick) or frames[int(len(frames) * .55)][1]
            cells.append((f"{nm} s{st} {'R' if d > 0 else 'L'} f{pick}" + (" ELBOW!" if eb else ""), im))
            rep.append(f"[s{st}] " + TM.summarize(sid, hits, issues))
            print(rep[-1].splitlines()[0], len(eb), flush=True)
    rows.append(cells)
W, Hc = 400, 240
def mk(rr, fn):
    sh = Image.new("RGB", (4 * W, len(rr) * Hc), "white"); dr = ImageDraw.Draw(sh)
    for j, cells in enumerate(rr):
        for i, (lab, im) in enumerate(cells):
            sh.paste(im.resize((W, 225), Image.LANCZOS), (i * W, j * Hc))
            dr.text((i * W + 6, j * Hc + 226), lab, fill=(180, 0, 0) if "!" in lab else (40, 20, 30))
    sh.save(TM.OUT / fn)
if len(names) == len(TM.CFG):
    mk(rows, "v2_sheet.png")
    for k in range((len(rows) + 4) // 5):
        mk(rows[k * 5:(k + 1) * 5], f"v2_sheet_{k + 1}.png")
    (TM.OUT / "v2_report.txt").write_text("\n".join(rep) + "\n")
else:
    mk(rows, "v2_sheet_partial.png" if not names[0].startswith("jun") else "v2_jun.png"); (TM.OUT / "v2_report_partial.txt").write_text("\n".join(rep) + "\n")

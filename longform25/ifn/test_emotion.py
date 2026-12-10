"""Sprint step 4 test: emotion arc strip + every hand prop → out/emotion_props_test.jpg"""
import os, sys, cairo
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import ifnlib as I, acting as A, emotion as E
from ifnlib import Ch, draw_char
from PIL import Image, ImageDraw, ImageFont
OWEN = Ch("OWEN", "2f7de1", hair_col="69452f"); H = 329
keys = [(0, "neutral"), (.5, "shock"), (1.2, "sad"), (2.0, "cry"), (3.0, "laughcry")]
tiles = []
def tile(fn, label):
    sf = I.surf(420, 480); c = cairo.Context(sf); c.set_source_rgb(*I.C("e9eef3")); c.paint()
    fn(c); tiles.append((label, I.to_pil(sf).convert("RGB")))
for t in (.2, .47, .5, .56, .62, .9, 1.2, 1.5, 2.3, 3.2):
    tile(lambda c, t=t: draw_char(c, OWEN, 210, 450, H, A.merge(A.talk(t, 1, .2), E.arc(t, keys)), t),
         f"t={t} {E.arc(t, keys)['emo']} b={E.arc(t, keys).get('blink', 0):.1f}")
P = [("hammer", A.hammer_overhead(0., 1), "r", 0.), ("cash", A.offer(1), "r", .2), ("bill", A.offer(1), "r", 0.),
     ("coin", A.offer(1, -.6, .30), "r", 0.), ("cup", A.offer(1, -.5, .25), "r", 0.),
     ("necklace", A.offer(1, -.62, .34), "r", 0.), ("notice", A.offer(1, -.6, .30), "r", 0.),
     ("jar", A.offer(1, -.5, .28), "r", 0.), ("bell", A.offer(1, -.7, .3), "r", 0.),
     ("calculator", A.offer(1, -.55, .28), "r", 0.), ("phone_flat", A.offer(1, -.6, .28), "r", 0.)]
for kind, pose, side, ang in P:
    def f(c, kind=kind, pose=pose, side=side, ang=ang):
        r = draw_char(c, OWEN, 190, 450, H, A.merge(pose, emo="smile"), .3)
        E.held(c, OWEN, r, side, kind, H, ang)
    tile(f, kind)
cols = 7; tw, th = 210, 240
S = Image.new("RGB", (cols * (tw + 6) + 6, ((len(tiles) + cols - 1) // cols) * (th + 26) + 6), "#1c1c22")
d = ImageDraw.Draw(S); fnt = ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/NunitoHeavy.ttf"), 14)
for i, (n, im) in enumerate(tiles):
    r, cc = divmod(i, cols); x, y = 6 + cc * (tw + 6), 6 + r * (th + 26)
    S.paste(im.resize((tw, th), Image.LANCZOS), (x, y)); d.text((x + 3, y + th + 4), n, fill="#fff", font=fnt)
S.save(f"{D}/out/emotion_props_test.jpg", quality=90); print(S.size)

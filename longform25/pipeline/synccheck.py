"""Does the picture do it when the sound says it? python3 longform25/pipeline/synccheck.py FILM_FOLDER OUT.jpg c02_n3:bank:.1 c06_n6:jumps ...
One row per sound moment (line id : spoken word : shift), frames at -0.2 / 0 / +0.2 / +0.6 s, from the rendered frames (seconds, no drawing).
The film's audio_cfg needs at(line, word). Look at 8 rows per sheet: contact sounds belong on the frame where things touch."""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.abspath(sys.argv[1])]
from PIL import Image, ImageDraw
from filmkit import film
F, out, ev = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:]
film.load(F)
import audio_cfg as a
W, H = 390, 219
o = Image.new('RGB', (4*W, len(ev)*(H+14)), 'white'); d = ImageDraw.Draw(o)
for r, e in enumerate(ev):
    k, w, s = (e.split(':') + ['0'])[:3]; t = a.at(k, w) + float(s)
    for i, x in enumerate((-.2, 0, .2, .6)):
        o.paste(Image.open(f'{F}/out/frames/{int((t+x)*30):05d}.jpg').convert('RGB').resize((W, H)), (i*W, r*(H+14)+14))
        d.text((i*W+2, r*(H+14)+1), f'{k} {w} {t+x:.2f} ({x:+.1f})', fill='black')
o.save(out, quality=85); print(out, o.size)

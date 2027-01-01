"""python3 sc_placesB_test.py NAME  -> assets/placesB_NAME.jpg (1600 px). One sheet per place: all states with two people."""
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path[:0] = [str(H.parent / 'pipeline'), str(H)]
import cairo
from PIL import Image
from filmkit.lib import K, M, SL, A
import sc_placesB as B
import importlib


def who(n, alt):
    return n if n in K.CAST else alt


try: import sc_people
except Exception as e: print('sc_people', e)
MILO, JUNO, MOM = who('MILO', 'LROSIE'), who('JUNO', 'JUNE'), 'MOM'
TEACH, KEEPER, DRIVER, BARBER, MAYOR = (who(a, b) for a, b in (('TEACHER', 'TEACHER'), ('GOALKEEPER', 'TANK'), ('DRIVER', 'COP'), ('BARBER', 'KAI'), ('MAYOR', 'DAD')))


def picture(stage, people=(), crop=None, size=(800, 450), t=1.3, **o):
    """people: (who, move, mark or seat name, d[, pose])"""
    lay = SL.layers(stage)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 2400, 1350); c = cairo.Context(s)
    im = lay['far'].convert('RGBA'); im.alpha_composite(lay['mid'])
    q = [(y, 1, fn) for y, fn in B.parts(stage, t, **o)] + [(y, 0, lambda c, p=p: paste(c, p)) for y, p in lay['fronts']]
    m = SL.marks(stage)
    for who_, move, at, d, *pose in people:
        over = pose[0] if pose else {}
        if at == 'BED':
            a = B.bed_pose(stage, who_); q.append((B.cam_of(stage).zy(B.BED['z'] - .5), 1, lambda c, a=a, w=who_, mv=move: M.draw(c, mv, w, t=t, **a)))
        elif at in m['seats']:
            a = A.on_seat(SL, stage, at, who_, d)
            wear = dict(view='back') if m['seat_face'][at] == 'back' else None
            q.append((m['seat_floors'][at] + 1, 1, lambda c, a=a, w=who_, mv=move, ov=over, we=wear: M.draw(c, mv, w, t=t, over=ov, wear=we, **a)))
        else:
            x, y = m['stand'][at] if isinstance(at, str) else at
            q.append((y, 1, lambda c, x=x, y=y, w=who_, mv=move, ov=over, d=d: M.draw(c, mv, w, x, y, t, d, SL.ppm(stage, y) / K.PPM, over=ov)))
    if o.get('lift'):
        def holds(c):                                            # round hand on the lifted hem
            x, y = m['stand']['keeper']; k = SL.ppm(stage, y) / K.PPM; d = 1 if 'behind' in stage else -1
            M.draw(c, 'idle', KEEPER, x, y, t, d, k, p=A.touch(M.pose('idle', t, d, KEEPER), KEEPER, x, y, k, **{'r' if d > 0 else 'l': B.net_hand(stage, o['lift'])}), over=dict(emo='smile', fx={'sweat'}))
        q.append((m['stand']['keeper'][1], 1, holds))
    if 'driver' in stage:
        def drive(c):
            a = A.on_seat(SL, stage, 'driver', DRIVER, 1); x, f = M.seated_at('sit', DRIVER, *a['seat'][:2], 1, a['scale']); l, r = B.wheel_hands(stage)
            M.draw(c, 'sit', DRIVER, t=t, p=A.touch(M.pose('sit', t, 1, DRIVER), DRIVER, x, f, a['scale'], l=l, r=r), over=dict(emo='scared', fx={'sweat'}), **a)
        q.append((m['seat_floors']['driver'] + 1, 1, drive))
    for y, k, fn in sorted(q, key=lambda e: (e[0], e[1])): fn(c)
    paste(c, lay['near'])
    s.flush()
    im.alpha_composite(Image.frombuffer('RGBa', (2400, 1350), bytes(s.get_data()), 'raw', 'BGRa', s.get_stride(), 1).convert('RGBA'))
    cx, cy, w = B.views[stage_key(stage)][crop] if isinstance(crop, str) else crop or (1200, 675, 2400)
    h = w * 9 / 16
    x0, y0 = min(max(cx - w / 2, 0), 2400 - w), min(max(cy - h / 2, 0), 1350 - h)
    return im.convert('RGB').resize(size, Image.LANCZOS, (x0, y0, x0 + w, y0 + h))


def stage_key(stage):
    n, _, v = SL.parse(stage)[:3]
    return f'{n}+{v}' if f'{n}+{v}' in B.views else n


def paste(c, im):
    from filmkit.lib import _surface
    q = _surface(im)
    if q: c.set_source_surface(*q); c.paint()


def sheet(name, pics, cols=2, save=True):
    w, h = (1600 // cols, 900 // cols)
    out = Image.new('RGB', (1600, h * ((len(pics) + cols - 1) // cols)), 'white')
    for i, p in enumerate(pics):
        a, k = p if isinstance(p, tuple) else (p, {})
        out.paste(picture(size=(w, h), stage=a, **k), (i % cols * w, i // cols * h))
    (H / 'assets').mkdir(exist_ok=True)
    out.save(H / f'assets/placesB_{name}.jpg', quality=88)


BEN = lambda mv, at, d=1, **p: ('BEN', mv, at, d, p)
SHEETS = dict(
    canteen=[('sc_canteen', dict(people=[BEN('sofa', 'far3', emo='smile')], mood='polite', plate='far3')),
             ('sc_canteen', dict(people=[BEN('sofa', 'far3', emo='shock', mouth=.2), (JUNO, 'idle', 'behind_r', -1)], mood='flat', plate='far3')),
             ('sc_canteen', dict(people=[BEN('sit', 'own_seat', 1, emo='happy')], mood='normal', table=True, own=True)),
             ('sc_canteen+high', dict(people=[BEN('sofa', 'far3', emo='sad')], mood='none', plate='far3')),
             ('sc_canteen', dict(people=[BEN('sofa', 'far3', emo='surprise'), (JUNO, 'sofa', 'far4', -1)], mood='polite', plate='far3', crop='pair')),
             ('sc_canteen', dict(people=[BEN('sofa', 'far3')], mood='polite', crop='crowd')),
             ('sc_canteen', dict(people=[], mood='flat', crop='flat')),
             ('sc_canteen+low', dict(people=[BEN('sofa', 'far3', emo='sad'), (TEACH, 'run_scared', 'window', 1)], mood='polite', window_open=1, plate='far3'))],
    **{'class': [('sc_class', dict(people=[BEN('sofa', 'ben', emo='neutral', blink=1, face_roll=.25), (TEACH, 'offer', 'teacher', 1)], grade='A')),
           ('sc_class', dict(people=[BEN('sofa', 'ben', emo='laugh'), (JUNO, 'sofa', 'juno', -1)], crop='pair')),
           ('sc_class', dict(people=[BEN('sofa', 'ben', emo='happy'), (JUNO, 'sofa', 'juno', -1)], mood='normal', grade='D', crop='medium')),
           ('sc_class', dict(mood='flat', crop='crowd')), ('sc_class:dusk', dict(mood='none', people=[BEN('idle', 'center'), (TEACH, 'idle', 'board', -1)])),
           ('sc_class+low', dict(people=[BEN('sofa', 'ben')]))]},
    pitch=[('sc_pitch', dict(people=[BEN('cheer', 'ben')], lift=1, roll=.5, mood='polite')),
           ('sc_pitch+behind', dict(people=[BEN('cheer', 'ben')], lift=1, roll=.45)),
           ('sc_pitch:dusk', dict(people=[BEN('idle', 'ben'), (JUNO, 'kick', 'run', 1)], roll=.3)), ('sc_pitch+low', dict(people=[BEN('idle', 'ben'), (KEEPER, 'block', 'keeper_mid', -1)], roll=.2))],
    bus=[('sc_bus', dict(people=[BEN('sofa', 'r1b', emo='happy')], humming=1)), ('sc_bus', dict(people=[BEN('sofa', 'r1b', emo='happy')], full=True, free=('r1b',))),
         ('sc_bus+driver', dict(people=[BEN('idle', 'entry', -1, emo='happy')], humming=1)), ('sc_bus+driver', dict(people=[BEN('idle', 'entry', -1)], crop='pair')),
         ('sc_bus:dusk', dict(mood='none')), ('sc_bus', dict(crop='last', people=[]))],
    barber=[('sc_barber', dict(turn=0, people=[BEN('sofa', 'chair', emo='surprise'), (BARBER, 'offer', 'barber', 1)], hair=.3)),
            ('sc_barber', dict(turn=1.57, door=1, people=[BEN('sit', 'chair', 1, emo='surprise')])), ('sc_barber', dict(turn=3.1, door=.3, crop='medium')), ('sc_barber', dict(turn=.8, crop='medium', seconds='9')),
            ('sc_barber:dusk', dict(turn=5.2, people=[BEN('idle', 'center')])), ('sc_barber', dict(crop='door', door=.6))],
    fish=[('sc_fish', dict(people=[BEN('wave', 'ben'), (JUNO, 'idle', 'juno', 1), (BARBER, 'idle', 'hide', -1)], bigfish=1, wave=1, crowd=6)),
          ('sc_fish', dict(people=[(BARBER, 'idle', 'hide', -1)], bigfish=1, wave=2, crop='fish')), ('sc_fish', dict(people=[BEN('idle', 'ben'), (MAYOR, 'wave', 'seller', -1)], crowd=8, mood='normal')),
          ('sc_fish:dusk', dict(people=[BEN('idle', 'ben'), (JUNO, 'idle', 'juno', -1)], crop='medium'))],
    bedroom=[('sc_bedroom:dusk', dict(string=1, people=[BEN('sofa', 'bed', emo='happy'), (MILO, 'kneel', 'milo', -1)])), ('sc_bedroom:night', dict(string=1, quilt=True, milo=MILO, people=[('BEN', 'sleep', 'BED', 1)])),
             ('sc_bedroom:sunrise', dict(people=[BEN('sofa', 'bed', emo='happy')])), ('sc_bedroom', dict(nails=3, people=[BEN('idle', 'center')])),
             ('sc_bedroom:dusk+wardrobe', dict(people=[BEN('push', 'center')], nails=0)), ('sc_bedroom:night+barricaded', dict(party=1, people=[BEN('sofa', 'bed2', emo='sad')])),
             ('sc_bedroom:night+gap', dict(people=[BEN('idle', 'center'), ], peek=1)), ('sc_bedroom+low', dict(string=1))],
    kitchen=[('sc_kitchen:dusk', dict(water=True, people=[(MOM, 'idle', 'sink', 1), BEN('idle', 'ben', 1, emo='sad')])), ('sc_kitchen', dict(steam=True, cereal=True, people=[BEN('sit', 'chair_ben', 1, emo='happy'), (MILO, 'sit', 'chair_milo', -1)])),
             ('sc_kitchen:night', dict(people=[(MOM, 'idle', 'center', -1)])), ('sc_kitchen', dict(crop='window'))],
)
def near_sheet():
    out = Image.new('RGB', (1600, 1800))
    for i, n in enumerate(('canteen', 'class', 'pitch', 'bus', 'barber', 'fish', 'bedroom:dusk', 'kitchen')):
        im = picture('sc_' + n, size=(1920, 1080), crop='medium', people=[] if n != 'canteen' else [BEN('sofa', 'far3', emo='smile')]).convert('RGBA')
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080); B.foreground(cairo.Context(s), 'sc_' + n, side='lr'[i % 2]); s.flush()
        im.alpha_composite(Image.frombuffer('RGBa', (1920, 1080), bytes(s.get_data()), 'raw', 'BGRa', s.get_stride(), 1).convert('RGBA'))
        out.paste(im.convert('RGB').resize((800, 450), Image.LANCZOS), (i % 2 * 800, i // 2 * 450))
    out.save(H / 'assets/placesB_near.jpg', quality=88)


if __name__ == '__main__':
    for n in sys.argv[1:]:                                  # NAME = whole sheet; NAME:2,5 = only these pictures, large, to /tmp/scpb_NAME.jpg
        n, _, pick = n.partition(':')
        if n == 'near': near_sheet()
        elif pick:
            ps = [SHEETS[n][int(i)] for i in pick.split(',')]
            out = Image.new('RGB', (1280, 720 * len(ps)))
            for i, p in enumerate(ps): out.paste(picture(p[0], size=(1280, 720), **p[1]), (0, 720 * i))
            out.save(f'/tmp/scpb_{n}.jpg', quality=88)
        else: sheet(n, SHEETS[n])
        print('ok', n, flush=True)

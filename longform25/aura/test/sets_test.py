import sys; sys.path.insert(0, "..")
from sets import *
t = 1.3
# 1 kitchen
bg = bake(kitchen); cam = Cam(1150, 700, 1.0); sf, c = frame_start(bg, cam)
draw_char(c, MOM, 760, 1110, None, dict(face=1, expr="shock", la=(.5, -1.1), ra=(1.2, 1.4)), t)
draw_char(c, SIS, 1720, 1120, None, dict(face=-1, expr="shock"), t)
aura_fx(c, 1250, 1130, 360, t); draw_char(c, MAX, 1250, 1130, None, dict(face=-1, expr="smug", mouth="smile", ra=(.12, .08), la=(.9, 1.1)), t)
c.restore(); dust(c, t); vignette(c); panel(c, 1390, 50, [("AURA", "∞", "c6ff4a"), ("TIME", "7:02 AM", "ffd24a")])
tag(c, 560, 260, "SLOW MOTION ✓"); caption(c, ["Why", "is", "there", "slow", "motion"], "slow"); sf.write_to_png("../out/set_kitchen.png")
# 2 hallway
bg = bake(hallway); cam = Cam(1200, 720, 1.0); sf, c = frame_start(bg, cam)
for k, (x, f, e) in enumerate(((560, 1, "shock"), (720, 1, "happy"), (1700, -1, "shock"), (1860, -1, "raised"))):
    draw_char(c, extra(k + 1), x, 1100 + (k % 2) * 10, None, dict(face=f, expr=e, la=(.3, .2) if k % 2 else HIPS), t)
aura_fx(c, 1200, 1140, 370, t); draw_char(c, MAX, 1200, 1140, None, walk_pose(130, 1, 370, ra=POCKET, la=POCKET, expr="neutral"), t)
c.restore(); dust(c, t); vignette(c); panel(c, 1390, 50, [("AURA", "∞", "c6ff4a"), ("FANS", "312", "ffd24a")])
tag(c, 640, 600, "+1000 AURA", "c6ff4a"); caption(c, ["like", "you", "are", "a", "river."], "river"); sf.write_to_png("../out/set_hallway.png")
# 3 gym duel
bg = bake(gym); cam = Cam(1200, 760, 1.05); sf, c = frame_start(bg, cam)
draw_char(c, KAI, 820, 1150, None, dict(face=1, expr="smug", mouth="grin", la=POCKET, ra=(2.4, .6)), t)
aura_fx(c, 1600, 1150, 360, t, .6); draw_char(c, MAX, 1600, 1150, None, dict(face=-1, expr="neutral", mouth="line"), t)
c.restore(); dust(c, t); vignette(c); panel(c, 60, 50, [("KAI", "+5,000", "ffd24a"), ("YOU", "∞", "c6ff4a")])
big_word(c, 960, 300, "AURA DUEL", "ff5a5a"); caption(c, ["He", "does", "a", "backflip."], "backflip"); sf.write_to_png("../out/set_gym.png")

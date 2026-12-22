# (first frame, end frame, fn(t in shot, q 0..1, global time)); cuts are those of rankzero c01
FIRE = (1.06, .98, .92)


def s1(t, q, g):                                              # fifty thousand people run
    sx, sy = shake(g, 5)
    f = camera("bg_stadium", g, 1. + .10 * q, sx, 30 - 40 * q + sy, warp=16)
    f = glow(f, W / 2, 330, 620, (255, 120, 30), .16 + .05 * math.sin(g * 9))
    k = int(t * 7.5)
    for i, (x, h, sp, fl) in enumerate(((560, 300, .5, False), (1380, 320, .6, True))):
        p = "run_a" if (k + i) % 2 else "run_b"; s = 1 + sp * q
        f = put(f, p, "run_a", x + (x - 960) * .4 * q, 900 + 60 * q - 8 * ((k + i) % 2), h, scale=s, anchor=1., flip=fl, light=(.92, .78, .72))
    p = "run_a" if k % 2 else "run_b"; s = 1.0 + .75 * q
    f = put(f, p, "run_a", 960 + 30 * math.sin(t), 1075 + 330 * q - 14 * (k % 2), 560, scale=s, anchor=1.)
    f = embers(f, g, 90)
    return grade(f, g)


def s2(t, q, g):                                              # one kid walks into it
    f = camera("bg_stadium", g, 1.02 + .13 * q, 0, 10 * q, warp=17)
    f = glow(f, W / 2, 420, 560, (255, 130, 40), .22)
    k = int(t * 6) % 4; p = ("ben_back_a", "ben_back_b", "ben_back_c", "ben_back_b")[k]
    f = put(f, p, "ben_back_a", 960, 1040 - 30 * q - (7 if k % 2 else 0), 720, scale=1 - .13 * q, anchor=1.)
    return grade(embers(f, g, 80, wind=-40), g)


def s3(t, q, g):                                              # "You."
    f = camera("bg_ground", g, 1.25 + .06 * q, 0, -60, warp=18) * .8
    e = ease(t / .22); p = "ben_face_b" if t < .10 or .62 < t < .74 else "ben_face_a"
    if .66 < t < .71: p = "ben_face_c"
    f = put(f, p, "ben_face_a", 960, 590 + 6 * math.sin(t * 2.4), 980, scale=1.32 - .22 * e + .06 * q)
    if t < .5: f = speed(f, g, 960, 480, 1 - t / .5)
    return grade(embers(f, g, 60, size=7), g)


STEP = .46


def ring(f, cx, cy, r, g, a=1.):
    """flat ring on the ground: cool dark inside, a burning edge outside."""
    X, Y = grid(); d = np.hypot((X - cx), (Y - cy) * 3.4)
    ins = np.clip((r - d) / 26, 0, 1)[..., None] * a; f = f * (1 - ins * .45) + np.array((38, 36, 58), np.float32) * ins * .45
    e = np.exp(-((d - r) / 13) ** 2)[..., None] * a + np.exp(-((d - r) / 70) ** 2)[..., None] * .35 * a
    return f + e * np.array((255, 190, 90), np.float32)


def flames(f, t, cx, cy, r, seed=0, n=16, h=150, dying=0.):
    """drawn flame clumps round the ring (3-drawing cycle on twos), far ones first; they stand outside the ring only."""
    rnd = np.random.default_rng(seed).random((n, 4)); L = []
    for i, (a, b, c, e) in enumerate(rnd):
        th = (i + .5 * a) / n * math.tau; rr = r * (1.12 + .32 * b); L.append((cy + math.sin(th) * rr / 3.4, cx + math.cos(th) * rr, c, i))
    k = int(t * 12)
    for y, x, c, i in sorted(L):
        p = "flame_out" if dying > .5 else "flame_" + "abc"[(k + i) % 3]
        hh = h * (.7 + .5 * c) * (.75 + .45 * (y - cy + r / 3.4) / (2 * r / 3.4))
        f = put(f, p, "flame_a", x, y + 8, hh, anchor=1., flip=i % 2 == 1)
    return f


def s4(t, q, g):                                              # everywhere you step, the flames just stop
    hit = t > STEP; u = t - STEP; e = ease(u / .28) if hit else 0
    jx, jy = shake(g, 14 * max(0, 1 - u / .3)) if hit else (0, 0)
    f = camera("bg_ground", g, 1.02 + .05 * q, jx, jy, warp=16)
    cx, cy, r = 960, 930, 90 + 720 * e
    f = flames(f, g, cx, cy, r if hit else 170, seed=5, n=16, h=210)
    if hit: f = ring(f, cx, cy, r, g)
    f = put(f, "shoe_b" if hit else "shoe_a", "shoe_a", 960 + jx, 1010 + jy - (0 if hit else 40 * (1 - ease(t / STEP))), 1130, anchor=1.)
    if hit and u < .35: f = speed(f, g, 960, 930, 1 - u / .35, inner=.7)
    return grade(embers(f, g, 50), g)


def s4b(t, q, g):                                             # the flames die at his circle, from behind
    f = camera("bg_stadium", g, 1.12 + .05 * q, 0, 40, warp=17); cx, cy, r = 960, 930, 700
    f = flames(f, g, cx, cy, r, seed=9, n=20, h=120); f = ring(f, cx, cy, r, g)
    k = int(t * 6) % 4; p = ("ben_back_a", "ben_back_b", "ben_back_c", "ben_back_b")[k]
    f = put(f, p, "ben_back_a", 960, 965 - (6 if k % 2 else 0), 560, scale=1 - .05 * q, anchor=1.)
    return grade(embers(f, g, 80, wind=30), g)


def s5(t, q, g):                                              # twenty metres up, a boy is screaming
    f = camera("bg_eye", g, 1.02 + .10 * q, 0, 0, roll=.10 * t - .15, warp=20)
    p = "blaze_b" if t > 1.45 and int(t * 10) % 5 != 0 else "blaze_a"; v = 5 if t > 1.45 else 0; sx, sy = shake(g, v)
    s = .74 + .10 * q if t < 1.6 else 1.02 + .10 * q                # cut-in on "screaming"
    f = put(f, p, "blaze_a", 960 + 24 * math.sin(t * 1.7) + sx, (540 if t < 1.6 else 700) + 22 * math.sin(t * 2.3) + sy, 900, rot=.09 * math.sin(t * 1.9), scale=s)
    if t > 1.6: f = speed(f, g, 960, 420, .7)
    return grade(embers(f, g, 90, up=330), g)


def s6(t, q, g):                                              # only your little sister could lift you there
    f = camera("bg_edge", g, 1.04 + .06 * q, -70 + 140 * q, 0, warp=18)
    e = ease(t / .7); x = -300 + 1050 * e + 60 * q; y = 560 + 16 * math.sin(t * 2.6)
    for i in range(16):                                       # pink light trail behind her
        f = glow(f, x - 210 - i * 55, y + 60 + 12 * math.sin(g * 5 - i * .6), 46 - i * 1.6, (255, 90, 170), .5 * (1 - i / 16))
    f = put(f, "rosie_a" if int(t * 12) % 23 else "rosie_b", "rosie_a", x, y, 760, rot=.03 * math.sin(t * 2), scale=.95 + .05 * q)
    if t < .7: f = speed(f, g, W, 540, .6 * (1 - e), inner=.6)
    return grade(embers(f, g, 70, wind=-60), g)


def s7(t, q, g):                                              # and she can't fly near you
    f = camera("bg_edge", g, 1.10, 60, -90 + 200 * ease((t - .7) / 1.4), warp=18); on = t < .62
    if on: f = glow(f, 900, 540, 420, (255, 90, 170), .32 * (1 if int(t * 15) % 4 else .3)); p, y, r = "rosie_b", 540, 0
    else: u = t - .62; p, y, r = "rosie_fall", 540 + 60 * u + 210 * u * u, .22 * u
    f = put(f, p, "rosie_a" if on else "rosie_fall", 900, y, 780, rot=r)
    if .62 < t < 1.: f = speed(f, g, 900, 540, 1 - (t - .62) / .38)
    return grade(embers(f, g, 60), g)


def s8(t, q, g):                                              # you're ranked zero
    z = 1.02 + .10 * ease(q); f = camera("bg_board", g, z, 0, 0, warp=0)
    im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); big = ImageFont.truetype(str(FONT), 230); sm = ImageFont.truetype(str(FONT), 84)
    flick = 1 if t > .5 or int(t * 15) % 3 else .15
    d.text((960, BOARD_Y - 120), "BEN", font=sm, fill=255, anchor="mm"); d.text((960, BOARD_Y + 45), "RANK 0", font=big, fill=255, anchor="mm")
    im = im.transform((W, H), Image.AFFINE, (1 / z, 0, 960 - 960 / z, 0, 1 / z, 540 - 540 / z), 2); m = np.asarray(im).astype(np.float32) / 255
    gl = np.asarray(im.resize((480, 270), 1).filter(ImageFilter.GaussianBlur(9)).resize((W, H), 2)).astype(np.float32) / 255
    scan = .82 + .18 * (np.arange(H) // 3 % 2)[:, None]
    f = f * (1 - m[..., None] * flick) + (m * scan)[..., None] * np.array((90, 255, 250), np.float32) * flick + gl[..., None] * np.array((0, 190, 220), np.float32) * flick
    return grade(f, g, flick=0)


def s9(t, q, g):                                              # best school for heroes in the world
    f = camera("bg_board", g, 1.35, 0, 60, warp=0); f = np.asarray(Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7))).astype(np.float32) * .8
    im = Image.new("L", (W, H)); ImageDraw.Draw(im).text((500, 400), "RANK 0", font=ImageFont.truetype(str(FONT), 230), fill=255, anchor="mm")
    for r_, a_ in ((6, 1.), (40, .9)): f = f + np.asarray(im.filter(ImageFilter.GaussianBlur(r_))).astype(np.float32)[..., None] / 255 * np.array((60, 230, 235), np.float32) * a_
    p = "ben_smug_b" if .9 < t < 1.02 or 1.95 < t < 2.05 else "ben_smug_a"
    f = put(f, p, "ben_smug_a", 1370, 1150 + 5 * math.sin(t * 2.2), 1000, scale=1.0 + .05 * q, anchor=1.)
    return grade(f, g, flick=0)


BOARD_Y = 455
SHOTS = [(0, 131, s1), (131, 182, s2), (182, 230, s3), (230, 278, s4), (278, 341, s4b), (341, 437, s5), (437, 503, s6), (503, 567, s7), (567, 615, s8), (615, 695, s9)]

"""Motion calibration clip (5 s, 1920x1080, 30 fps): push-in camera, blinks, talking mouth, bubble with words on cue,
then the power disc turns a cardboard box into a gold chest. → out/test_clip.mp4 + out/clip_strip.png"""
import os, sys, math, cairo, subprocess
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
from ifnlib import *
from test_track import track_set

OUT = os.path.join(os.path.dirname(__file__), "out"); FPS = 30; N = 150
HERO = Ch("HERO", "e7bc27", laces="d9a441")
FRIEND = Ch("FRIEND", "c85047", hair="beanie", hair_col="3a4f8a")
WORDS = [(.4, "Wait,"), (.75, "what"), (1.0, "is"), (1.15, "in"), (1.3, "the"), (1.5, "box?")]   # word start times (s)
BG = None


def box_old(c): rrect(c, 905, 850, 150, 110, 6); fill_line(c, C("b88a5a"), 3); c.new_path(); c.move_to(905, 880); c.line_to(1055, 880); c.set_source_rgb(*C("9a6e44")); c.set_line_width(3); c.stroke()


def box_new(c):
    rrect(c, 895, 840, 170, 125, 14); fill_line(c, C("e8b84a"), 3, C("a8781a"))
    rrect(c, 895, 840, 170, 38, 14); fill_line(c, C("f2cf6a"), 3, C("a8781a"))
    for j in range(4): c.new_path(); c.arc(925 + j * 37, 915, 10, 0, 7); c.set_source_rgb(.55, .85, 1); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(2); c.stroke()


def frame(k):
    t = k / FPS
    sf = from_pil(BG); c = cairo.Context(sf)
    z, cx, cy = push_cam(k, N, rate=.035, cx=960, cy=620)
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)
    # mouth: talking 0.4–1.9 s, 4-frame open/close period
    talk = .4 <= t <= 1.9; mo = (.5 + .5 * math.sin(k * 2 * math.pi / 4)) if talk else 0.
    blink_hero = 1. if k in (52, 53, 54) else .5 if k in (51, 55) else 0.
    blink_fr = 1. if k in (97, 98, 99) else .5 if k in (96, 100) else 0.
    fired = 60
    look_box = k > fired - 8
    draw_char(c, FRIEND, 560, 980, 640, {"face": .7, "look": (.9, .6 if look_box else 0), "mouth": mo, "blink": blink_fr,
                                        "emo": "shock" if k > fired + 14 else "neutral", "ra": (.5, .3) if k < fired else (-.2, -.1)})
    draw_char(c, HERO, 1400, 985, 650, {"face": -.6, "look": (-.8, .5 if look_box else 0), "blink": blink_hero,
                                       "emo": "smile" if k > fired + 20 else "neutral",
                                       "la": (-.9 + .9 * ease((k - fired + 10) / 8), -.3) if fired - 10 <= k < fired + 6 else (-.05, 0)})
    if k < fired: box_old(c)
    else: power_disc(c, 980, 905, k - fired, box_new, box_old, s=.55)
    if fired + 4 <= k < fired + 40: sparkles(c, 980, 880, k - fired, spread=110)
    if 12 <= k < fired - 6:                                                    # bubble during the line, leaves at the "cut"
        shown = sum(1 for ws, _ in WORDS if t >= ws)
        bubble(c, " ".join(w for _, w in WORDS), shown, 700, 290, (600, 395), k - 12, size=40)
    return vignette(to_pil(sf).convert("RGB"), .85)


def main():
    global BG
    bg = surf(W, H); track_set(cairo.Context(bg)); BG = to_pil(bg).convert("RGB").filter(ImageFilter.GaussianBlur(2.2))
    os.makedirs(os.path.join(OUT, "clip"), exist_ok=True)
    for k in range(N): frame(k).save(os.path.join(OUT, "clip", f"{k:04d}.png"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(OUT, "clip", "%04d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", os.path.join(OUT, "test_clip.mp4")], check=True)
    ks = [0, 20, 40, 55, 62, 66, 72, 100]
    st = Image.new("RGB", (480 * 4, 270 * 2))
    for i, k in enumerate(ks): st.paste(Image.open(os.path.join(OUT, "clip", f"{k:04d}.png")).resize((480, 270)), ((i % 4) * 480, (i // 4) * 270))
    st.save(os.path.join(OUT, "clip_strip.png"))


if __name__ == "__main__": main()

"""Camera grammar for the IFNation engine (engine sprint step 3, 2026-12-10).

World = sets_kit world (2400×1350). Output frame 1920×1080. A camera is a dict
{cx, cy, z, rot} = world point at frame centre, zoom (output px per world px), roll in radians.

GRAMMAR (house rules; also in story-longform SKILL §5b):
- Shot sizes by how tall the character (height Hs) is on screen:  WIDE ≤ .35 of frame height, FULL ≈ .75 (feet in),
  MEDIUM = waist up, MCU = chest up, CU = head fills a third, ECU = eyes. Eyes sit on the upper third line.
- Look room: put the face 1/3 from the side it looks AWAY from (facing right → face at x = 1/3).
- Mix per scene: wide 25 %, medium 40 %, CU 12 %, insert 10–15 %, OTS 10 %, Dutch ≤ 3 % (climax only).
- Open a scene WIDE (where are we), go closer as emotion rises, CU on the line that hurts, cut back WIDE for a
  reveal / scale gag. Reaction cut: after a big line cut to the LISTENER's MCU/CU for 0.8–1.5 s.
- 180° rule: in a two-person scene keep A on the left, B on the right for every angle (OTS included).
- Every shot moves: default slow push 3 %/s; emotional line push 6–8 %/s; reveal = pull out; impact = shake .25 s;
  tension = slow handheld drift. Never a dead static frame.
- Time jump / place change: whip pan (blur 6 frames) or match cut, never a title card.
"""
import math
import cairo
from PIL import Image, ImageFilter

OW, OH = 1920, 1080
WW, WH = 2400, 1350
SIZES = {"wide": .32, "full": .70, "medium": 1.35, "mcu": 1.9, "cu": 2.4, "ecu": 4.0}
# world y of the point that sits on the upper-third line, as a fraction of Hs above the floor
EYE = .87


def cam(cx, cy, z, rot=0.):
    return {"cx": cx, "cy": cy, "z": z, "rot": rot}


def clamp_cam(k, ww=WW, wh=WH):
    """Keep the frame inside the world (rotation adds a small safety zoom)."""
    k = dict(k)
    z = max(k["z"], OW / ww, OH / wh) * (1 + 1.2 * abs(k.get("rot", 0.)))
    k["z"] = z
    hw, hh = OW / 2 / z, OH / 2 / z
    k["cx"] = min(max(k["cx"], hw), ww - hw)
    k["cy"] = min(max(k["cy"], hh), wh - hh)
    return k


def frame(x, floor, Hs, size="medium", face=0, rot=0.):
    """Frame one character standing at (x, floor) with height Hs. face: +1 looks right, -1 left, 0 centre."""
    z = SIZES[size] * OH / Hs
    if size == "wide":
        return cam(x, floor - .45 * Hs, z, rot)
    if size == "full":
        return headroom(cam(x, floor - .5 * Hs, z, rot), floor, Hs)
    eye_y = floor - EYE * Hs
    cy = eye_y + OH / 6 / z                       # eyes on upper third
    cx = x + face * OW / 6 / z                    # look room in front of the face
    return cam(cx, cy, z, rot)


def headroom(k, floor, Hs, margin=.06):
    """Push the frame up so the head top (floor - Hs) is at least margin·OH below the frame top."""
    top = floor - 1.02 * Hs
    lim = k["cy"] - OH / 2 / k["z"] + margin * OH / k["z"]
    if top < lim:
        k = dict(k, cy=k["cy"] - (lim - top))
    return k


def frame_head(head, Hs, size="mcu", face=0, rot=0.):
    """Frame from the rig's real head centre (draw_char(...)["head"]) — use for SITTING/kneeling/lying people."""
    hx, hy = head[0], head[1]
    return frame(hx, hy + .85 * Hs, Hs, size, face, rot)


def two_shot(xa, xb, floor, Hs, size="medium", rot=0., Hb=None):
    """Two characters (A left, B right) in one frame; Hs/Hb = their heights (framed on the taller one).
    Zooms out if they don't fit."""
    Ht = max(Hs, Hb or Hs)
    k = frame((xa + xb) / 2, floor, Ht, size, 0, rot)
    need = abs(xb - xa) + 1.1 * Ht * .45          # both bodies + margin
    k["z"] = min(k["z"], OW * .9 / need)
    if size == "full":
        k["cy"] = floor - .5 * Ht
    elif size != "wide":
        k["cy"] = floor - EYE * Ht + OH / 6 / k["z"]
    return headroom(k, floor, Ht)


def ots(listener_x, speaker_x, floor, Hs, size="mcu"):
    """Over-the-shoulder on the speaker; listener's shoulder fills the near edge (blur it: fg_blur)."""
    d = 1 if speaker_x > listener_x else -1
    k = frame(speaker_x, floor, Hs, size, -d)
    k["cx"] = speaker_x - d * OW * .12 / k["z"]
    return k


def insert(x, y, w):
    """Close insert on a prop/paper/screen: world box of width w centred at (x, y)."""
    return cam(x, y, OW * .8 / w)


def lerp_cam(a, b, k):
    e = k * k * (3 - 2 * k)
    out = {n: a[n] + (b[n] - a[n]) * e for n in ("cx", "cy", "z")}
    out["rot"] = a.get("rot", 0.) + (b.get("rot", 0.) - a.get("rot", 0.)) * e
    return out


def push(k0, t, dur, rate=.03):
    """Slow push-in (rate = zoom gain per second), eased over the shot."""
    e = min(1., t / max(dur, 1e-6)); e = e * e * (3 - 2 * e)
    return dict(k0, z=k0["z"] * (1 + rate * dur * e))


def pull(k0, t, dur, rate=.05):
    e = min(1., t / max(dur, 1e-6)); e = e * e * (3 - 2 * e)
    return dict(k0, z=k0["z"] / (1 + rate * dur * e))


def shake(k0, t, t_hit, amp=18., dur=.25, seed=1):
    """Impact shake in output px, decaying over dur seconds after t_hit."""
    u = t - t_hit
    if u < 0 or u > dur:
        return k0
    a = amp * (1 - u / dur) ** 2 / k0["z"]
    return dict(k0, cx=k0["cx"] + a * math.sin(71 * u + seed), cy=k0["cy"] + a * math.cos(53 * u + 2 * seed))


def handheld(k0, t, amp=4., seed=0):
    """Gentle drift for tension scenes (output px)."""
    a = amp / k0["z"]
    return dict(k0, cx=k0["cx"] + a * (math.sin(.7 * t + seed) + .5 * math.sin(1.9 * t + 2 * seed)),
                cy=k0["cy"] + a * .6 * math.sin(1.1 * t + 3 * seed))


def apply(c, k):
    """Set a cairo context (OW×OH surface) so world drawing lands through camera k."""
    k = clamp_cam(k)
    c.translate(OW / 2, OH / 2)
    if k.get("rot"):
        c.rotate(k["rot"])
    c.scale(k["z"], k["z"])
    c.translate(-k["cx"], -k["cy"])
    return k


def world_to_screen(k, x, y):
    k = clamp_cam(k)
    dx, dy = (x - k["cx"]) * k["z"], (y - k["cy"]) * k["z"]
    r = k.get("rot", 0.)
    return OW / 2 + dx * math.cos(r) - dy * math.sin(r), OH / 2 + dx * math.sin(r) + dy * math.cos(r)


def depth_blur(size):
    """Background blur σ (output px) for a shot size, per SKILL §5."""
    return {"wide": 0, "full": 1, "medium": 2, "mcu": 6, "cu": 10, "ecu": 13}.get(size, 2)


def render_shot(set_img, k, draw_cast, size="medium", fg=None):
    """set_img: PIL world image (sets_kit.bake). draw_cast(c): draws cast/props in world coords.
    fg(c): optional foreground (OTS shoulder) drawn sharp then blurred σ 18. Returns PIL RGB 1920×1080."""
    import ifnlib as I
    k = clamp_cam(k)
    bg = set_img.convert("RGB")
    s = depth_blur(size) / k["z"]
    if s > .3:
        bg = bg.filter(ImageFilter.GaussianBlur(s))
    sf = I.surf(OW, OH); c = cairo.Context(sf)
    c.save(); apply(c, k)
    c.set_source_surface(I.from_pil(bg.convert("RGBA"))); c.paint()
    draw_cast(c)
    c.restore()
    out = I.to_pil(sf).convert("RGB")
    if fg:
        fs = I.surf(OW, OH); fc = cairo.Context(fs); apply(fc, k); fg(fc)
        layer = I.to_pil(fs).filter(ImageFilter.GaussianBlur(18))
        out.paste(layer, (0, 0), layer)
    return out

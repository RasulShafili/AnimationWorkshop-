"""gatekit — gates that STAND ON THE GROUND, swing on HINGES and can be WALKED THROUGH by depth.

Owner rule (2026-12-19, ninjavalley v3 E7): "the gate opening and placement has been a problem in ALL our videos".
Every gate/door in a film is drawn with this kit (or follows the same rules):
  1. GROUND: the opening's bottom edge = the floor line behind it (`base`); posts are planted `plant` px below the
     base, with a contact shadow and an optional mound (snow / grass) round their feet. Never a rectangle floating on
     a wall or hedge.
  2. HINGE: a leaf only ROTATES about its hinge post: the free edge moves along cos(angle) and its top/bottom follow
     the perspective of its depth (toward the viewer: taller + its bottom drops below the base; away: shorter + its
     bottom rises). Never slide or scale a leaf.
  3. OPENING: what is seen through the opening (light, the other world) is clipped to the opening and has its own
     floor strip at the bottom, so it reads as a passage, not a picture.
  4. WALK THROUGH: a character going through walks on the gate's centre line, the feet's y goes from the front floor
     to `base` (the threshold) and beyond (`behind`, y < base, smaller by depth). While behind the plane, the posts,
     the wall/hedge around the opening and the leaf are drawn AGAIN over the character (`occlude`), so he is seen only
     through the opening. A character never crosses in front of a post at the threshold.
All coordinates are world px (cairo user space of the painter).

    G = Gate(1388, 1556, base=975, top=770, hinge="left")
    G.posts(c, "6e5446"); G.leaf(c, angle=1.1)            # angle: 0 shut, + swung AWAY, - swung TOWARD the viewer
    x, y, s, behind = G.walk_through(u, y_front=1080, s_front=.8, horizon=868)
    ... draw character at (x, y, s) ...
    if behind: G.occlude(c, redraw_background)           # e.g. lambda cc: KT.set_picture(cc, stage, 0, 0, W, H)
"""
import math

import cairo


def _rgb(col):
    col = col.lstrip("#")
    return tuple(int(col[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _dark(col, k=.35):
    r, g, b = _rgb(col)
    return "%02x%02x%02x" % tuple(int(255 * v * (1 - k)) for v in (r, g, b))


class Gate:
    def __init__(self, x0, x1, base, top, hinge="left", post_w=26, post_over=36, plant=10, eye_y=None, persp=5.0):
        """x0..x1 opening edges, base = floor line of the opening (threshold), top = top of the opening.
        hinge 'left' | 'right' | 'both' (two leaves). eye_y = horizon (default: 45 % up the opening).
        persp = distance of the camera in leaf widths (smaller = stronger perspective on the swinging leaf)."""
        self.x0, self.x1, self.base, self.top = x0, x1, base, top
        self.hinge, self.post_w, self.post_over, self.plant = hinge, post_w, post_over, plant
        self.eye_y = eye_y if eye_y is not None else base - .45 * (base - top)
        self.persp = persp

    # ------------------------------------------------------------------ geometry
    @property
    def cx(self):
        return (self.x0 + self.x1) / 2

    @property
    def width(self):
        return self.x1 - self.x0

    def leaf_quad(self, angle, side="left"):
        """4 corners (hinge top, free top, free bottom, hinge bottom) of a leaf rotated by `angle` about its hinge.
        side = which post carries the hinge. The leaf spans the whole opening (one leaf) or half of it ('both')."""
        W = self.width / (2 if self.hinge == "both" else 1)
        hx = self.x0 if side == "left" else self.x1
        sg = 1 if side == "left" else -1
        dx = W * math.cos(angle)
        depth = W * math.sin(angle)                      # + away from the viewer
        k = 1 / (1 + depth / (self.persp * W))           # perspective scale of the free edge
        fx = hx + sg * dx * k
        ft = self.eye_y + (self.top - self.eye_y) * k
        fb = self.eye_y + (self.base - self.eye_y) * k
        return [(hx, self.top), (fx, ft), (fx, fb), (hx, self.base)]

    # ------------------------------------------------------------------ drawing
    def contact_shadow(self, c, x, w, a=.35):
        """Soft dark ellipse on the floor line (post feet, leaf bottom, a character's feet at the threshold)."""
        g = cairo.RadialGradient(x, self.base + 2, 0, x, self.base + 2, w)
        g.add_color_stop_rgba(0, 0, 0, 0, a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.save(); c.translate(x, self.base + 2); c.scale(1, .22); c.translate(-x, -(self.base + 2))
        c.new_path(); c.arc(x, self.base + 2, w, 0, math.tau); c.set_source(g); c.fill()
        c.restore()

    def opening(self, c, paint):
        """Clip to the opening and call paint(c) (light, the other world …), then a floor strip at the bottom."""
        c.save(); c.rectangle(self.x0, self.top, self.width, self.base - self.top); c.clip()
        paint(c)
        c.restore()

    def floor_strip(self, c, col, h=None, a=.85):
        """The ground seen THROUGH the opening (other side), fading up: makes the opening read as a passage."""
        h = h or .08 * (self.base - self.top)
        r, g_, b = _rgb(col)
        g = cairo.LinearGradient(0, self.base - h, 0, self.base)
        g.add_color_stop_rgba(0, r, g_, b, 0); g.add_color_stop_rgba(1, r, g_, b, a)
        c.save(); c.rectangle(self.x0, self.base - h, self.width, h); c.set_source(g); c.fill(); c.restore()

    def posts(self, c, col, outline=None, cap=None, mound=None, lintel=False):
        """Posts planted in the floor: from post_over px above the top to `plant` px below the base, contact shadow,
        optional cap (snow), mound round the foot (snow/grass colour), optional lintel beam."""
        outline = outline or _dark(col, .45)
        for px in (self.x0 - self.post_w / 2, self.x1 + self.post_w / 2):
            self.contact_shadow(c, px, self.post_w * 1.6, .45)
            y0, y1 = self.top - self.post_over, self.base + self.plant
            c.new_path(); c.rectangle(px - self.post_w / 2, y0, self.post_w, y1 - y0)
            c.set_source_rgb(*_rgb(col)); c.fill_preserve()
            c.set_source_rgb(*_rgb(outline)); c.set_line_width(3); c.stroke()
            c.new_path(); c.rectangle(px + self.post_w * .18, y0 + 4, self.post_w * .14, y1 - y0 - 8)
            c.set_source_rgba(1, 1, 1, .12); c.fill()                                   # lit edge
            if cap:
                c.save(); c.translate(px, y0); c.scale(1, .38)
                c.new_path(); c.arc(0, 0, self.post_w * .72, 0, math.tau); c.restore()
                c.set_source_rgb(*_rgb(cap)); c.fill()
            if mound:
                c.save(); c.translate(px, self.base + self.plant * .6); c.scale(1, .32)
                c.new_path(); c.arc(0, 0, self.post_w * 1.15, math.pi, math.tau); c.close_path(); c.restore()
                c.set_source_rgb(*_rgb(mound)); c.fill()
        if lintel:
            y = self.top - self.post_over
            c.new_path(); c.rectangle(self.x0 - self.post_w * 1.6, y - 16, self.width + self.post_w * 3.2, 18)
            c.set_source_rgb(*_rgb(col)); c.fill_preserve()
            c.set_source_rgb(*_rgb(outline)); c.set_line_width(3); c.stroke()

    def leaf(self, c, angle, col="8a6a55", side=None, planks=4, line_col=None, snow=None, brace=True):
        """Draw one leaf (or both for hinge='both', mirrored angle) rotated about its hinge."""
        sides = (["left", "right"] if self.hinge == "both" else [side or self.hinge])
        line_col = line_col or _dark(col, .3)
        for sd in sides:
            q = self.leaf_quad(angle, sd)
            (ht, ft, fb, hb) = q
            c.new_path(); c.move_to(*ht)
            for p in (ft, fb, hb):
                c.line_to(*p)
            c.close_path(); c.set_source_rgb(*_rgb(col)); c.fill_preserve()
            c.set_source_rgb(*_rgb(_dark(col, .45))); c.set_line_width(2.5); c.stroke()
            lerp = lambda a, b, u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            for j in range(1, planks):                                   # plank seams follow the perspective
                u = j / planks
                a_, b_ = lerp(ht, ft, u), lerp(hb, fb, u)
                c.new_path(); c.move_to(a_[0], a_[1] + 3); c.line_to(b_[0], b_[1] - 3)
                c.set_source_rgb(*_rgb(line_col)); c.set_line_width(2); c.stroke()
            if brace:                                                    # Z brace: two rails + a diagonal
                for v in (.12, .82):
                    a_, b_ = lerp(ht, hb, v), lerp(ft, fb, v)
                    c.new_path(); c.move_to(*a_); c.line_to(*b_)
                    c.set_source_rgb(*_rgb(line_col)); c.set_line_width(6); c.stroke()
                a_, b_ = lerp(ht, hb, .80), lerp(ft, fb, .15)
                c.new_path(); c.move_to(*a_); c.line_to(*b_); c.set_line_width(5); c.stroke()
            if snow:
                c.new_path(); c.move_to(ht[0], ht[1] - 2); c.line_to(ft[0], ft[1] - 2)
                c.set_source_rgb(*_rgb(snow)); c.set_line_width(4); c.stroke()
            self.contact_shadow(c, (hb[0] + fb[0]) / 2, abs(fb[0] - hb[0]) * .6 + 6, .25)

    # ------------------------------------------------------------------ walking through
    def walk_through(self, u, y_front, s_front, horizon, y_behind=None, x_front=None):
        """Feet point for a walk through the gate, u 0..1: front floor (y_front) → threshold (base) at u=.7 →
        behind (y_behind, default 1.5 % of the depth further) at u=1. Scale follows the depth to the horizon.
        Returns (x, y, scale, behind)."""
        y_behind = y_behind if y_behind is not None else self.base - .10 * (self.base - horizon)
        x_front = self.cx if x_front is None else x_front
        if u < .7:
            q = u / .7
            y = y_front + (self.base - y_front) * q
            x = x_front + (self.cx - x_front) * q
        else:
            q = (u - .7) / .3
            y = self.base + (y_behind - self.base) * q
            x = self.cx
        s = s_front * (y - horizon) / (y_front - horizon)
        return x, y, s, y < self.base - .5

    def occlude(self, c, redraw, band=None):
        """Redraw everything AROUND the opening over a character who is behind the gate plane: clip = band (x0, y0,
        x1, y1; default the posts + 2 post widths of wall each side, from far above to just below the base) MINUS
        the opening, then redraw(c) paints the background (and the caller draws the leaf again if it is open)."""
        bx0, by0, bx1, by1 = band or (self.x0 - 3 * self.post_w, self.top - 400, self.x1 + 3 * self.post_w,
                                      self.base + self.plant)
        c.save()
        c.new_path(); c.rectangle(bx0, by0, bx1 - bx0, by1 - by0)
        c.rectangle(self.x0, self.top, self.width, self.base - self.top + .5)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        redraw(c)
        c.restore()

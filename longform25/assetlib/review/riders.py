"""Review-only bridge between the mayor cast and IFNation's seated motion rig."""
import math
import sys
from pathlib import Path
from unittest.mock import patch

from assetlib.core import _save
from assetlib.vehicles import bicycle

root = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(root / 'ifn'), str(root / 'mayor')]
import ifnlib as rig
from rcast import MAX, OPERATOR


def cast(source):
    ch = rig.Ch(source.name, 'ffffff', kind=source.kind, extra=source.extra)
    ch.top, ch.pants, ch.shoes = source.top, MAX.pants, MAX.shoes
    return ch


def rider(c, vehicle, x, y, p, d, state):
    bike = vehicle is bicycle
    kid = state.get('size') == 'kid'
    h = p * (1.45 if kid else 1.75)
    ch = cast(MAX if kid else OPERATOR)
    points = vehicle.rider_pose(state)

    def world(point):
        return x + d*p*point[0], y - p*point[1]

    hx, hy = world(points['hip'])
    # IFNation drops the seated hip by .127 H from its standing .36 H.
    floor = hy + (.36 - .127)*h
    yaw = d * 1.04
    far, near = rig._limb_order(yaw)
    reach, ankles = {}, {}
    for i, label in enumerate((near, far)):
        u, v = world(points['hands'][i])
        reach[label] = ((u-hx)/h, (v-floor)/h)
        u, v = world(points['feet'][i])
        ankles[label] = ((u-hx)/h - d*.025, (v-floor)/h - .035)  # curved sneaker sole at centre

    pose = dict(sit=1, motion_yaw=yaw, face=d, face_yaw=d*.53, shrug=-d*.035, lean=d*(.38 if bike else .28),
                emo='smile', look=(d*.5, 0), plant_seated_feet=True,
                reach=reach, ankles=ankles)
    # Use IFNation's two-link IK with cycling leg lengths. The stock seated
    # knees are for chairs. The far shoe must pass behind the down tube.
    leg_shape = rig._leg_shape
    def leg(ctx, index):
        dx, dy = ankles[(near, far)[index]]
        ankle = hx + dx*h, floor + dy*h
        hip = hx + d*(.018 if index else -.018)*h, hy
        knee = rig._joint(hip, ankle, (.208 if bike else .19)*h, d)
        leg_shape(ctx, ch, hip, knee, ankle, h, h*.0042, d, shade=.21*index)

    matrix = c.get_matrix()
    def behind(ctx):
        with _save(ctx):
            ctx.set_matrix(matrix)
            leg(ctx, 1)

    if bike:
        vehicle._draw(c, x, y, p, d, state, behind)
    else:
        behind(c)
        vehicle.draw(c, x, y, p, d, state)

    # Full extension otherwise locks both elbows straight at the bar.
    # Preserve the rig's gravity solver with a little extra reach.
    natural = rig._natural_elbow
    def riding_elbow(shoulder, hand, height, facing, side):
        slack = 1.09 if side*d < 0 else 1.015
        span = math.dist(shoulder, hand)
        return natural(shoulder, hand, max(height, span*slack/.314), facing, side)

    # Clip out the rig's standing floor shadow. Only the review process
    # substitutes the seated leg pass, restoring the shared rig immediately.
    with _save(c), patch.multiple(rig, _leg_shape=lambda *a, **kw: None,
                                  _natural_elbow=riding_elbow):
        c.rectangle(hx-h, hy-h, 2*h, floor-hy+h*.92)
        c.clip()
        result = rig.draw_char(c, ch, hx, floor, h, pose)
    leg(c, 0)
    for label, point in zip((near, far), points['hands']):
        assert math.dist(result['hands'][label], world(point)) < .01

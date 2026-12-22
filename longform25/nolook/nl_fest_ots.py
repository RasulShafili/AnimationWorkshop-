"""No Look: festival+ots, from the stage over the ocean of faces."""
from nl_fest_parts import *
from nl_fest_parts import CR, Z


# =================================================================== festival+ots: from the stage over the ocean of faces
def _hill(z):
    """flat meadow, then the hill, flat again on the crest"""
    if z < 7:
        return 0.
    a = min(z, 78.)
    return .235 * (a - 7) - (.0006 * (a - 7) ** 2)


OTS = HillCam(585, 2.9, 1100, g=_hill)
DECK = 1.2


def _ots_marks():
    return dict(hero=(0, 2.25), left=(-.9, 2.25), right=(.9, 2.25))


@view("nl_fest_ots", OTS, _ots_marks(), floor=[R.box_floor(3.4, 1.5, 2.7)], mark_h=DECK, info="from the stage over the ocean of faces up the hill",
      framings=dict(faces=(1200, 700, 1500), hill=(1200, 560, 1900), row=(1180, 890, 900)))
def ots(L, c, tod):
    """From the stage: thirty thousand faces up the hill. Nobody stands with the back to us."""
    hz = OTS.pt(0, 0, 95)[1]
    sky(L, tod, hz + 30, sun=(940, hz - 95, 66), clouds=[(420, 330, 560, 150), (1420, 300, 420, 110), (2150, 350, 560, 160)])
    meadow(c, 1.2, 95, "7fb05a", "5f9a4c")
    treeline(c, 94, -110, 110, hm=6.5, step=5.)
    f = L.front(OTS.zy(4.5))
    ground_strings(L, "far_strings", 28, [(-26, 29), (-13, 28), (0, 29), (13, 28), (26, 29)], tod, hm=6.4, sag=1.5, per=12)
    ground_strings(L, "strings", 10, [(-9.9, 10), (-3.4, 10.4), (3.4, 10.4), (9.9, 10)], tod, hm=5.6, sag=.9, per=11, seed=2)
    fence(f, 4.1, -9.6, 9.6)
    d = L.front(OTS.pt(0, DECK, 2.75)[1])                             # the edge of the stage: boards, lamp row
    y = OTS.pt(0, DECK, 2.75)[1]
    rect(d, -20, y, W + 40, H - y + 20, "a8704a")
    for i in range(-9, 10):
        line(d, (OTS.pt(i * .42, DECK, 2.75), OTS.pt(i * .42, DECK, 1.7)), "7c4d34", 4)
    rect(d, -20, y - 6, W + 40, 16, "6c4230")
    for xm in (-2.4, -1.45, 1.45, 2.4):                               # foot lamps shine toward the stage: we see their backs
        u, v = OTS.pt(xm, DECK, 2.72); S.box(d, u - 42, v - 52, 84, 50, "4c4645", 12, 3); rect(d, u - 26, v - 40, 52, 8, "6d6663")


Z.SEAS["nl_fest_ots"] = lambda: CR.Sea(OTS, (4.75, 84.), seed=3)
FLEET_OTS = [(250, 250, 14, 0), (560, 170, 9, 1), (820, 285, 17, 2), (1080, 150, 8, 5), (1330, 262, 13, 3), (1590, 175, 9, 4), (2080, 300, 19, 6), (2290, 160, 9, 7), (60, 330, 9, 8), (1760, 330, 8, 9),
             (690, 330, 6, 3), (1210, 330, 6, 0), (1950, 130, 6, 1), (400, 100, 6, 4)]


@live("nl_fest_ots", "sky")
def ots_sky(c, t, o):
    fleet(c, t, FLEET_OTS, o["tod"])

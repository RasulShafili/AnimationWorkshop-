"""Any approved car sunk into the ground (heavy gravity). Draws vehicles/<kind>.py (default sedan, untouched)
through home/heavy_fx.sunk: pit, broken lip, ground cracks. depth_m 0 = parked normally, ~0.9 = up to the windows.
state: depth_m, kind ('sedan'|'suv'|'pickup'|'taxi'|'police_car'...), material ('asphalt'|'concrete'|'grass'),
       pop 0..1 (springs back out: lifts the car above ground_y and adds a dust ring), any car state (colour, view)."""
import importlib
from ..home.heavy_fx import sunk
from ..core import _oval

meta = dict(name="sinking_car", size_m=(4.7, 1.45), views=("side", "3/4"),
            contacts={"windows_depth_m": .9},
            animatable={"depth_m": (0, 1.3), "pop": (0, 1)})


def draw(c, x, ground_y, px_per_m, facing=1, state=None):
    st = dict(state or {})
    kind = st.pop("kind", "sedan")
    depth = float(st.pop("depth_m", .9))
    mat = st.pop("material", "concrete")
    pop = float(st.pop("pop", 0))
    car = importlib.import_module(f"..{kind}", __name__)
    from ..home.heavy_fx import ink_span
    x0, x1 = ink_span(car.draw, x, ground_y, px_per_m, facing, st)
    width = (x1-x0)/px_per_m
    if pop > 0:
        depth = -.25*pop*(1-pop)*4      # brief hop above the ground
        for k in range(8):
            _oval(c, x+(k-3.5)*width*px_per_m*.16, ground_y-.05*px_per_m, .35*px_per_m*pop, .12*px_per_m*pop,
                  "e9e4da%02x" % round(160*(1-pop)))
    if depth < 0:
        car.draw(c, x, ground_y+depth*px_per_m, px_per_m, facing, st)
        return
    sunk(c, x, ground_y, px_per_m, car.draw, depth, None, mat, seed=12, facing=facing, state=st, squash=.16)

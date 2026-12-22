"""Run python3 lp_sets_test.py from lastplace. One small colour / stop / resume render test."""
import lp_sets
import lp_crowd as CR
import lp_world as LP
import lp_sets_arena as arena


def check():
    errors = LP.SL.check(lp_sets.names())
    assert not errors, errors
    for variant in ("", "high"):
        assert len(arena.block_spots(variant)) == 200
    keys = {line.split("|")[2].strip() for line in (LP.HERE / "storyboard.md").read_text().splitlines()
            if line.startswith("| c")}
    for key in keys:
        assert LP.marks(key), key
    clock = LP.Clock([(1, 3)])
    assert clock.wt(1) == clock.wt(2) == clock.wt(3) == 1
    assert clock.wt(3.25) == 1.25 and not clock.stopped(3)
    key = "arena_gate:night"
    scene = LP.Scene(key)
    crowd = CR.Crowd(key, CR.rows(key, (5, 7, 9), -2, 2), seed=6, w0=1)
    def frame(t):
        return LP.picture(scene, t, clock, width=480, dust=0,
                          still=crowd.items(clock.wt(t), clock.stopped(t))).tobytes()
    assert frame(1.5) == frame(2.5)
    assert frame(.5) != frame(3.5)
    assert frame(1.15) != frame(3.15)
    assert LP.bake("sickroom:day").size == (2400, 1350)
    print(len(keys), "storyboard keys, marks, rescue seats, clock, freeze, snaps and bake OK")


if __name__ == "__main__":
    check()

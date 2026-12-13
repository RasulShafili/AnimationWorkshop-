"""Validate the local hybrid plate cache against the shot registry."""
import argparse
import math
from pathlib import Path

from PIL import Image

from bcore import registry
from bplates import OUT, PLATES
from bsh_b import BEATS, metadata, view_at


def missing(root=OUT):
    result = {}
    for name,data in PLATES.items():
        plate = root/name
        if not (plate/"marks.json").is_file():
            result[name] = data["frames"]
            continue
        absent = sum(not path.is_file() or path.stat().st_size == 0
                     for path in (plate/"plate"/f"{f:04d}.png" for f in range(1,data["frames"]+1)))
        if absent:
            result[name] = absent
    return result


def verify():
    shots = [s for s in registry().shots if s.line["id"] in BEATS]
    absent = missing()
    if absent:
        raise RuntimeError(f"Incomplete plate cache: {absent}")
    issue = set(BEATS)-{s.line["id"] for s in shots}
    assert not issue, issue
    maximum = 0
    frames = 0
    moving_sources = 0
    for name, data in PLATES.items():
        meta = metadata(name)
        assert meta["res"] == [1280,720], name
        fmax = data["frames"]
        assert len(meta["frames"]) == fmax, name
        moving_sources += fmax > 1
        for f in range(1,fmax+1):
            path = OUT/name/"plate"/f"{f:04d}.png"
            with Image.open(path) as image:
                assert image.size == (1280,720), path
                image.verify()
            view = view_at(name,f)
            for key, point in meta["frames"][str(f)].items():
                if point["z"] <= 0:
                    continue
                x,y,s,z = view.project(point.get("world",meta["world_marks"].get(key)))
                error = max(math.dist((x,y),(point["x"]*1.5,point["y"]*1.5)),
                            abs(s-point["scale"]*1.5), abs(z-point["z"]))
                maximum = max(maximum,error)
                # Near-camera marks can have large screen coords. They are never drawn.
                if -4000<x<5920 and -4000<y<5080:
                    assert error < .025,(name,f,key,error)
        frames += fmax
    moving_shots = sum(PLATES[s.stage]["frames"]>1 for s in shots)
    print(f"{len(shots)} shots, {moving_shots} moving cuts, {moving_sources} distinct moves")
    print(f"{len(PLATES)} plates, {frames} source frames, 1280×720")
    print(f"Maximum camera/mark projection discrepancy {maximum:.6g} px (includes offscreen marks)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status",action="store_true")
    args = parser.parse_args()
    if args.status:
        outstanding = missing()
        print(f"{len(PLATES)-len(outstanding)}/{len(PLATES)} plates ready, {sum(outstanding.values())} source frames pending")
        print("Remaining", " ".join(f"{k}({n})" for k,n in outstanding.items()))
    else:
        verify()

"""Audit timing and collect dialogue-end and first-stand reference frames."""
import math

from PIL import Image

from timeline import FPS, ROOT
from ycore import I, make_sheet, registry, render_frame
import wave
import ysh_c


def main():
    film = registry()
    assert all(shot.duration >= (1.2 if shot.line["who"] and not shot.dialogue else 1.6)
               for shot in film.shots)
    lines = list(film.lines.values())
    panels = []
    bubble = I.bubble
    seen = []

    def capture(ctx, script, words, *args):
        seen.append((script, words))
        return bubble(ctx, script, words, *args)

    for line in lines:
        with wave.open(str(ROOT / "vo16" / (line["id"]+".wav"))) as stream:
            assert abs(stream.getnframes()/stream.getframerate() - (line["t1"]-line["t0"])) < 1/48000
        if line["who"]:
            frame = math.floor(line["t1"] * FPS) - 1
            assert film.at(frame).line == line
            seen.clear()
            I.bubble = capture
            try:
                image = render_frame(frame)
            finally:
                I.bubble = bubble
            assert seen == [(line["text"], len(line["text"].split()))], (line["id"], seen)
            panels.append((line["id"], image.resize((520, 292), Image.Resampling.LANCZOS)))
            print(f"{line['id']} full bubble at {frame/FPS:.3f}s")

    make_sheet("dialogue_end_real", panels)
    stand = next(start for start, _, word in film.lines["c12_n1"]["words"] if word.lower()=="stand")
    last_seated = math.floor(stand*FPS)
    first_standing = last_seated+1
    stand_shots = [shot for shot in film.shots if shot.stage=="final_tower" and shot.action=="stand"]
    assert len(stand_shots)==1
    actor = ysh_c.B.actor
    standing_frames = []

    def capture_actor(ctx, who, x, floor, pose, **kwargs):
        if who == "LEO" and kwargs.get("mode", "stand") == "stand":
            standing_frames.append(frame)
        return actor(ctx, who, x, floor, pose, **kwargs)

    ysh_c.B.actor = capture_actor
    try:
        reference = []
        for frame in range(stand_shots[0].start, first_standing + 23):
            image = render_frame(frame, qa_preview=frame not in
                                 (last_seated, first_standing, first_standing+22))
            if frame in (last_seated, first_standing, first_standing+22):
                reference.append((str(frame), image.resize((520, 292), Image.Resampling.LANCZOS)))
    finally:
        ysh_c.B.actor = actor
    assert standing_frames == list(range(first_standing, first_standing+23)), standing_frames
    make_sheet("stand_real", reference)
    print(f"Leo's standing rig starts at frame {first_standing} ({first_standing/FPS:.3f}s); word cue {stand:.3f}s")
    print(f"{len(lines)} voice files, {len(panels)} dialogue endings; {len(film.shots)} cuts; "
          f"{film.shots[-1].stop} frames; minimum cut {min(s.duration for s in film.shots):.3f}s")


if __name__ == "__main__":
    main()

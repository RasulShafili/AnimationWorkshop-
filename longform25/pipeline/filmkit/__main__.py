"""python3 -m filmkit <film_dir> <command> [options]      (or: longform25/pipeline/fk <film_dir> <command> ...)

  timeline fake|real [--model base.en]   line/word timing → out/global.json, words.json, env.json
  render  [--force] [--shots P ...] [--dry-run] [--workers N] [--fake-ok] [--no-overview] [--adopt]
                                         incremental render; writes out/shotkeys.json + out/changed.txt
  frames  N [N ...] --to DIR [--png]     render single frames to DIR (proofs, spot checks; no keys touched)
  audio                                  mix + master → out/audio.wav
  assemble                               frames + audio → out/final.mp4
  short                                  vertical short (parked format)
  qa      [--changed] [motionqa_run args: --shots P ... --stride N]   numeric motion QA → out/motionqa.txt
  all                                    render → qa --changed → audio → assemble
  package [--dest DIR] [--force] [--no-copy] [--chapters] [--cfg F]
                                         upload package → ~/Desktop/YouTube_uzun_videolar/<film>/ (see package.py)
Global: --out DIR  use another output folder (reads global.json/env.json there; frames in DIR/frames).
"""
import argparse
import sys



def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) < 2 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    film_dir, cmd, rest = argv[0], argv[1], argv[2:]
    if cmd == "package":            # texts + copies only, no film modules needed
        from . import package
        package.main([film_dir] + rest)
        return
    out = None
    if "--out" in rest and cmd != "qa":
        i = rest.index("--out")
        out = rest[i + 1]
        del rest[i:i + 2]
    from . import film as F
    film = F.load(film_dir, out)

    if cmd == "timeline":
        from . import timeline
        p = argparse.ArgumentParser(prog="filmkit timeline")
        p.add_argument("mode", choices=["fake", "real"])
        p.add_argument("--model", default=None)
        a = p.parse_args(rest)
        timeline.build(film, a.mode, a.model)
    elif cmd == "render":
        from . import render
        p = argparse.ArgumentParser(prog="filmkit render")
        p.add_argument("--force", action="store_true")
        p.add_argument("--shots", nargs="*", default=[])
        p.add_argument("--dry-run", action="store_true")
        p.add_argument("--workers", type=int, default=None)
        p.add_argument("--fake-ok", action="store_true")
        p.add_argument("--no-overview", action="store_true")
        p.add_argument("--adopt", action="store_true")
        a = p.parse_args(rest)
        render.run(a.workers, a.force, a.shots, a.dry_run, a.fake_ok, a.no_overview, a.adopt)
    elif cmd == "frames":
        from . import render
        p = argparse.ArgumentParser(prog="filmkit frames")
        p.add_argument("frames", type=int, nargs="+")
        p.add_argument("--to", required=True)
        p.add_argument("--png", action="store_true")
        a = p.parse_args(rest)
        render.frames_to(a.to, a.frames, a.png)
    elif cmd == "audio":
        from . import audio
        audio.main()
    elif cmd == "assemble":
        from . import assemble
        assemble.main()
    elif cmd == "short":
        from . import short
        short.main()
    elif cmd == "qa":
        from . import qa
        qa.main(rest)
    elif cmd == "all":
        from . import render, qa, audio, assemble
        render.run()
        qa.main(["--changed"])
        audio.main()
        assemble.main()
    else:
        print(__doc__)
        raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    main()

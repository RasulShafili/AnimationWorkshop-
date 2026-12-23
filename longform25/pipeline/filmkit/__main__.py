"""python3 -m filmkit <film_dir> <command> [options]      (or: longform25/pipeline/fk <film_dir> <command> ...)

  finish  [--workers N] [--full-qa] [--all] [--fake-ok]
                                         stale → render → qa → audio (if needed) → assemble → master; stops at the
                                         first problem (exit 1); start it again and it goes on where it stopped
  timeline fake|real [--model base.en]   line/word timing → out/global.json, words.json, env.json
  voice   [--go] [--engine kokoro|eleven] [--paid-ok] [--lines ID ...]
                                         plan of the missing voice files; --go makes them (Kokoro is free, ElevenLabs
                                         needs --paid-ok = the owner said yes) → vo16/<line id>.wav
  stale   [--shots P ...] [--samples 4] [--all]
                                         shots whose frames on disk are not what the code draws now → out/stale.txt
  render  [--shots P ...] [--force] [--dry-run] [--workers N] [--fake-ok] [--no-overview] [--adopt]
                                         changed shots; with --shots ONLY those (id or prefix, always drawn)
  frames  N [N ...] --to DIR [--png]     render single frames to DIR (proofs, spot checks; no keys touched)
  qa      [--pending | --changed | --shots P ...] [--stride N] [--no-fail]
                                         numeric motion QA → out/motionqa.txt; exit 1 when there are hits
  sheet   [--shots P ...] [-n 4|--big|--mid]   frames of every shot + its spoken line → out/sheets/*.jpg (visual QA)
  audio                                  mix + master → out/audio.wav
  assemble                               frames + audio → out/final.mp4 (only changed pieces are encoded)
  master  [--file F]                     check the video: length, frames, freeze, black, silence, loudness + sheet
  all                                    render → qa --changed → audio → assemble   (older; prefer finish)
  short                                  vertical short (parked format)
  package [--dest DIR] [--force] [--no-copy] [--chapters] [--cfg F]
                                         upload package → ~/Desktop/YouTube_uzun_videolar/<film>/ (see package.py)
Global: --out DIR  use another output folder (reads global.json/env.json there; frames in DIR/frames).
Workers: from free RAM and cores; FK_WORKERS=N in the environment is an upper limit.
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
    elif cmd == "voice":
        from . import voice
        p = argparse.ArgumentParser(prog="filmkit voice")
        p.add_argument("--go", action="store_true")
        p.add_argument("--paid-ok", action="store_true")
        p.add_argument("--engine", choices=["kokoro", "eleven"], default=None)
        p.add_argument("--lines", nargs="*", default=[])
        a = p.parse_args(rest)
        voice.main(film, a.go, a.paid_ok, a.engine, a.lines)
    elif cmd == "stale":
        from . import render
        p = argparse.ArgumentParser(prog="filmkit stale")
        p.add_argument("--shots", nargs="*", default=[])
        p.add_argument("--samples", type=int, default=render.SAMPLES)
        p.add_argument("--workers", type=int, default=None)
        p.add_argument("--all", action="store_true")
        a = p.parse_args(rest)
        render.stale(a.shots, a.samples, a.workers, a.all)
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
    elif cmd == "master":
        from . import master
        p = argparse.ArgumentParser(prog="filmkit master")
        p.add_argument("--file", default=None)
        master.main(p.parse_args(rest).file)
    elif cmd == "sheet":
        from . import sheet
        p = argparse.ArgumentParser(prog="filmkit sheet")
        p.add_argument("--shots", nargs="*", default=[])
        p.add_argument("-n", type=int, default=4)
        p.add_argument("--big", action="store_true", help="one page per shot, 4 frames of 800 px")
        p.add_argument("--mid", action="store_true", help="one picture per shot, 40 shots a page (whole film in 6 pages)")
        a = p.parse_args(rest)
        sheet.mids(a.shots) if a.mid else sheet.big(a.shots) if a.big else sheet.main(a.shots, a.n)
    elif cmd == "finish":
        from . import finish
        p = argparse.ArgumentParser(prog="filmkit finish")
        p.add_argument("--workers", type=int, default=None)
        p.add_argument("--full-qa", action="store_true")
        p.add_argument("--all", action="store_true")
        p.add_argument("--fake-ok", action="store_true")
        a = p.parse_args(rest)
        finish.main(a.workers, a.fake_ok, a.full_qa, a.all)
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

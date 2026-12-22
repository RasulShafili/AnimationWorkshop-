"""Voice files for every line: `fk <film> voice` → vo16/<line id>.wav (44.1 kHz mono), ready for `timeline real`.

    fk <film> voice                       plan only: which lines are missing, engine, voice, characters. Nothing is made.
    fk <film> voice --go                  make the missing lines with Kokoro (free, on this machine)
    fk <film> voice --go --paid-ok        also call ElevenLabs. Costs characters: only after the owner said yes.
    fk <film> voice --go --lines c01_n1   make these lines again
film.toml:
    [voice]
    engine = "kokoro"                     # or "eleven"
    speed = 1.0
    [voice.kokoro]                        # speaker → Kokoro voice (N = narrator)
    N = "am_fenrir"
    BEN = "am_puck"
    [voice.eleven]                        # speaker → ElevenLabs voice id (defaults: the house voices below)
lines.py may define TAGS = {line id: "whispering, tense"} (ElevenLabs only) and SAY = {line id: "spoken spelling"}.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from . import film as _film

KOKORO = _film.WORKSHOP / "tools" / "kokoro"
ELEVEN = _film.WORKSHOP / "tools" / "eleven"
HOUSE_KOKORO = {"N": "am_fenrir", "BEN": "am_puck", "OMAR": "bm_fable", "ROSIE": "af_heart"}
# owner's ElevenLabs voices (rankzero 2026-12-22): narrator Eric, BEN/OMAR/ROSIE house voices
HOUSE_ELEVEN = {"N": "cjVigY5qzO86Huf0OWal", "BEN": "7KFuQ6QildjS2Dsxi5Fz", "OMAR": "DcrNEA3xSROuf66LiMhp",
                "ROSIE": "LiBiN3P3jwZbBz8WCrA5"}
TRIM = ("silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.03,areverse,"
        "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse")


def _wav(src, dst):
    """Any sound file → trimmed 44.1 kHz mono 16 bit, renamed into place only when complete."""
    part = dst.with_suffix(".part.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(src), "-af", TRIM, "-ac", "1", "-ar", "44100", "-c:a",
                    "pcm_s16le", str(part)], check=True)
    if part.stat().st_size < 4000:
        raise SystemExit(f"{dst.name}: the voice file is empty")
    part.replace(dst)


def plan(film, engine=None, only=()):
    """[(line id, speaker, spoken text, voice, missing?)]"""
    from . import timeline
    mod = timeline.module(film)
    cfg = film.cfg.get("voice", {})
    engine = engine or cfg.get("engine", "kokoro")
    voices = {**(HOUSE_ELEVEN if engine == "eleven" else HOUSE_KOKORO), **cfg.get(engine, {})}
    ids = {lid for _, lid, _, _ in mod.L}
    if set(only) - ids:
        raise SystemExit(f"no such line: {' '.join(sorted(set(only) - ids))}")
    none = sorted({who for _, _, who, _ in mod.L if who not in voices})
    if none:
        raise SystemExit(f"no {engine} voice for {', '.join(none)}: add them to [voice.{engine}] in film.toml")
    say, folder = getattr(mod, "SAY", {}), film.dir / film.cfg["timeline"]["vo_dir"]
    return engine, [(lid, who, say.get(lid, text), voices[who], lid in only or not only and not (folder / f"{lid}.wav").exists())
                    for _, lid, who, text in mod.L], getattr(mod, "TAGS", {})


def _kokoro(jobs, folder, speed):
    python = KOKORO / ".venv" / "bin" / "python"
    if not python.exists():
        raise SystemExit(f"{python} is missing (see CLAUDE.md, setup)")
    import os
    for voice in dict.fromkeys(j[3] for j in jobs):                # one run per voice: the model loads once
        mine = [j for j in jobs if j[3] == voice]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "v.wav"
            subprocess.run([str(python), str(KOKORO / "say.py"), voice, str(out), *[j[2] for j in mine]], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env={**os.environ, "SPEED": str(speed)})
            for i, (lid, who, *_) in enumerate(mine):
                _wav(out.with_name(f"v_{i}.wav"), folder / f"{lid}.wav")
                print(f"{lid} {who} {voice}", flush=True)


def _eleven(jobs, folder, tags, order):
    sys.path.insert(0, str(ELEVEN))
    from eleven_tts import tts
    used, narr = 0, [j for j in order if j[1] == "N"]
    for lid, who, text, voice, _ in jobs:
        i = next((n for n, j in enumerate(narr) if j[0] == lid), None)          # neighbours keep the narrator's tone
        near = lambda k: narr[k][2] if i is not None and 0 <= k < len(narr) else None
        mp3 = folder.parent / "vo" / "eleven" / f"{lid}.mp3"
        used += tts((f"[{tags[lid]}] " if lid in tags else "") + text, voice, mp3, stability=.5 if who == "N" else .4,
                    prev=near((i or 0) - 1), nxt=near((i or 0) + 1)) or len(text)
        _wav(mp3, folder / f"{lid}.wav")
        print(f"{lid} {who} ok", flush=True)
    print(f"{used} characters used")


def main(film, go=False, paid=False, engine=None, only=()):
    engine, lines, tags = plan(film, engine, only)
    todo = [j for j in lines if j[4]]
    chars = sum(len(j[2]) for j in todo)
    print(f"voice {film.dir.name}: {len(todo)} of {len(lines)} lines to make with {engine}, {chars} characters"
          + (" (paid)" if engine == "eleven" else " (free)"))
    for lid, who, text, voice, _ in todo[:200]:
        print(f"  {lid:10s} {who:8s} {voice:22s} {text[:70]}")
    if not go:
        print("dry run: nothing was made. Add --go" + (" --paid-ok (only after the owner's yes)" if engine == "eleven" else ""))
        return todo
    if engine == "eleven" and not paid:
        raise SystemExit("ElevenLabs costs money: add --paid-ok after the owner said yes")
    folder = film.dir / film.cfg["timeline"]["vo_dir"]
    folder.mkdir(parents=True, exist_ok=True)
    if todo and engine == "eleven":
        _eleven(todo, folder, tags, lines)
    elif todo:
        _kokoro(todo, folder, film.cfg.get("voice", {}).get("speed", 1.0))
    print(f"next: fk {film.dir.name} timeline real")
    return todo

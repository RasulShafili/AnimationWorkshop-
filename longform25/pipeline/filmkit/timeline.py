"""Line and word timing (VO alignment) → out/global.json, words.json, env.json.

fake: words estimated from text length (2.6 words/s), for building shots before voices exist.
real: faster-whisper word timestamps on <film>/<vo_dir>/<line id>.wav (16-bit mono), mouth envelopes for dialogue.
Generalised from hidden/timeline.py; the film's lines.py provides L = [(chapter, line_id, speaker|"N", text), ...].
Legacy shot code may `from timeline import FPS, OUT, ROOT` (alias in film.toml) — these names are bound by `bind()`.
"""
import difflib
import importlib.util
import json
import os
import re
import resource
import subprocess
from pathlib import Path

FPS = 30
OUT = None
ROOT = None


def bind(film):
    global FPS, OUT, ROOT
    FPS, OUT, ROOT = film.fps, film.out, film.dir


def module(film, rel=None):
    path = film.dir / (rel or film.mod["lines"])
    spec = importlib.util.spec_from_file_location(f"filmkit_lines_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lines(film, rel=None):
    return module(film, rel).L


def whisper_python():
    """A python that has faster-whisper: this one, else tools/whisper-venv (found by itself, no PATH tricks)."""
    if importlib.util.find_spec("faster_whisper"):
        return None
    from .film import WORKSHOP
    python = WORKSHOP / "tools" / "whisper-venv" / "bin" / "python3"
    if not python.exists():
        raise SystemExit(f"faster-whisper is missing: no module here and no {python}")
    return str(python)


def _plain(text):
    return re.sub(r"[^a-z0-9 ]", "", text.casefold().replace("-", " ")).split()


def heard(script, local):
    """Share of the script's words that whisper heard, in order (1 = all)."""
    a, b = _plain(script), _plain(" ".join(w for _, _, w in local))
    return sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / max(1, len(a))


def estimated_words(text, start, end):
    words = text.split()
    unit = (end - start) / sum(len(word) + 1 for word in words)
    for word in words:
        stop = start + unit * (len(word) + 1)
        yield [start, stop, word]
        start = stop


def build(film, mode, model_name=None):
    cfg = film.cfg["timeline"]
    model_name = model_name or cfg["whisper"]
    long_after = set(cfg["long_gap_after"])
    model = None
    missing = [lid for _, lid, _, _ in lines(film) if not (film.dir / cfg["vo_dir"] / f"{lid}.wav").exists()]
    if mode == "real" and missing:
        raise SystemExit(f"{len(missing)} voice files missing in {cfg['vo_dir']}/ (fk voice): {' '.join(missing[:12])}")
    limit = resource.getrlimit(resource.RLIMIT_AS)[0]
    if mode == "real" and limit != resource.RLIM_INFINITY and limit < 6e9:
        raise SystemExit("whisper needs more address space than this shell allows: run `timeline real` in a shell without ulimit -v")
    if mode == "real" and (python := whisper_python()):
        env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
        r = subprocess.run([python, "-m", "filmkit", str(film.dir), "timeline", "real", "--model", model_name,
                            "--out", str(film.out)], env=env)
        if r.returncode:
            raise SystemExit("timeline real failed in tools/whisper-venv")
        return
    odd = []
    if mode == "real":
        from faster_whisper import WhisperModel
        import numpy as np
        import wave
        model = WhisperModel(model_name, device="cpu", compute_type="int8", local_files_only=True, cpu_threads=4)

    out_lines, words, envelopes = [], [], {}
    t = float(cfg["lead_in"])
    for chapter, lid, speaker, script in lines(film):
        if model is None:
            duration = .2 + len(script.split()) / 2.6
            local = list(estimated_words(script, 0, duration))
        else:
            voice = film.dir / cfg["vo_dir"] / (lid + ".wav")
            with wave.open(str(voice)) as wf:
                sr = wf.getframerate()
                samples = np.frombuffer(wf.readframes(wf.getnframes()), np.int16)
            duration = len(samples) / sr
            audio16 = np.interp(np.arange(0, len(samples), sr / 16000), np.arange(len(samples)),
                                samples / 32768).astype(np.float32)
            segments, _ = model.transcribe(audio16, language="en", word_timestamps=True, beam_size=2,
                                           condition_on_previous_text=False, initial_prompt=script)
            local = [[w.start, w.end, w.word.strip()] for s in segments for w in s.words]
            nw = len(script.split())
            if len(local) < .8 * nw:                     # prompt-induced glitch: retry without the prompt
                segments, _ = model.transcribe(audio16, language="en", word_timestamps=True, beam_size=5,
                                               condition_on_previous_text=False)
                local = [[w.start, w.end, w.word.strip()] for s in segments for w in s.words]
            if heard(script, local) < .8:
                odd.append((lid, heard(script, local), script, " ".join(w for _, _, w in local)))
            local = local[:nw + 1]                       # drop hallucinated tail words on silence
            if not local:
                raise RuntimeError(f"Whisper returned no words for {lid}")
            if speaker != "N":
                samples = samples.astype(float)
                levels = [float(np.sqrt(np.mean(chunk ** 2)))
                          for chunk in np.array_split(samples, max(1, round(duration * film.fps)))]
                peak = max(levels) or 1
                envelopes[lid] = [round(level / peak, 3) for level in levels]
        out_lines.append(dict(id=lid, ch=chapter, t0=t, t1=t + duration,
                              who=None if speaker == "N" else speaker, text=script,
                              words=[[a + t, b + t, w] for a, b, w in local]))
        words.extend(out_lines[-1]["words"])
        if speaker != "N" and duration < cfg["dialogue_hold"]:     # very short dialogue: hold so the shot can breathe
            t += cfg["dialogue_hold"] - duration
        t += duration + (cfg["long_gap"] if lid in long_after else cfg["gap"])

    film.out.mkdir(parents=True, exist_ok=True)
    for name, payload in (("global", dict(mode=mode, total=t, lines=out_lines)), ("words", words), ("env", envelopes)):
        (film.out / f"{name}.json").write_text(json.dumps(payload, indent=1))
    if mode == "real":
        (film.out / "vo_check.txt").write_text("".join(f"{i} {k:.0%}\n  script: {a}\n  heard:  {b}\n" for i, k, a, b in odd))
        for i, k, a, b in odd:
            print(f"LISTEN {i}: only {k:.0%} of the words were heard. Script: {a[:70]} | heard: {b[:70]}")
    print(f"{mode}: {len(out_lines)} lines, {len(words)} words, {t:.2f}s")

"""Line and word timing (VO alignment) → out/global.json, words.json, env.json.

fake: words estimated from text length (2.6 words/s), for building shots before voices exist.
real: faster-whisper word timestamps on <film>/<vo_dir>/<line id>.wav (16-bit mono), mouth envelopes for dialogue.
Generalised from hidden/timeline.py; the film's lines.py provides L = [(chapter, line_id, speaker|"N", text), ...].
Legacy shot code may `from timeline import FPS, OUT, ROOT` (alias in film.toml) — these names are bound by `bind()`.
"""
import importlib.util
import json

FPS = 30
OUT = None
ROOT = None


def bind(film):
    global FPS, OUT, ROOT
    FPS, OUT, ROOT = film.fps, film.out, film.dir


def lines(film, rel=None):
    path = film.dir / (rel or film.mod["lines"])
    spec = importlib.util.spec_from_file_location(f"filmkit_lines_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.L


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
    print(f"{mode}: {len(out_lines)} lines, {len(words)} words, {t:.2f}s")

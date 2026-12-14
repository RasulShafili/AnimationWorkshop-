"""Build the line and word timing used by the shot registry."""
import argparse
import json
from pathlib import Path

import importlib.util as _u
_sp = _u.spec_from_file_location("lang_lines", Path(__file__).resolve().parent / "lines.py"); _m = _u.module_from_spec(_sp); _sp.loader.exec_module(_m)
L = _m.L

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
FPS = 30


def estimated_words(text, start, end):
    words = text.split()
    unit = (end - start) / sum(len(word) + 1 for word in words)
    for word in words:
        stop = start + unit * (len(word) + 1)
        yield [start, stop, word]
        start = stop


def build(mode, model_name):
    model = None
    if mode == "real":
        from faster_whisper import WhisperModel

        model = WhisperModel(model_name, device="cpu", compute_type="int8", local_files_only=True, cpu_threads=4)
        import wave
        import numpy as np

    lines, words, envelopes = [], [], {}
    t = .15
    for chapter, lid, speaker, script in L:
        if model is None:
            duration = .2 + len(script.split()) / 2.6
            local = list(estimated_words(script, 0, duration))
        else:
            voice = ROOT / "vo16" / (lid + ".wav")
            with wave.open(str(voice)) as wf:
                sr = wf.getframerate()
                samples = np.frombuffer(wf.readframes(wf.getnframes()), np.int16)
            duration = len(samples) / sr
            audio16 = np.interp(np.arange(0, len(samples), sr / 16000), np.arange(len(samples)), samples / 32768).astype(np.float32)
            segments, _ = model.transcribe(audio16, language="en", word_timestamps=True, beam_size=2,
                                           condition_on_previous_text=False,
                                           initial_prompt=script)
            local = [[word.start, word.end, word.word.strip()]
                     for segment in segments for word in segment.words]
            if not local:
                raise RuntimeError(f"Whisper returned no words for {lid}")
            if speaker != "N":
                samples = samples.astype(float)
                levels = [float(np.sqrt(np.mean(chunk ** 2)))
                          for chunk in np.array_split(samples, max(1, round(duration * FPS)))]
                peak = max(levels) or 1
                envelopes[lid] = [round(level / peak, 3) for level in levels]
        lines.append(dict(id=lid, ch=chapter, t0=t, t1=t + duration,
                          who=None if speaker == "N" else speaker, text=script,
                          words=[[a + t, b + t, w] for a, b, w in local]))
        words.extend(lines[-1]["words"])
        t += duration + (.36 if lid in {"c01_n3", "c01_n7", "c02_n4", "c03_n10", "c04_n12", "c05_n5", "c06_d2", "c07_n4", "c08_l1", "c09_l1"} else .18)

    OUT.mkdir(parents=True, exist_ok=True)
    for name, payload in (("global", dict(mode=mode, total=t, lines=lines)),
                          ("words", words), ("env", envelopes)):
        (OUT / f"{name}.json").write_text(json.dumps(payload, indent=1))
    print(f"{mode}: {len(lines)} lines, {len(words)} words, {t:.2f}s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["fake", "real"])
    parser.add_argument("--model", default="base.en")
    args = parser.parse_args()
    build(args.mode, args.model)

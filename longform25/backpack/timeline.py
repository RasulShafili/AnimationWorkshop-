"""Build the line and word timing used by the shot registry."""
import argparse
import json
import os
from pathlib import Path

from lines import L

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out" / os.environ.get("BACKPACK_TIMELINE", "")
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
        missing = [lid for _, lid, _, _ in L if not (ROOT / "vo16" / (lid + ".wav")).is_file()]
        if missing:
            raise FileNotFoundError(f"Waiting for {len(missing)} vo16 clips, beginning with {missing[0]}")
        from faster_whisper import WhisperModel

        model = WhisperModel(model_name, device="cpu", compute_type="int8", local_files_only=True, cpu_threads=1, num_workers=1)
        import wave
        import numpy as np

    lines, words, envelopes = [], [], {}
    t = .5
    previous = None
    for chapter, lid, speaker, script in L:
        if previous and previous != chapter:
            t += .45
        if model is None:
            duration = .2 + len(script.split()) / 2.6
            local = list(estimated_words(script, 0, duration))
        else:
            voice = ROOT / "vo16" / (lid + ".wav")
            with wave.open(str(voice)) as wf:
                sr = wf.getframerate()
                if wf.getsampwidth() != 2 or wf.getnframes() == 0:
                    raise ValueError(f"{voice.name} must be a nonempty 16-bit PCM WAV")
                samples = np.frombuffer(wf.readframes(wf.getnframes()), "<i2")
                if wf.getnchannels() > 1:
                    samples = samples.reshape(-1, wf.getnchannels()).mean(axis=1)
            duration = len(samples) / sr
            audio16 = np.interp(np.arange(0, len(samples), sr / 16000), np.arange(len(samples)), samples / 32768).astype(np.float32)
            segments, _ = model.transcribe(audio16, language="en", word_timestamps=True,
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
        t += max(2., duration + .35)
        previous = chapter

    OUT.mkdir(parents=True, exist_ok=True)
    for name, payload in (("words", words), ("env", envelopes),
                          ("global", dict(mode=mode, total=t, lines=lines))):
        target = OUT / f"{name}.json"
        pending = target.with_suffix(".tmp")
        pending.write_text(json.dumps(payload, indent=1))
        pending.replace(target)
    print(f"{mode}: {len(lines)} lines, {len(words)} words, {t:.2f}s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["fake", "real"])
    parser.add_argument("--model", default="base.en")
    args = parser.parse_args()
    build(args.mode, args.model)

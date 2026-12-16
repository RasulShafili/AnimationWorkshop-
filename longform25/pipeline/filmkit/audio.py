"""Mix voices, recorded foley, location beds and music-box score, then master in two loudnorm passes → out/audio.wav.

Generalised from hidden/naudio_hd.py. Film data comes from the module named in film.toml [modules] audio:
    CUES {action: [(sfx_category, fraction_of_shot[, seconds]), ...]}   foley per shot action
    BED  {stage: (category, ...)}                                       location ambience (≤3 layers)
    BED_FILE {category: (file_prefix, folder)}  (optional)              pick a bed from another folder
    GAINS {category: rms}  BED_LEVEL {category: factor}  (optional)    overrides of the defaults below
Score phrases: film.toml [[audio.score]] first/last line ids + MIDI notes (0 = rest); never in the first/last 60 s.
Recordings: <sfx_dir>/<category>/*.wav|mp3 (film.toml [audio] sfx_dir, relative to the film folder).
"""
import json
import re
import subprocess
from functools import lru_cache
from itertools import groupby

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt

from . import core
from . import film as _film

SR = 48000
FFMPEG = ["ffmpeg", "-hide_banner", "-nostats"]
AUDIO_SUFFIXES = {".mp3", ".wav"}
GAINS = {"shimmer": .022, **{k: .018 for k in ("cheer", "applause", "gasp", "arenacheer", "crowdcheer", "crowdscream",
                                                "crowdgasp", "engine")}}
DEFAULT_GAIN = .030
# owner 2026-12-14: crowd voices and zoo were far too loud → crowds/gulls much lower
BED_LEVEL = {"chatter": .4, "cafeteria": .4, "schoolyard": .4, "airport": .45, "crowdcheer": .45, "street": .6,
             "gulls": .55, "wind": .6}


@lru_cache(maxsize=1)
def data():
    m = _film.current().module("audio")
    return {k: getattr(m, k) for k in ("CUES", "BED", "BED_FILE", "GAINS", "BED_LEVEL") if m and hasattr(m, k)}


def lib():
    f = _film.current()
    return (f.dir / f.cfg["audio"]["sfx_dir"]).resolve()


def ff(args):
    return subprocess.run(FFMPEG + args, check=True, capture_output=True)


def rms(sound):
    return float(np.sqrt(np.mean(np.square(sound), dtype=np.float64)))


def fade(sound, seconds=.025):
    n = min(round(seconds*SR), len(sound)//2)
    if n:
        ramp = np.linspace(0, 1, n, dtype=np.float32)[:, None]
        sound[:n] *= ramp
        sound[-n:] *= ramp[::-1]
    return sound


@lru_cache(maxsize=28)
def recording(category, variant=0, ambient=False):
    folder = lib() / category
    paths = sorted(path for path in folder.iterdir() if path.suffix.lower() in AUDIO_SUFFIXES)
    if ambient and category in data().get("BED_FILE", {}):
        prefix, source = data()["BED_FILE"][category]
        paths = sorted(p for p in (lib() / source).glob(prefix+"*") if p.suffix.lower() in AUDIO_SUFFIXES)
    if not paths:
        raise FileNotFoundError(folder)
    path = paths[variant % len(paths)]
    result = ff(["-loglevel", "error", "-i", str(path), "-t", "14" if ambient else "5",
                 "-ac", "2", "-ar", str(SR), "-f", "f32le", "pipe:1"])
    audio = np.frombuffer(result.stdout, np.float32).reshape(-1, 2)
    level = np.max(np.abs(audio), axis=1)
    onset = np.flatnonzero(level > max(.001, float(level.max())*.025))
    if not len(onset):
        raise ValueError(f"Silent recording {path}")
    if not ambient:
        audio = audio[max(0, onset[0]-SR//70):onset[-1]+1]
    return audio


def loop(source, count):
    overlap = min(SR//10, len(source)//5)
    step = len(source)-overlap
    result = np.empty((count, 2), dtype=np.float32)
    first = min(count, len(source))
    result[:first] = source[:first]
    cross = np.linspace(0, 1, overlap, dtype=np.float32)[:, None]
    for start in range(step, max(step, count-overlap), step):
        n = min(len(source), count-start)
        blend = min(n, overlap)
        result[start:start+blend] *= 1-cross[:blend]
        result[start:start+blend] += source[:blend]*cross[:blend]
        result[start+blend:start+n] = source[blend:n]
    return result


def voice_clip(path):
    rate, signal = wavfile.read(path)
    assert signal.ndim == 1 and signal.dtype == np.int16
    factor = np.gcd(rate, SR)
    return resample_poly(signal.astype(np.float32)/32768, SR//factor, rate//factor)


class Mix:
    def __init__(self, duration):
        self.voice = np.zeros(round(duration*SR), np.float32)
        self.beds = np.zeros((len(self.voice), 2), np.float32)
        self.foley = np.zeros_like(self.beds)
        self.variants = {}
        self.cues = []

    def add(self, target, start, sound):
        i = round(start * SR)
        if i < 0:
            sound, i = sound[-i:], 0
        take = max(0, min(len(sound), len(target)-i))
        target[i:i+take] += sound[:take]

    def say(self, start, signal):
        self.add(self.voice, start, signal)

    def effect(self, name, start, duration=.85, gain=.03):
        variant = self.variants.get(name, 0)
        self.variants[name] = variant+1
        try:
            audio = recording(name, variant)
        except (subprocess.CalledProcessError, ValueError, FileNotFoundError):
            audio = recording(name)
        length = round(duration*SR)
        if len(audio) > length:
            # Keep the strongest part of a recording with a late transient.
            peak = int(np.argmax(np.max(abs(audio), axis=1)))
            offset = max(0, min(peak-length//3, len(audio)-length))
            audio = audio[offset:offset+length]
        audio = audio * min(gain/max(rms(audio), 1e-6), .18/max(float(abs(audio).max()), 1e-6))
        self.add(self.foley, start, fade(audio))
        self.cues.append((round(start, 3), name))

    def ambience(self, names, start, stop):
        count = round((stop-start)*SR)
        if count < SR//10:
            return
        for j, name in enumerate(names):
            if name == "roomtone":       # quiet indoor air, no events (the old kitchen file had pouring)
                rng = np.random.default_rng(7)
                audio = np.cumsum(rng.standard_normal(count)) 
                audio -= np.convolve(audio, np.ones(4410) / 4410, mode="same")
                audio *= .006 / max(rms(audio), 1e-6)
                audio = np.repeat(audio.astype(np.float32)[:, None], 2, axis=1)
                self.add(self.beds, start, fade(audio, .3))
                continue
            audio = loop(recording(name, ambient=True), count)
            # owner 2026-12-14: crowd voices and zoo were far too loud → crowds/gulls much lower
            target = (.033, .016, .013)[j] * data().get("BED_LEVEL", BED_LEVEL).get(name, 1)
            audio *= target/max(rms(audio), 1e-6)
            self.add(self.beds, start, fade(audio, .05))

    def score(self, start, stop, motif):
        for i, note in enumerate(motif):
            when = start + i*1.12
            if note is None or when+1.08 > stop:
                continue
            t = np.arange(round(1.08*SR), dtype=np.float32)/SR
            fundamental = 440*2**((note-69)/12)
            sound = sum(np.sin(2*np.pi*fundamental*ratio*t)*np.exp(-t/decay)*gain
                        for ratio, decay, gain in ((1,.41,.023),(2,.25,.010),(3.01,.16,.005)))
            stereo = np.column_stack((sound*.92, sound*1.08))
            self.add(self.beds, when, fade(stereo, .021))

    def write(self, key):
        out = _film.current().out
        raw, mastered = out / f"{key}_premaster.wav", out / f"{key}.wav"
        # Causal envelope creates a short release and about 7 dB of bed ducking.
        activity = sosfilt(butter(1, 10, fs=SR, output="sos"), abs(self.voice)).astype(np.float32)
        activity = np.minimum(activity*29, 1)
        peak = max(float(abs(self.voice).max()), .01)
        voice_gain = min(1.0, .89/peak)
        power = np.zeros(3, dtype=np.float64)
        active_count = 0
        for start in range(0, len(self.voice), 5*SR):
            span = slice(start, start+5*SR)
            sidechain = activity[span]
            bed = self.beds[span]
            fx = self.foley[span]
            bed *= (1-.553*sidechain[:, None])
            fx *= (1-.40*sidechain[:, None])
            voice = self.voice[span]*voice_gain
            speaking = sidechain > .55
            active_count += np.count_nonzero(speaking)
            power += [np.sum(np.square(voice[speaking]), dtype=np.float64),
                      np.sum(np.square(bed[speaking]), dtype=np.float64)/2,
                      np.sum(np.square(fx[speaking]), dtype=np.float64)/2]
            bed += fx
            bed += voice[:, None]
        print(f"{key} active RMS dBFS voice/bed/foley: {10*np.log10(power/active_count)}", flush=True)
        wavfile.write(raw, SR, self.beds)
        (out / f"{key}_cues.json").write_text(json.dumps(sorted(self.cues), indent=1)+"\n")
        loudnorm(raw, mastered)


def loudnorm(raw, output):
    spec = f"loudnorm=I={_film.current().cfg['audio']['loudness']}:TP=-1.6:LRA=9"
    first = ff(["-i", str(raw), "-af", spec+":print_format=json", "-f", "null", "-"])
    stats = json.loads(re.findall(r"\{[^{}]+\}", first.stderr.decode())[-1])
    keys = {"I": "input_i", "LRA": "input_lra", "TP": "input_tp", "thresh": "input_thresh",
            "offset": "target_offset"}
    measured = "".join(f":{key if key == 'offset' else 'measured_'+key}={stats[name]}"
                       for key, name in keys.items())
    partial = output.with_suffix(".partial.wav")
    second = ff(["-y", "-i", str(raw), "-af", spec+measured+":linear=true:print_format=json",
                 "-ar", str(SR), "-c:a", "pcm_s24le", str(partial)])
    partial.replace(output)
    (output.parent / f"{output.stem}_loudnorm.log").write_text(second.stderr.decode())



def shot_effects(shot):
    return data().get("CUES", {}).get(shot.action, [])


def bed(stage):
    return data().get("BED", {}).get(stage, ())


def main():
    f = _film.current()
    fps = f.fps
    film = core.registry()
    mix = Mix(film.shots[-1].stop / fps)
    vo = f.dir / f.cfg["timeline"]["vo_dir"]
    for line in film.lines.values():
        samples = voice_clip(vo / f"{line['id']}.wav")
        assert abs(len(samples) / SR - (line["t1"] - line["t0"])) <= 1 / SR, line["id"]
        mix.say(line["t0"], samples)
    for names, shots in groupby(film.shots, key=lambda s: bed(s.stage)):
        group = list(shots)
        if names:
            mix.ambience(names, group[0].start / fps, group[-1].stop / fps)
    gains = {**GAINS, **data().get("GAINS", {})}
    for shot in film.shots:
        for name, fraction, *length in shot_effects(shot):
            start = shot.start / fps + shot.duration * fraction
            mix.effect(name, start, length[0] if length else .85, gains.get(name, DEFAULT_GAIN))
    # Calm original music-box phrases (owner rule): never in the first or last 60 s.
    end = film.shots[-1].stop / fps
    for phrase in f.cfg["audio"]["score"]:
        start = max(60, film.lines[phrase["first"]]["t0"])
        stop = min(film.lines[phrase["last"]]["t1"], end - 60)
        if stop > start + 3:
            mix.score(start, stop, tuple(n or None for n in phrase["notes"]))
    mix.write("audio")

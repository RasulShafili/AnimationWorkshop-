"""Mix the locked voices, recorded foley and location beds, then master in two passes."""
import json
import re
import subprocess
from functools import lru_cache
from itertools import groupby

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from timeline import FPS, OUT, ROOT
from lcore_l import registry

SR = 48000
LIB = ROOT.parent.parent / "sfx_library" / "language"
FFMPEG = ["ffmpeg", "-hide_banner", "-nostats"]
AUDIO_SUFFIXES = {".mp3", ".wav"}

# Cues are fractions of the locked picture beats. A fourth item sets clip length.
CUES = {
    "flash_whale": [("whale", .05, 1.4), ("whoosh", .9)], "flash_dog": [("bark", .15), ("bark", .5), ("whoosh", .9)],
    "scream_wide": [("gasp", .1)], "answer": [("pop", .02)], "she_runs": [("whoosh", .2)],
    "pretzel": [("cheer", .6, 1.2)], "slushie": [("splash", .45)], "flash_leo": [("whoosh", .0)],
    "flash_seat": [("whoosh", .0)], "freeze": [("camera", .55), ("whoosh", .62, 1.2)],
    "baby_talk": [("pop", .3)], "dumplings": [("plate", .45), ("gasp", .3)],
    "test_done": [("paper", .2)], "dubois_check": [("paper", .3)], "dubois_asks": [("paper", .4)],
    "bark_wide": [("bark", .1), ("bark", .4), ("bark", .7)], "biscuit_says": [("bark", .05)],
    "same_words": [("bark", .2), ("bark", .6)], "biscuit_again": [("bark", .2), ("bark", .55)],
    "cat_guilty": [("meow", .5)], "mia_sleep": [("meow", .7)],
    "milk_nose": [("cough", .1, 1.4), ("splash", .2)], "zip": [("paper", .3)],
    "dogs_call": [("chirp", .2), ("chirp", .6)], "dogs_say": [("chirp", .1), ("chirp", .5)],
    "wave_louder": [("chirp", .2), ("chirp", .45), ("chirp", .7)],
    "er_wide": [("beep", .0, 2.5)], "thumb": [("beep", .0, 2.0)], "needle_down": [("beep", .1, 2.0)],
    "news": [("camera", .2), ("camera", .5)], "leo_films": [("camera", .3)],
    "everyone_cries": [("applause", .5)], "followers": [("pop", .1), ("pop", .3), ("pop", .5), ("pop", .7)],
    "live": [("pop", .3)], "chat_explodes": [("pop", .1), ("pop", .25), ("pop", .4), ("pop", .55), ("gasp", .7)],
    "giulia_reads": [("phonebuzz", .1)], "walks_out": [("door", .7)], "views": [("pop", .2), ("pop", .5)],
    "kids_turn": [("gasp", .2)], "storm_out": [("door", .8)], "letter_floor": [("paper", .1)],
    "busy_reply": [("pop", .6)], "mom_photo": [("phonebuzz", .5)], "dad_waits_wide": [("door", .1)],
    "whale_arrive": [("whale", .2, 2.5)], "mother_sings": [("whale", .05, 3.0), ("cheer", .6, 1.5)],
    "whale_says": [("whale", .0, 2.0)], "ear_boat": [("whale", .4, 2.0)],
    "everyone_calls": [("camera", .2), ("camera", .4)], "mic_push": [("camera", .3)],
    "leo_opens": [("doorknock", .05), ("door", .45)], "keys": [("keys", .5)],
    "boat_nets": [("bell", .3)], "bell_ring": [("bell", .1), ("bell", .55)], "countdown": [("bell", .2), ("heartbeat", .3, 1.6)],
    "calf_turns": [("bell", .1), ("splash", .6)], "cheer": [("cheer", .05, 2.0)], "proposal": [("applause", .7)],
    "yes": [("cheer", .2)], "home_show": [("applause", .5)], "moon_swahili": [("applause", .8)], "moon_again": [("applause", .8)],
    "delete_channel": [("pop", .6)], "give_letter": [("paper", .5)], "reads_aloud": [("paper", .2)],
    "year_later": [("whoosh", .0)], "writes": [("paper", .3)], "phone_buzz": [("phonebuzz", .1), ("phonebuzz", .5)],
    "sing_calf": [("whale", .5, 2.0)], "calf_scared": [("splash", .4)],
}
BED = {"airport": ("airport",), "kitchen": ("roomtone",), "living": ("roomtone",), "living_dusk": ("roomtone",),
       "classroom_fr": ("schoolyard",), "classroom": ("schoolyard",), "cafeteria": ("cafeteria",),
       "schoolyard": ("schoolyard",), "zoo": ("wind",), "hospital": ("chatter",), "studio": ("chatter",),
       "lab": ("chatter",), "mall": ("chatter", "cafeteria"), "embassy": ("chatter",), "stage": ("chatter",),
       "porch": ("wind",), "porch_day": ("street",), "harbor": ("waves", "gulls"), "bedroom_night": ("wind",),
       "street": ("street",)}
BED_FILE = {}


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
    folder = LIB / category
    paths = sorted(path for path in folder.iterdir() if path.suffix.lower() in AUDIO_SUFFIXES)
    if ambient and category in BED_FILE:
        prefix, source = BED_FILE[category]
        paths = sorted(p for p in (LIB / source).glob(prefix+"*") if p.suffix.lower() in AUDIO_SUFFIXES)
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
            target = (.033, .016, .013)[j] * {"chatter": .4, "cafeteria": .4, "schoolyard": .4, "airport": .45,
                                              "gulls": .55, "wind": .6}.get(name, 1)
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
        raw, mastered = OUT / f"{key}_premaster.wav", OUT / f"{key}.wav"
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
        (OUT / f"{key}_cues.json").write_text(json.dumps(sorted(self.cues), indent=1)+"\n")
        loudnorm(raw, mastered)


def loudnorm(raw, output):
    spec = "loudnorm=I=-14:TP=-1.6:LRA=9"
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
    (OUT / f"{output.stem}_loudnorm.log").write_text(second.stderr.decode())


def shot_effects(shot):
    return CUES.get(shot.action, [])


def main():
    film = registry()
    mix = Mix(film.shots[-1].stop/FPS)
    for line in film.lines.values():
        samples = voice_clip(ROOT / "vo16" / f"{line['id']}.wav")
        assert abs(len(samples)/SR-(line["t1"]-line["t0"])) <= 1/SR
        mix.say(line["t0"], samples)
    for names, shots in groupby(film.shots, key=lambda s: BED.get(s.stage, ())):
        group = list(shots)
        if names:
            start, stop = group[0].start/FPS, group[-1].stop/FPS
            mix.ambience(names, start, stop)
    for shot in film.shots:
        for name, fraction, *length in shot_effects(shot):
            start = shot.start/FPS + shot.duration*fraction
            gain = .030
            if name == "shimmer":
                gain = .022
            if name in ("chirp", "cheer", "applause", "gasp"):
                gain = .018
            mix.effect(name, start, length[0] if length else .85, gain)
    # Calm original music-box phrases (owner rule): never in the first or last 60 s.
    end = film.shots[-1].stop/FPS
    for first, last, notes in (
        ("c03_n1", "c03_n4", (72, 76, 79, None, 77, 76, 74, None, 72, 74, 76, 72)),
        ("c03_n8", "c03_n10", (69, 72, 76, None, 74, 72, 69, None, 67, 69)),
        ("c07_n1", "c07_n4", (69, 67, 64, None, 65, 64, 62, None, 60, 62, 64, None, 57)),
        ("c09_n1", "c09_n4", (67, 72, 76, None, 74, 76, 79, None, 76, 74, 72)),
        ("c09_n6", "c09_l1", (64, 67, 72, None, 71, 72, 74, None, 72, 67, 64, 67, 72)),
    ):
        start = max(60, film.lines[first]["t0"])
        stop = min(film.lines[last]["t1"], end-60)
        if stop > start + 3:
            mix.score(start, stop, notes)
    mix.write("audio")


if __name__ == "__main__":
    main()

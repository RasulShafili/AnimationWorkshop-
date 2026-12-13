"""Mix the locked voices, recorded foley and location beds, then master in two passes."""
import json
import re
import subprocess
from functools import lru_cache
from itertools import groupby

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt

from lcore import registry
from timeline import FPS, OUT, ROOT

SR = 48000
LIB = ROOT.parent.parent / "sfx_library" / "luck"
FFMPEG = ["ffmpeg", "-hide_banner", "-nostats"]
AUDIO_SUFFIXES = {".mp3", ".wav"}

# Cues are fractions of the locked picture beats. A fourth item sets clip length.
CUES = {
    "truck": [("skid", .01), ("truckhorn", .18)], "piano": [("pianocrash", .81)],
    "bolt": [("thunder", .21)], "miss": [("thunder", .10)], "rewind": [("wind", .28)],
    "toast_drop": [("toast", .58)], "pancake": [("coinflip", .19), ("coinflip", .69), ("shimmer", .55)],
    "flip": [("coinflip", .24), ("coindrop", .67)],
    "tallies": [("paper", .16), ("shimmer", .40)],
    "double": [("shimmer", .20)], "double_again": [("shimmer", .20)],
    "retry": [("shimmer", .17)], "odds": [("paper", .13)], "hundred": [("shimmer", .32)],
    "under_door": [("paper", .25)], "paper": [("paper", .16), ("shimmer", .34)],
    "real_clover": [("shimmer", .25)], "big_leaf": [("shimmer", .30)],
    "claw": [("clawmachine", .16, 1.6)], "prize": [("shimmer", .38)],
    "bill": [("paper", .35)], "bill_two": [("paper", .35)],
    "wallet": [("paper", .34)], "flock": [("pigeons", .10), ("splat", .60)],
    "hit_twice": [("pigeons", .11), ("splat", .49)],
    "test": [("paper", .22)], "lens_sleeve": [("paper", .32)],
    "kick": [("kick", .44)], "ricochet": [("kick", .23), ("whistle", .70), ("crowdcheer", .74)],
    "ribbon": [("crowdcheer", .16)], "pick": [("paper", .3)],
    "numbers": [("lotteryballs", .11, 1.8)], "match": [("lotteryballs", .23), ("shimmer", .48)],
    "won": [("crowdcheer", .37)], "faint": [("splat", .73)], "cash": [("paper", .25)],
    "tally": [("coinflip", .10), ("coindrop", .59), ("shimmer", .44)],
    "depart": [("helicopter", .18, 1.75)], "live": [("studio", .12, 1.5)],
    "ladder": [("lightcreak", .27)], "mirror": [("glassbreak", .42)],
    "cats": [("cats", .09), ("cats", .48)], "key": [("shimmer", .39)],
    "prize_car": [("confetti", .30), ("cardoor", .68)],
    "crack": [("lightcreak", .34)], "swing": [("lightcreak", .14)],
    "sidestep": [("metalcrash", .59)], "foot": [("metalcrash", .17)],
    "ambulance": [("ambulance", .0, 2.6)], "luck_book": [("paper", .14)],
    "bike": [("bike", .12, 1.9)], "swerve": [("skid", .36)], "hide": [("paper", .22)],
    "grape": [("skid", .18), ("crowdscream", .32, .65), ("splat", .74), ("traypan", .85)],
    "pond": [("splash", .52)], "stumble": [("splat", .57)],
    "box": [("paper", .26)], "letters": [("paper", .28)], "lawyers": [("doorknock", .22)],
    "black_car": [("cardoor", .57)], "green": [("shimmer", .38)],
    "red": [("phonebuzz", .40)], "headline": [("newspaper", .26)],
    "vase": [("vase", .48)], "television": [("glassbreak", .42)], "step": [("boltsnap", .40)],
    "lock": [("doorknock", .43)], "slide": [("paper", .51)], "tape": [("shimmer", .31)],
    "graph": [("paper", .15)], "strikes": [("thunder", .15), ("thunder", .56)],
    "strikes_near": [("thunder", .27)], "stop": [("lightcreak", .32)],
    "tilt": [("lightcreak", .16)], "scream": [("crowdscream", .22)],
    "decision": [("heartbeat", .20)], "give": [("paper", .20)],
    "power": [("shimmer", .10), ("shimmer", .49)], "cold": [("wind", .24)],
    "handoff_throw": [("paper", .44), ("wind", .88)],
    "flight": [("shimmer", .05), ("wind", .37)], "catch": [("paper", .36)],
    "swing_down": [("metalcrash", .46)], "climb": [("metalcrash", .29)],
    "cheer": [("crowdcheer", .07, 1.9)], "toast": [("toast", .54)],
    "butter_down": [("toast", .31)], "cast_off": [("paper", .42)],
    "books": [("paper", .26)], "refund": [("paper", .24)],
    "tails": [("coindrop", .20)], "lily_flips": [("coinflip", .13), ("coindrop", .70)],
}
BED = {
    "street": ("street",), "loading": ("street",), "hill": ("street", "wind"),
    "tourists": ("street",), "fuel": ("street",), "doorstep": ("street",),
    "kitchen": ("kitchen",), "night_kitchen": ("kitchen",),
    "schoolyard": ("schoolyard",), "soccer": ("schoolyard",),
    "lab_yard": ("schoolyard",), "school_hall": ("schoolyard",),
    "roof": ("wind", "schoolyard"), "pond": ("wind",),
    "studio": ("studio",), "cafeteria": ("cafeteria",),
    "market": ("cafeteria", "studio"), "fair": ("rain", "storm", "fairground"),
    "garage": ("wind",), "bedroom_night": ("wind",), "vance_office": ("street",),
}
BED_FILE = {"street": ("524629", "cafeteria"), "kitchen": ("473723", "street"),
            "schoolyard": ("479539", "schoolyard"), "studio": ("432327", "studio"),
            "cafeteria": ("233301", "cafeteria")}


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
            audio = loop(recording(name, ambient=True), count)
            target = (.033, .016, .013)[j]
            if start >= 470:
                target *= .48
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
    if shot.line["ch"] == "c06" and shot.action == "prize":
        return CUES["prize_car"]
    if shot.line["ch"] == "c13" and shot.action == "flip":
        return [("coinflip", .24)]
    if shot.line["ch"] == "c13" and shot.action == "laugh":
        return []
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
            if start < 470 < stop:
                mix.ambience(names, start, 470)
                mix.ambience(names, 470, stop)
            else:
                mix.ambience(names, start, stop)
    for shot in film.shots:
        for name, fraction, *length in shot_effects(shot):
            start = shot.start/FPS + shot.duration*fraction
            gain = .030
            if name == "shimmer":
                gain = .022
            if shot.line["ch"] == "c13":
                gain *= .62
            mix.effect(name, start, length[0] if length else .85, gain)
    mix.effect("boltsnap", next(s for s, _, w in film.lines["c11_n10"]["words"]
                               if w.lower().strip(".,!?") == "snaps"), .61)
    # Keep the final 60 seconds score-free, including the recovery montage.
    for first, last, notes in (
        ("c02_n5", "c02_n6", (72,76,79,None,74,76,69,None,67,72)),
        ("c10_n2b", "c10_lily1", (69,72,76,None,74,72,67,None,65,69,72,76,72,67)),
        ("c12_n1", "c12_n5", (67,72,76,None,74,76,79,None,76,74,72,None,69,67,64,67,72)),
    ):
        music_stop = min(film.lines[last]["t1"], film.shots[-1].stop/FPS-60)
        mix.score(film.lines[first]["t0"], music_stop, notes)
    mix.write("audio")


if __name__ == "__main__":
    main()

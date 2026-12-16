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
from hdcore import registry

SR = 48000
LIB = ROOT.parent.parent / "sfx_library" / "hidden"
FFMPEG = ["ffmpeg", "-hide_banner", "-nostats"]
AUDIO_SUFFIXES = {".mp3", ".wav"}

# Cues are fractions of the locked picture beats. A fourth item sets clip length.
CUES = {
    "truck_slide": [("skid", .05, 2.4), ("truckhorn", .25, 1.0), ("whoosh", .66, .5), ("metalcrash", .78, 1.0)],
    "rosie_who": [("heartbeat", .0, 1.6)], "grille_ins": [("heartbeat", .1, 1.4)], "tv_mystery": [("shimmer", .05)],
    "drones": [("drone", .0, 3.5)], "rope_fail": [("laugh", .2, 2.0)], "rope_slide": [("laugh", .1, 1.6)], "palm_ins": [("heartbeat", .1, 1.2)],
    "bus_lift": [("metalcrash", .15, .8), ("meow", .6)], "kitten_out": [("meow", .3)], "ben_dangle": [("laugh", .1, 1.4)],
    "car_falls_tease": [("splash", .7, 1.2)], "maya_pin": [("pop", .5)], "titan_tease": [("stomp", .2, 1.6)], "page_tease": [("paper", .2)],
    "alarm": [("alarm", .0, 2.2)], "alarm_tap": [("alarm", .0, 1.2), ("pop", .55)], "broken_clocks": [("metalcrash", .1, .6)],
    "alarm_box": [("paper", .3)], "jar_tap": [("pop", .58)], "jar_open": [("pop", .1)], "house_dream": [("whoosh", .3)],
    "heart_ins": [("shimmer", .2)], "door_fail": [("door", .2), ("door", .6)], "coach_rope": [("whistle", .05)],
    "rope_climb": [("laugh", .7, 1.4)], "class_laughs": [("laugh", .0, 2.0)], "hook_bent": [("boltsnap", .3)],
    "tyler_wins": [("kick", .55), ("cheer", .6)], "wrestle_hard": [("metalcrash", .45, .6)], "wrestle_lose": [("kick", .55), ("laugh", .6, 1.4)],
    "tray_cover": [("traypan", .55)] if False else [("pop", .55)], "ben_looks": [("shimmer", .3)],
    "rain_wide": [("truckhorn", .6, .6)], "rosie_cross": [("skid", .5, 1.6)], "truck_brakes": [("skid", .0, 2.0), ("truckhorn", .2, .8)],
    "ben_busstop": [("heartbeat", .2, 1.2)], "blur": [("whoosh", .25, .6)], "ben_stops": [("metalcrash", .05, 1.2), ("boltsnap", .3)],
    "hand_truck": [("heartbeat", .2, 1.2)], "ben_back": [("whoosh", .05, .5)], "phone_views": [("phonebuzz", .2), ("phonebuzz", .6)],
    "anchor_hoodie": [("shimmer", .05)], "hoodies": [("chatter", .0, 2.0)], "drone_factory": [("drone", .0, 2.5)],
    "drone_close": [("drone", .0, 3.0)], "hired": [("camera", .5)], "measure": [("camera", .3), ("camera", .7)],
    "maya_laughs": [("shimmer", .4)], "elevator_fall": [("boltsnap", .1), ("crowdscream", .2, 1.6), ("metalcrash", .6, 1.0)],
    "elevator_held": [("heartbeat", .1, 1.2)], "beam_drop": [("boltsnap", .15), ("crowdscream", .25, 1.6), ("whoosh", .5), ("splash", .58, 1.4)],
    "beam_river": [("splash", .0, 1.0)], "bathroom": [("door", .7)], "reward": [("phonebuzz", .5)], "drones_low": [("drone", .0, 3.0)],
    "patch_ins": [("shimmer", .2)], "maya_pin2": [("pop", .45)], "tyler_fame": [("camera", .2), ("camera", .5), ("camera", .8)],
    "black_car": [("cardoor", .6), ("engine", .75, 1.2)], "tyler_machine": [("stomp", .3, 1.0)], "flyers": [("paper", .3), ("paper", .7)],
    "omar_dent": [("pop", .3)], "hole_ins": [("heartbeat", .1, 1.2)], "drone_window": [("drone", .0, 3.0)], "curtains": [("door", .6)],
    "car_falls": [("skid", .1, 1.4), ("metalcrash", .35, 1.0), ("splash", .7, 1.6)], "kid_pulls": [("splash", .2, 1.2)],
    "suits_door": [("doorknock", .05)], "cage": [("metalcrash", .3, .8)], "drive_away": [("engine", .0, 2.5)],
    "k_pin_old": [("heartbeat", .1, 1.4)], "calendar_ins": [("paper", .2)], "titan_news": [("stomp", .7, 1.0)],
    "stadium_wide": [("arenacheer", .0, 2.5)], "band_rosie": [("kick", .1), ("kick", .35), ("kick", .6), ("kick", .85)],
    "titan_walks": [("stomp", .1, 1.2), ("stomp", .45, 1.2), ("stomp", .8, 1.2), ("crowdgasp", .3, 1.6)],
    "pod_tyler": [("heartbeat", .1, 1.2)], "titan_red": [("boltsnap", .3), ("crowdgasp", .4, 1.4)],
    "goalpost": [("metalcrash", .4, 1.0), ("crowdscream", .45, 1.8)], "toward_band": [("stomp", .2, 1.0), ("stomp", .6, 1.0), ("crowdscream", .3, 1.6)],
    "top_row": [("heartbeat", .2, 1.6)], "coat_off": [("whoosh", .45)], "hood_down": [("whoosh", .4), ("heartbeat", .6, 1.2)],
    "crowd_sees": [("crowdgasp", .0, 2.0), ("camera", .4), ("camera", .6)], "jump_arc": [("whoosh", .2, 1.0)],
    "land_crack": [("metalcrash", .25, 1.0), ("crowdgasp", .35, 1.6)], "titan_swing": [("whoosh", .3, .8)],
    "catch_fist": [("metalcrash", .3, 1.2), ("boltsnap", .35)], "crowd_frozen": [("heartbeat", .0, 1.8)],
    "pod_open": [("glassbreak", .4, 1.0)], "arm_cube": [("metalcrash", .2, .8), ("metalcrash", .5, .8)],
    "titan_sits": [("stomp", .7, 1.4), ("crowdcheer", .8, 2.0)], "got_you": [("pop", .5)],
    "maya_cam": [("camera", .3)], "omar_runs": [("whoosh", .4)], "big_screen": [("crowdgasp", .5, 2.0)],
    "kane_caught": [("crowdcheer", .3, 2.0)], "arrest": [("siren", .0, 2.6)], "front_page": [("paper", .1), ("shimmer", .4)],
    "cousins": [("laugh", .5, 1.4)], "barbecue": [("laugh", .6, 1.4)], "one_clock": [("pop", .5)], "sew_new": [("shimmer", .3)],
    "two_fingers": [("pop", .35)], "eye_roll": [("laugh", .3, 1.6)],
}
BED = {"street_rain": ("rain",), "street_day": ("street",), "hallway": ("schoolyard",), "gym": ("schoolyard",), "cafeteria": ("cafeteria",),
       "kitchen": ("roomtone",), "kitchen_night": ("roomtone",), "bedroom": ("roomtone",), "bedroom_night": ("wind",),
       "city_night": ("wind",), "news": ("roomtone",), "mall": ("chatter",), "parade": ("crowdcheer",), "maya_room": ("roomtone",),
       "lab": ("roomtone",), "bridge": ("wind",), "porch_day": ("street",), "stadium": ("crowdcheer",), "stands": ("crowdcheer",),
       "vip": ("roomtone",)}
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
            target = (.033, .016, .013)[j] * {"chatter": .4, "cafeteria": .4, "schoolyard": .4, "airport": .45, "crowdcheer": .45, "street": .6,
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
            if name in ("cheer", "applause", "gasp", "arenacheer", "crowdcheer", "crowdscream", "crowdgasp", "engine"):
                gain = .018
            mix.effect(name, start, length[0] if length else .85, gain)
    # Calm original music-box phrases (owner rule): never in the first or last 60 s.
    end = film.shots[-1].stop/FPS
    for first, last, notes in (
        ("c02_n5", "c02_n6", (67, 72, 76, None, 74, 72, 71, None, 72)),
        ("c04_n1", "c04_n3", (72, 76, 79, None, 77, 76, 74, None, 72)),
        ("c06_n2", "c06_n7", (69, 67, 64, None, 65, 64, 62, None, 60, 62, 64, None, 57, None, 60, 64, 62, None, 57, 60)),
        ("c07_n5", "c07_n6", (64, 67, 71, None, 72, 71, 67, None, 69)),
    ):
        start = max(60, film.lines[first]["t0"])
        stop = min(film.lines[last]["t1"], end-60)
        if stop > start + 3:
            mix.score(start, stop, notes)
    mix.write("audio")


if __name__ == "__main__":
    main()

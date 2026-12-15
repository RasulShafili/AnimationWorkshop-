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
from nmcore import registry

SR = 48000
LIB = ROOT.parent.parent / "sfx_library" / "nevermiss"
FFMPEG = ["ffmpeg", "-hide_banner", "-nostats"]
AUDIO_SUFFIXES = {".mp3", ".wav"}

# Cues are fractions of the locked picture beats. A fourth item sets clip length.
CUES = {
    "crowd_roar": [("arenacheer", .0, 2.5), ("camera", .3), ("camera", .6)], "scoreboard_ins": [("heartbeat", .1, 1.6)],
    "ben_ball": [("heartbeat", .2, 1.6)], "montage_swish": [("swish", .45), ("swish", .85)], "crane_shoot": [("crowdscream", .0, 1.5)],
    "freeze": [("whoosh", .5, 1.2)], "airball": [("whoosh", .35), ("bounce", .8)],
    "paper_hits_mom": [("paper", .1), ("pop", .55)], "drive_shot": [("bounce", .1), ("glassbreak", .85, 1.2)],
    "window_smash": [("glassbreak", .0, 1.0)], "knock": [("doorknock", .05), ("door", .3)], "rosie_offer": [("shimmer", .3)],
    "sock_insert": [("shimmer", .2)], "toss_nolook": [("whoosh", .3), ("pop", .85)], "from_bed": [("pop", .5), ("pop", .95)],
    "from_door": [("meow", .3), ("pop", .8)], "class_back": [("paper", .15), ("pop", .6)],
    "dodge_throw": [("kick", .15), ("kick", .4), ("kick", .6), ("kick", .8)], "dodge_hit": [("kick", .1), ("kick", .3), ("gasp", .5)],
    "maya_films": [("camera", .4)], "door_bonk": [("metalcrash", .5, .6)], "door_bonk2": [("metalcrash", .5, .6)],
    "plane_fly": [("whoosh", .3)], "plane_lands": [("paper", .45)], "note_insert": [("shimmer", .2)],
    "omar_dawn": [("bounce", .1), ("bounce", .5), ("swish", .85)], "omar_miss": [("bounce", .3), ("bounce", .7)],
    "hundred": [("swish", .3), ("swish", .8)], "omar_ball_rolls": [("bounce", .05)], "omar_keeps": [("bounce", .4), ("bounce", .7)],
    "record_night": [("swish", .2), ("swish", .7)], "rim_swish": [("swish", .3)], "pass_record": [("swish", .2), ("confetti", .55), ("applause", .55)],
    "phone_views": [("phonebuzz", .3)], "roof_shot": [("whoosh", .3), ("splash", .85)], "top_row": [("arenacheer", .85, 1.5)],
    "limo_arrives": [("engine", .0, 2.5)], "crane_steps": [("cardoor", .05)], "gold_shoes": [("shimmer", .1)],
    "contract_insert": [("paper", .1)], "dad_quits": [("paper", .2)],
    "semi_wide": [("arenacheer", .0, 2.0), ("whistle", .1)], "shot_shoulder": [("swish", .5)], "shot_floor": [("swish", .5)],
    "shot_wave": [("swish", .5)], "omar_open": [("swish", .92)], "score_112": [("buzzer", .2)],
    "scout_leaves": [("cardoor", .7), ("engine", .8, 1.5)], "bus_window": [("engine", .0, 2.5)],
    "jersey_bench": [("paper", .2)], "door_close": [("door", .7)], "owls_join": [("pop", .3)],
    "maya_closes": [("paper", .6)], "dad_phones": [("phonebuzz", .2), ("phonebuzz", .6)], "popcorn": [("applause", .5)],
    "popcorn_mouth": [("applause", .6)], "empty_bench": [("whistle", .1)], "dad_coach": [("whistle", .1)], "ben_cheers": [("cheer", .3)],
    "phone_msg": [("phonebuzz", .1)], "bag_find": [("paper", .5)], "throw_bin": [("pop", .65)],
    "final_wide": [("arenacheer", .0, 2.5), ("whistle", .5)], "ben_scores": [("swish", .85), ("arenacheer", .87, 1.2)],
    "owls_pass": [("bounce", .2), ("bounce", .55)], "omar_shot": [("swish", .88), ("arenacheer", .9, 1.2)],
    "score_58": [("heartbeat", .2, 1.8)], "cable_snap": [("boltsnap", .25), ("crowdgasp", .35, 2.0)],
    "cam_swing": [("whoosh", .1, 1.2), ("crowdscream", .3, 1.8)], "rosie_maya_scared": [("crowdscream", .0, 1.6)],
    "slowmo": [("heartbeat", .0, 2.0)], "slowmo_court": [("heartbeat", .2, 2.0)], "ben_sees": [("heartbeat", .1, 1.6)],
    "big_throw": [("whoosh", .2)], "cam_hit": [("metalcrash", .4, 1.0), ("crowdgasp", .45, 1.5)],
    "cam_smash": [("glassbreak", .02, 1.0), ("metalcrash", .05, .8)], "ball_back": [("bounce", .2), ("bounce", .5)],
    "omar_catch": [("bounce", .05)], "half_court": [("whoosh", .3)], "rim_spin": [("bounce", .2, .4), ("swish", .82), ("buzzer", .9)],
    "owls_win": [("arenacheer", .0, 3.0), ("confetti", .1), ("crowdcheer", .3, 2.0)], "scout_stands": [("applause", .1)],
    "rosie_runs": [("arenacheer", .0, 2.0)], "sock_face": [("pop", .45)], "kiss_ben": [("shimmer", .35)],
    "bigscreen_kiss": [("crowdcheer", .2, 2.0)], "crane_tears": [("paper", .45, 1.0)],
    "tommy_letter": [("cheer", .2)], "pass_omar": [("bounce", .1), ("swish", .97)], "miss_mile": [("whoosh", .35), ("pop", .72)],
    "rosie_falls": [("kick", .5)],
}
BED = {"arena": ("crowdcheer",), "arena_semi": ("crowdcheer",), "stands": ("crowdcheer",), "vip": ("roomtone",),
       "kitchen": ("roomtone",), "kitchen_night": ("roomtone",), "bedroom": ("roomtone",), "bedroom_night": ("wind",),
       "driveway": ("street",), "driveway_dusk": ("wind",), "driveway_night": ("wind",), "classroom": ("schoolyard",),
       "gym": ("schoolyard",), "hallway": ("schoolyard",), "roof": ("wind",), "locker": ("roomtone",),
       "parking": ("street",), "studio": ("chatter",), "soccer": ("schoolyard",), "hotel": ("roomtone",)}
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
        ("c02_n4", "c02_n5", (67, 72, 76, None, 74, 72, 71, None, 72)),
        ("c03_n4b", "c03_n4c", (72, 76, 79, None, 77, 76, 74, None, 72)),
        ("c07_n1", "c07_n6", (69, 67, 64, None, 65, 64, 62, None, 60, 62, 64, None, 57, None, 60, 64, 62, None, 57, 60)),
        ("c08_n12", "c08_n13", (67, 72, 76, None, 74, 76, 79, None, 76, 74, 72, None, 72)),
    ):
        start = max(60, film.lines[first]["t0"])
        stop = min(film.lines[last]["t1"], end-60)
        if stop > start + 3:
            mix.score(start, stop, notes)
    mix.write("audio")


if __name__ == "__main__":
    main()

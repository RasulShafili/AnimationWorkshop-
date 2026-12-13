"""Mix the final mono voices, synchronized foley and a sparse original score."""
import json
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt

from bcore import registry
from timeline import OUT, FPS, ROOT

SR = 48000


class Mix:
    def __init__(self, duration):
        self.voice = np.zeros(round(duration * SR), np.float32)
        self.foley = np.zeros((len(self.voice), 2), np.float32)
        self.rng = np.random.default_rng(2319)

    def add(self, when, sound, gain, pan=0):
        i = round(when * SR)
        target = self.foley[i:i + len(sound)]
        target += sound[:len(target), None] * gain * np.array([1-pan, 1+pan])

    def noise(self, duration, low, high):
        n = self.rng.standard_normal(round(duration * SR))
        return sosfilt(butter(2, [low, high], fs=SR, btype="bandpass", output="sos"), n)

    def wash(self, when, duration, low, high, gain, attack=.12, power=1):
        t = np.arange(round(duration * SR)) / SR
        shape = np.minimum(t / attack, 1) * np.maximum(0, 1-t/duration)**power
        self.add(when, self.noise(duration, low, high) * shape, gain)

    def ring(self, when, freq, gain, duration=.22, decay=.05, pan=0, ratios=(1, 1.57, 2.24)):
        t = np.arange(round(duration * SR)) / SR
        wave = sum(np.sin(2*np.pi*freq*r*t) * np.exp(-t*(1+.45*j)/decay)/(1+j)
                   for j, r in enumerate(ratios))
        self.add(when, wave * np.minimum(t/.002, 1) * np.minimum((duration-t)/.035, 1), gain, pan)

    def rotor(self, when, duration):
        t = np.arange(round(SR*duration))/SR
        phase = 2*np.pi*(11*t + .17*t*t)
        blade = (.5+.5*np.sin(phase))**4
        body = self.noise(duration, 38, 350)*blade + .18*np.sin(phase*4)
        fade = np.minimum(t/.7, 1)*np.minimum((duration-t)/.9, 1)
        self.add(when, body*fade, .135, -.2)

    def cheers(self, when, duration):
        # Layer distinct vowel bands with irregular rises to produce crowd texture.
        for i in range(18):
            delay = .025*i + self.rng.uniform(0, .18)
            d = duration-delay
            t = np.arange(round(SR*d))/SR
            f0 = self.rng.uniform(140, 280)
            phase = 2*np.pi*(f0*t + 3*np.sin(t*self.rng.uniform(.9, 2)))
            call = sum(np.sin(j*phase)*np.exp(-((j*f0-720)/400)**2)/j for j in range(1, 10))
            syllables = (.55+.45*np.sin(t*self.rng.uniform(3, 8)+i))**2
            env = np.minimum(t/.21, 1)*np.minimum((d-t)/.26, 1)
            self.add(when+delay, (call+.4*self.noise(d, 480, 1650))*env*syllables,
                     .020, self.rng.uniform(-.85, .85))

    def score(self, start, end, motif):
        for i, note in enumerate(motif):
            when = start+i*1.12
            if note is not None and when+1.1 <= end:
                f = 440*2**((note-69)/12)
                self.ring(when, f, .017, 1.1, .40, -.18, (1, 2, 3.01, 4.1))
                if i % 3 == 0:
                    self.ring(when+.04, f/2, .009, 1.02, .46, .20, (1, 2, 3))

LIBRARY = ROOT.parents[1] / "sfx_library"
FFMPEG = ["ffmpeg", "-hide_banner", "-nostats", "-threads", "1", "-filter_threads", "1"]


def loudnorm(raw, output):
    target = "loudnorm=I=-14:TP=-1.7:LRA=11"
    command = FFMPEG + ["-i", str(raw)]
    result = subprocess.run(command + ["-af", target + ":print_format=json", "-f", "null", "-"],
                            check=True, capture_output=True, text=True).stderr
    stats = json.loads(result[result.rindex("{"):])
    measurements = ":".join(
        f"measured_{key}={stats['input_' + key]}"
        for key in ("i", "tp", "lra", "thresh")
    )
    subprocess.run(command + [
        "-v", "error", "-y", "-af",
        f"{target}:{measurements}:offset={stats['target_offset']}:linear=true",
        "-ar", str(SR), "-c:a", "pcm_s24le", str(output),
    ], check=True)


def speech_duck(voice):
    activity = sosfilt(butter(1, 7, fs=SR, output="sos"), np.abs(voice))
    return (1-.57*np.minimum(activity*12, 1)).astype(np.float32)


def render_audio(film):
    mix = Mix(film.shots[-1].stop / FPS)
    for line in film.lines.values():
        # vo16 holds the trimmed takes from vo that were used for timing and mouth envelopes.
        rate, voice = wavfile.read(ROOT / "vo16" / f"{line['id']}.wav")
        if voice.ndim > 1:
            voice = voice.astype(np.float32).mean(axis=1)
        assert abs(len(voice)/rate - (line["t1"]-line["t0"])) < 1/rate
        divisor = np.gcd(rate, SR)
        samples = resample_poly(voice.astype(np.float32)/32768, SR//divisor, rate//divisor)
        start = round(line["t0"]*SR)
        mix.voice[start:start+len(samples)] = samples

    shots = {s.id: s for s in film.shots}
    used = []

    def cue(name, shot_id, offset, maximum, gain, fallback):
        when = shots[shot_id].start/FPS + offset
        files = sorted(LIBRARY.glob(f"{name}.*")) + sorted(LIBRARY.glob(f"{name}/*"))
        for path in files:
            metadata = path.with_suffix(".json")
            if path.suffix.lower() not in {".wav", ".flac", ".ogg", ".mp3"} or not metadata.is_file():
                continue
            details = json.loads(metadata.read_text())
            license = details.get("license", "")
            if "creativecommons.org/publicdomain/zero" not in license and license not in {"CC0", "Creative Commons 0"}:
                continue
            raw = subprocess.check_output(FFMPEG + [
                "-v", "error", "-i", str(path), "-t", str(maximum), "-ac", "1", "-ar", str(SR),
                "-f", "f32le", "-",
            ])
            samples = np.frombuffer(raw, dtype=np.float32).copy()
            edge = min(SR//40, len(samples)//2)
            if not edge:
                continue
            ramp = np.linspace(0, 1, edge, dtype=np.float32)
            samples[:edge] *= ramp
            samples[-edge:] *= ramp[::-1]
            mix.add(when, samples, gain)
            used.append(f"{name} at {when:.2f}s | CC0 | {path}")
            return
        fallback(when)
        used.append(f"{name} at {when:.2f}s | synthetic placeholder")

    def impact(when, heavy=.18):
        mix.wash(when, .58, 45, 440, heavy, attack=.005, power=3)
        mix.wash(when+.018, .32, 500, 2700, heavy*.48, attack=.004, power=3)

    def crack(when):
        mix.wash(when, .28, 270, 5200, .13, attack=.003, power=4)
        mix.wash(when+.07, .52, 50, 620, .12, attack=.004, power=3)

    def floor_crash(when):
        for delay, gain in ((0, .24), (.15, .14), (.37, .10)):
            impact(when+delay, gain)

    def railing_smash(when):
        impact(when, .25)
        crack(when+.14)

    def birds(when):
        for delay, freq in ((.05, 2140), (.25, 2480), (.62, 2290), (.81, 2670), (1.2, 2400)):
            t = np.arange(round(SR*.13))/SR
            phase = 2*np.pi*(freq*t + 950*t*t + .29*np.sin(2*np.pi*17*t))
            mix.add(when+delay, np.sin(phase)*np.sin(np.pi*t/.13)**2, .018, -.45)

    def splash(when, gain, duration):
        mix.wash(when, duration, 270, 3500, gain, attack=.035)
        for offset in mix.rng.uniform(.04, duration*.75, 16):
            mix.wash(when+offset, .12, 810, 5300, gain*.30, attack=.006, power=3)

    events = (
        ("bus_tilt", "c01_n1_01", .22, 2.3, .25, lambda t: mix.wash(t, 2, 55, 680, .090, .4)),
        ("bus_tilt", "c04_n1_02", .30, 2.3, .25, lambda t: mix.wash(t, 2, 55, 680, .085, .4)),
        ("piano_thud", "c05_n1_03", .36, 1.3, .32, impact),
        ("mud_splash", "c05_n2_04", .18, 1.2, .30, lambda t: splash(t, .14, .82)),
        ("crowd_cheers", "c05_n2b_02", .12, 2, .22, lambda t: mix.cheers(t, 1.8)),
        ("firetruck_pull", "c06_n2_01", .24, 3, .24, lambda t: mix.wash(t, 2.8, 37, 420, .14, .3)),
        ("elevator_snap", "c07_n3_01", .36, 1, .35, crack),
        ("elevator_brakes", "c07_n3_03", .12, 2, .30, lambda t: mix.wash(t, 1.65, 440, 3700, .15, .06)),
        ("gym_crack", "c08_n2_01", .3, 1.3, .30, crack),
        ("floor_crash", "c09_n1_03", .17, 2.5, .36, floor_crash),
        ("garage_night", "c10_n2_02", 0, 3, .08, lambda t: mix.wash(t, 2.5, 45, 350, .018, .7)),
        ("tire_burst", "c11_n1_03", .64, 1.3, .39, lambda t: splash(t, .21, .56)),
        ("railing_smash", "c11_n2_01", .29, 2.3, .39, railing_smash),
        ("crowd_bank", "c11_n3_01", .03, 2.5, .13, lambda t: mix.cheers(t, 2.25)),
        ("helicopter", "c11_n3_02", .06, 2.4, .23, lambda t: mix.rotor(t, 2.35)),
        ("axe_chop", "c12_n2_01", 1.08, 1, .36, impact),
        ("axe_chop", "c12_n2_02", 1.08, 1, .36, impact),
        ("big_splash", "c12_n2_04", .33, 2.00, .42, lambda t: splash(t, .23, 1.92)),
        ("morning_birds", "c13_n4_01", .08, 2, .10, birds),
    )
    for event in events:
        cue(*event)

    motif = (60, None, 64, None, 67, None, 64, None, 57, None, 60, None, 64, None, 62, None)
    for n, chapter in enumerate(("c03", "c04", "c05", "c06", "c07", "c08", "c09", "c10")):
        section = [s for s in film.shots if s.line["ch"] == chapter]
        lo, hi = section[0].start/FPS + 1, section[-1].stop/FPS - 1
        notes = motif[n % 4:] + motif[:n % 4]
        mix.score(lo, hi, notes)
    # A deliberate effects gap at the c12 hush, with the narration retained.
    hush = shots["c12_n2b_01"].start/FPS
    mix.foley[round(hush*SR):round((hush+1)*SR)] = 0
    ending = shots["c13_n1_01"].start/FPS
    mix.wash(ending, len(mix.voice)/SR-ending, 80, 630, .009, 1.7, .25)
    mix.foley *= speech_duck(mix.voice)[:, None]
    mix.foley += mix.voice[:, None]
    wavfile.write(OUT / "audio_premaster.wav", SR, mix.foley)
    (OUT / "finish_audio_cues.txt").write_text("\n".join(used) + "\n")


def main():
    film = registry()
    assert film.real
    render_audio(film)
    loudnorm(OUT / "audio_premaster.wav", OUT / "audio.wav")


if __name__ == "__main__":
    main()

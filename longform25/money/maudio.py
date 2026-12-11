"""Mix the final mono voices, synchronized foley and a sparse original score."""
import re
import subprocess
from collections import defaultdict

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt

from mcore import registry
from timeline import OUT, ROOT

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

    def coins(self, when, duration, count, gain):
        for offset in self.rng.uniform(0, duration, count):
            self.ring(when+offset, self.rng.uniform(1450, 3200),
                      gain*self.rng.uniform(.30, 1), .12, .032,
                      self.rng.uniform(-.55, .55))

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

    def write(self):
        raw = OUT / "audio_premaster.wav"
        voice = self.voice * (.78 / np.max(np.abs(self.voice)))
        activity = sosfilt(butter(1, 7, fs=SR, output="sos"), np.abs(voice))
        duck = (1-.57*np.minimum(activity*12, 1)).astype(np.float32)
        self.foley *= duck[:, None]
        self.foley += voice[:, None]
        wavfile.write(raw, SR, (np.clip(self.foley, -.98, .98)*32767).astype(np.int16))
        output = OUT / "audio.wav"
        cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(raw)]
        measured = subprocess.run(cmd+["-af", "ebur128=peak=true", "-f", "null", "-"],
                                  check=True, capture_output=True, text=True).stderr.rsplit("Summary:", 1)[1]
        loudness = float(re.search(r"I:\s+(-?[\d.]+) LUFS", measured)[1])
        peak = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", measured)[1])
        gain = min(-16-loudness, -1.5-peak)
        subprocess.run(cmd+["-loglevel", "error", "-y", "-af", f"volume={gain:.3f}dB", str(output)],
                       check=True)
        print(f"Master gain {gain:+.2f} dB, expected {gain+loudness:.1f} LUFS")


def main():
    film = registry()
    mix = Mix(film.total)
    for line in film.lines.values():
        rate, voice = wavfile.read(ROOT / "vo16" / f"{line['id']}.wav")
        assert abs(len(voice)/rate - (line["t1"]-line["t0"])) < 1/rate
        divisor = np.gcd(rate, SR)
        samples = resample_poly(voice.astype(np.float32)/32768, SR//divisor, rate//divisor)
        start = round(line["t0"]*SR)
        mix.voice[start:start+len(samples)] = samples

    shots = defaultdict(list)
    for shot in film.shots:
        shots[shot.action].append(shot.start/30)

    def cue(action, offset=0, index=0):
        return shots[action][index]+offset

    mix.coins(cue("coins", .42), 1.25, 27, .023)
    mix.wash(cue("crack", .36), 1.2, 55, 460, .045)
    mix.coins(cue("deposit", .82), .21, 3, .065)
    mix.coins(cue("clink", .22), .12, 2, .090)
    mix.coins(cue("shake", .26), 1.6, 19, .049)
    mix.coins(cue("pay", .38), 1.4, 25, .041)
    mix.coins(cue("count", .47), 1.15, 19, .040) 
    mix.coins(cue("heap", .22), 2.35, 90, .034)
    hit = cue("impact", .46)
    mix.wash(hit, 1.2, 30, 190, .24, .025)
    mix.wash(hit, 1.9, 350, 3650, .17, .05)
    mix.wash(hit+.23, 2.6, 140, 850, .063)
    mix.coins(cue("splash", .26), 2.3, 75, .041)
    cough = cue("fountain", .44)
    for dt in (0, .16, .37):
        mix.wash(cough+dt, .26, 110, 745, .16, .022)
    mix.coins(cough+.27, 2.06, 121, .036)
    mix.rotor(cue("flight"), cue("street_party", .8)-cue("flight"))
    mix.cheers(cue("street_party", .12), 5.75)
    for action in ("gas", "price", "bread", "milk", "cereal"):
        when = cue(action, .44)
        mix.wash(when, .16, 670, 3550, .103, .02)
        mix.wash(when+.13, .08, 380, 1570, .102, .013)
    for when in (cue("buy_bell", .40), cue("ring", .38),
                 cue("doorbell", .37), cue("doorbell", 1.34)):
        mix.ring(when, 1290, .105, .72, .18, .13)
    rush = cue("eruption", .20)
    mix.wash(rush, 9.2, 25, 255, .24, .46, .65)
    mix.wash(rush, 8.5, 340, 3100, .15, .32, .8)
    for offset in (0, 2.7, 5.3):
        mix.coins(rush+.45+offset, 2.6, 95, .047)
    for offset in (.38, 1.12, 1.93, 2.64, 3.47, 4.35):
        when = cue("dig", offset)
        mix.wash(when, .39, 250, 2600, .113, .025)
        mix.coins(when+.05, .36, 18, .037)
    mix.rotor(cue("helicopter"), 3.4)
    mix.cheers(cue("top", .1), cue("silent", .13)-cue("top", .1))
    hit = cue("break", .47)
    mix.wash(hit, .36, 48, 955, .27, .006)
    for i in range(16):
        mix.ring(hit+i*.016, 820+mix.rng.uniform(0, 3000), .063, .19, .033,
                 mix.rng.uniform(-.7, .7))
    mix.wash(hit+.28, 2.9, 360, 4100, .10, .31)
    for i, freq in enumerate((1320, 1770, 2090, 2620, 3100)):
        mix.ring(hit+.48+i*.15, freq, .037, .65, .15, (-1)**i*.32)
    mix.coins(cue("drop", .85), .14, 2, .046)

    mix.score(cue("approach_gap", .75), cue("weight")-.35,
              (64, 67, None, 71, 69, 67, None, 62, 64, None, 67, 62, 60, 64, 67))
    mix.score(cue("long_look", .2), cue("diamond_again"),
              (69, None, 67, 64, None, 62, 64))
    mix.write()


if __name__ == "__main__":
    main()

"""Mix the final mono voices, synchronized foley and a sparse original score."""
import re
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt

from ycore import registry
from timeline import EXPORT, FPS, ROOT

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
        raw = EXPORT / "audio_premaster.wav"
        voice = self.voice * (.78 / np.max(np.abs(self.voice)))
        activity = sosfilt(butter(1, 7, fs=SR, output="sos"), np.abs(voice))
        duck = (1-.57*np.minimum(activity*12, 1)).astype(np.float32)
        self.foley *= duck[:, None]
        active = activity > .015
        voice_power = np.mean(voice[active] ** 2)
        effects_power = np.mean(self.foley[active] ** 2)
        print(f"Voice above effects during speech: {10*np.log10(voice_power/effects_power):.1f} dB")
        self.foley += voice[:, None]
        wavfile.write(raw, SR, (np.clip(self.foley, -.98, .98)*32767).astype(np.int16))
        output = EXPORT / "audio.wav"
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
    mix = Mix(film.shots[-1].stop / FPS)
    for line in film.lines.values():
        rate, voice = wavfile.read(ROOT / "vo16" / f"{line['id']}.wav")
        assert abs(len(voice)/rate - (line["t1"]-line["t0"])) < 1/rate
        divisor = np.gcd(rate, SR)
        samples = resample_poly(voice.astype(np.float32)/32768, SR//divisor, rate//divisor)
        start = round(line["t0"]*SR)
        mix.voice[start:start+len(samples)] = samples

    shots = {(shot.stage, shot.action): shot for shot in film.shots}

    def cue(stage, action, offset=0):
        return shots[stage, action].start / FPS + offset

    def hum(when, duration, frequency, gain, speed=5, grit=.1):
        t = np.arange(round(duration * SR)) / SR
        phase = 2*np.pi*(frequency*t + grit*np.sin(2*np.pi*speed*t))
        tone = sum(np.sin(phase*i)/i**1.25 for i in range(1, 7))
        attack = np.minimum(t/.12, 1)
        release = np.minimum((duration-t)/.24, 1)
        mix.add(when, tone*attack*release, gain)

    def taps(when, offsets, gain, low=450, high=3400):
        for offset in offsets:
            mix.wash(when+offset, .095, low, high, gain, attack=.004, power=4)

    def water(when, duration, gain):
        mix.wash(when, duration, 270, 2900, gain, attack=.035, power=.85)
        for offset in mix.rng.uniform(0, duration*.85, 24):
            mix.wash(when+offset, .08, 760, 4900, gain*.55, attack=.004, power=2)

    def call(when, duration, pitch, gain, contour, vowel):
        t = np.arange(round(duration * SR)) / SR
        f = np.interp(t / duration, np.linspace(0, 1, len(contour)), contour)*pitch
        phase = np.cumsum(f)*2*np.pi/SR
        tone = sum(np.sin(phase*j)*np.exp(-((j*f-vowel)/650)**2)/j**.65
                   for j in range(1, 16))
        env = np.minimum(t/.035, 1) * np.minimum((duration-t)/.09, 1)
        mix.add(when, tone * env, gain)

    mix.cheers(0, 4.2)
    mix.wash(cue("maze", "crane"), 3.8, 65, 900, .042)
    mix.wash(cue("maze", "trap"), 2.15, 65, 740, .038)

    for stage, action in (("edit", "ots"), ("edit_side", "typing"), ("edit_front", "credits")):
        taps(cue(stage, action, .13), np.cumsum(mix.rng.uniform(.075,.23,17)), .085)
    for offset in (0, .43, .92):
        hum(cue("edit", "phone", .27+offset), .24, 128, .032, speed=22)
    taps(cue("edit_side", "collapse", 1.52), (0,.04,.075), .065, 110, 1500)

    for offset in (.25, 1.34, 2.45, 3.55, 4.65):
        mix.ring(cue("ward", "light", offset), 780, .038, .13, .05, ratios=(1,))
    for action in ("light", "pov"):
        shot = next(s for s in film.shots if s.line["id"] == "c03_n1" and s.action == action)
        hum(shot.start/FPS, shot.duration, 165, .022, speed=10, grit=.40)
    for action in ("sleepers", "gamer", "out"):
        for offset in (.17, 1.46):
            when = cue("beds", action, offset)
            mix.wash(when, .84, 95, 720, .07, attack=.35)
            hum(when+.12, .6, 67, .013, speed=8, grit=.55)
    # The on-camera lullaby is a short vocal effect.
    for offset, pitch in ((.24,294),(.65,262),(1.1,220),(1.62,196)):
        call(cue("beds", "lullaby", offset), .37, pitch, .015, (1,1.005,.985), 640)

    water(cue("mall", "fountain"), 2.2, .07)
    mix.ring(cue("mall", "elevator", .35), 880, .045, .62, .16, ratios=(1,2.01,2.76))
    for action in ("dive", "lost", "crawl_pit"):
        when = cue("pit", action, .20)
        taps(when, np.sort(mix.rng.uniform(0, 1.6, 28)), .068, 220, 3100)
        mix.wash(when, 1.75, 220, 2400, .043, attack=.08)

    def kart_pass(shot, center, pitch, gain, direction):
        # Approach and recession change pitch, level, and stereo position together.
        t = np.arange(round(shot.duration * SR)) / SR
        relative = t - center
        envelope = np.exp(-1.9 * relative**2)
        edge = np.clip(np.minimum(t, shot.duration-t) / .12, 0, 1)
        speed = pitch * (1 - .19 * np.tanh(relative * 4))
        phase = np.cumsum(speed) * 2*np.pi/SR
        motor = sum(np.sin(h * phase) / h**1.16 for h in range(1, 10))
        motor *= .81 + .19*np.sin(phase*.48)
        sound = (motor + .42*mix.noise(shot.duration, 85, 720)) * envelope * edge * gain
        pan = direction * .70 * np.tanh(relative * 1.8)
        start = round(shot.start/FPS*SR)
        mix.foley[start:start+len(sound)] += sound[:, None] * np.column_stack((1-pan, 1+pan))

    grid = shots["track", "grid"]
    hum(grid.start/FPS+.3, grid.duration-.3, 68, .021, speed=3, grit=.17)
    for action in ("drive", "corner", "steer", "shortcut", "throw", "splash", "finish"):
        shot = shots["track", action]
        center = .35 if action == "finish" else shot.duration*.44
        kart_pass(shot, center, 93, .047, 1)
        if action in {"drive", "corner", "throw", "finish"}:
            kart_pass(shot, center+(1 if action=="finish" else .53), 110, .039, 1)

    shortcut = shots["track", "shortcut"]
    impact = (1194-156-683)/844 * (shortcut.duration-1/FPS)
    when = cue("track", "shortcut", impact)
    taps(when, (0,.08,.19,.35,.5), .22, 67, 690)
    mix.wash(when, .29, 255, 1500, .070, attack=.008, power=2)
    mix.wash(cue("track", "throw", .92), .28, 380, 2100, .039, attack=.028)
    water(cue("track", "splash"), .9, .105)
    mix.cheers(cue("track", "podium", .07), 2.2)

    taps(cue("hall", "busy", 2.21), (0,.24), .12, 95, 1800)
    when = cue("hall", "trash", .71)
    mix.wash(when, .45, 450, 3300, .082, attack=.022)
    taps(when, (.2,.33,.65), .12, 110, 2700)
    start = film.lines["c07_mia2"]["t0"]-.6
    mix.score(start, film.lines["c07_n3"]["t1"],
              (72, 76, None, 74, 69, None, 67, 72))

    taps(cue("castle_day", "battle", .20), (.05,.34,.52,.94,1.26,1.49), .14, 135, 2200)
    mix.wash(cue("castle_day", "battle", .38), 1.6, 190, 2900, .041)
    when = cue("castle_night", "tape", .58)
    mix.wash(when, .42, 950, 6200, .14, attack=.018, power=.48)
    taps(when, (.05,.17,.26,.43), .065, 800, 5700)

    flight = shots["island_b", "prize"]
    mix.rotor(flight.start/FPS, flight.duration)
    mix.wash(cue("island_b", "prize", .99), .28, 420, 2300, .043, attack=.019)
    mix.cheers(cue("giveaway_beach", "winner"), shots["giveaway_beach", "winner"].duration)
    hum(cue("laundry_b", "cry"), 8.2, 48, .017, speed=3, grit=.39)
    mix.wash(cue("laundry_b", "cry"), 8.2, 90, 410, .035, attack=.6)
    hum(cue("night_script", "crawl"), 13, 58, .014, speed=1.8, grit=.038)

    mix.cheers(cue("run_maze", "crane"), 4.0)
    mix.cheers(cue("run_maze", "families"), 2.75)
    for action in ("rollers", "guide", "splash"):
        when = cue("run_maze", action, .16)
        mix.wash(when, 1.55, 49, 430, .14, attack=.39)
        taps(when, (.48,.86,1.14), .11, 55, 590)
    when = cue("run_maze", "gate", .33*shots["run_maze", "gate"].duration)
    mix.wash(when, .54, 49, 920, .28, attack=.018)
    taps(when, (.015,.082,.24), .16, 85, 1600)
    slime = shots["run_maze", "splash"]
    when = slime.start/FPS + slime.duration*.52
    mix.wash(when, .38, 70, 460, .16, attack=.009, power=2)
    water(when, min(1.36, slime.duration*.48), .16)

    throw = shots["final_tower", "throw"]
    when = throw.start/FPS + throw.duration*.31
    mix.wash(when, throw.duration*.37, 410, 2400, .049, attack=.05)
    # The catch lands at the end of the throw's arc.
    taps(throw.start/FPS + throw.duration*.68, (0,), .14, 180, 1300)
    call(cue("final_tower", "scream", 1.07), .46, 447, .070, (.93,1.09,1.15,1.04,.83), 1500)
    # Brief music from the set fader, stopped well before Leo's first word.
    fader = cue("final_tower", "sound", .23)
    for i, note in enumerate((57, 60, 64, 67, 72)):
        mix.ring(fader+i*.20, 440*2**((note-69)/12), .014+i*.0035, .34, .12,
                 ratios=(1, 2, 3))
    step_words = {word.lower().strip(".,!?"): start
                  for start, _, word in film.lines["c12_n1"]["words"]}
    for word, contact in (("one", .36), ("two", .47), ("three", .66)):
        taps(step_words[word]+contact, (0,), .086, 115, 1400)
    silence_start = film.lines["c12_n1"]["t1"]
    silence_end = film.lines["c12_leo1"]["t0"]
    quiet = slice(round(silence_start*SR), round(silence_end*SR))
    assert np.max(np.abs(mix.foley[quiet])) == 0
    print(f"Silence before Stop: {silence_end-silence_start:.3f} s")
    off = shots["final_tower", "off"]
    taps(off.start/FPS+max(.48, off.duration-1.04), (0,.025), .082, 330, 4400)

    park = cue("pond", "pond")
    for i, offset in enumerate((.3,.66,1.23,3.63,8.75,14.44)):
        call(park+offset, .17, 158+i*5, .039, (1.1, 1, .72), 910)
    for offset, pitch in ((2.36,2400),(2.66,2700),(9.9,2300),(11.1,2900),(16.6,2430),(21.4,2470)):
        call(park+offset, .16, pitch, .012, (.78,1.15,.93,.82), pitch)
    laugh = cue("pond", "laugh", .31)
    for i, offset in enumerate((0,.18,.36,.59,.83)):
        call(laugh+offset, .18, 275-i*9, .028, (.89,1.12,.89), 970)

    mix.write()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Mix the Pinewood voices, original underscore and synchronized synthesized foley."""
from pathlib import Path
import re
import subprocess
import sys
import wave
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'longform/ai-takeover/tools'))
from audio_lib import Mix, SR, bp, lp
import gcore as g

class MayorMix(Mix):
    def __init__(self, duration):
        self.N = round(duration * SR)
        self.rng = np.random.default_rng(124)
        self.L, self.R, self.WL, self.WR, self.vo = (np.zeros(self.N, dtype=np.float32) for _ in range(5))
        self.music = np.zeros((self.N, 2), dtype=np.float32)

    def render(self, out, music_gain=1):
        raw = ROOT / 'out/audio_premaster.wav'
        voice_gain = .78 / max(.01, abs(self.vo.max()), abs(self.vo.min()))
        with wave.open(str(raw), 'wb') as wav:
            wav.setparams((2, 2, SR, 0, 'NONE', 'not compressed'))
            for start in range(0, self.N, 8*SR):
                stop = min(self.N, start+8*SR)
                lead = max(0, start - 2*SR)
                voice = self.vo[lead:stop]*voice_gain
                duck = (1-.53*np.clip(lp(np.abs(voice), 3)*8, 0, 1))[start-lead:]
                voice = voice[start-lead:]
                stereo = self.music[start:stop]*music_gain
                stereo[:,0] += self.L[start:stop]
                stereo[:,1] += self.R[start:stop]
                for delay, weight in ((.027,.25),(.049,.12),(.103,.065)):
                    offset = round(delay*SR)
                    first = max(start, offset)
                    if first < stop:
                        stereo[first-start:,0] += self.WL[first-offset:stop-offset]*weight
                        stereo[first-start:,1] += self.WR[first-offset:stop-offset]*weight
                signal = np.tanh((voice[:,None] + stereo*duck[:,None])*1.08) * .94
                wav.writeframes((signal*32767).astype('<i2').tobytes())
        master(raw, out)


def master(raw, out):
    args = ['ffmpeg', '-hide_banner', '-nostats', '-threads', '1',
            '-filter_threads', '1', '-i', str(raw)]
    result = subprocess.run(args + ['-af', 'ebur128=peak=true', '-f', 'null', '-'],
                            check=True, capture_output=True, text=True)
    summary = result.stderr.rsplit('Summary:', 1)[1]
    loudness = float(re.search(r'I:\s+(-?[\d.]+) LUFS', summary)[1])
    peak = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summary)[1])
    gain = min(-14.1 - loudness, -1.7 - peak)
    subprocess.run(args + ['-v', 'error', '-y', '-af', f'volume={gain:.2f}dB',
                           '-ar', str(SR), out], check=True)
    print(f'Wrote {out} with {gain:+.2f} dB master gain')


mix = MayorMix(g.G['total'])
rng = np.random.default_rng(12)


def start(line):
    return g.LN[line]['t0']


def end(line):
    return g.LN[line]['t1']


def time(seconds):
    return np.arange(round(seconds * SR)) / SR


def fade(t, attack=.2, release=.45):
    return np.clip(np.minimum(t / attack, (t[-1] - t) / release), 0, 1)


def weather(a, b, kind, gain):
    for offset in np.arange(a, b, 5):
        t = time(min(5.4, b - offset))
        if not len(t):
            break
        noise = mix.noise(len(t))
        if kind == 'river':
            sound = .85 * bp(noise, 100, 1300) * (1 + .35*np.sin(2*np.pi*.65*t))
        else:
            sound = .64 * bp(noise, 1500, 6800) + .32 * lp(noise, 440)
        mix.place(offset, sound * fade(t), gain, -.12, .04)


def crowd(a, b, gain, cheer=False):
    for at in np.arange(a, b, .16 if cheer else .23):
        d = min(rng.uniform(.25, .66), b - at)
        t = time(d)
        f = rng.uniform(95, 295) * (1 + (.10 if cheer else -.07) * t / d)
        phase = 2*np.pi*np.cumsum(f) / SR
        voice = sum(np.sin(phase*k) / k**.70 for k in range(2, 9))
        murmurs = bp(voice, 380, 2600) + .25*bp(mix.noise(len(t)), 500, 2100)
        mix.place(at, murmurs*fade(t, .045, .13), gain*rng.uniform(.35, 1),
                  rng.uniform(-.7, .7), .26)


def bell(at):
    t = time(1.1)
    ring = sum(amp*np.sin(2*np.pi*freq*t)*np.exp(-decay*t)
               for freq, amp, decay in ((553,.68,3.2),(1116,.30,5.2),(1541,.24,8),(2128,.15,12)))
    striker = bp(mix.noise(len(t)), 1800, 8000) * np.exp(-t*150)
    mix.place(at, (ring + .22*striker) * np.minimum(1, t/.002), .105, -.14, .19)


def bag(at, pan):
    t = time(.29)
    fabric = bp(mix.noise(len(t)), 170, 1700) * fade(t, .026, .19)
    impact = np.sin(2*np.pi*83*t)*np.exp(-t*23)*np.minimum(1, t/.009)
    mix.place(at, fabric + .48*impact, .065, pan, .06)


def horn(at):
    t = time(.65)
    sound = sum(amp*np.sin(2*np.pi*f*t) for f,amp in ((246,1),(302,.78),(492,.2),(604,.23)))
    mix.place(at, sound*fade(t, .05, .12), .09, -.23, .10)


def main():
    for line in g.G['lines']:
        mix.voice(ROOT / 'vo16' / f"{line['id']}.wav", line['t0']*g.FPS)

    crowd(0, end('c01_n5'), .026)
    crowd(g.tw('c01_n1','You'), end('c01_n1')+.4, .055, True)
    spin_start = g.tw('c02_n2','spin')
    for at in np.arange(spin_start, g.tw('c02_n2','man'), .52):
        t = time(.22)
        sound = bp(mix.noise(len(t)), 460, 1450) + .34*np.sin(2*np.pi*(510*t+170*t*t))
        mix.place(at, sound*fade(t,.028,.11), .035, .19, .1)
    for at in np.arange(g.tw('c02_n7','bell'), g.tw('c02_n7','firemen'), .55):
        bell(at)
    weather(start('c04_n1'), end('c04_n1'), 'rain', .062)
    weather(g.tw('c07_n5','rain'), end('c07_n6')+.3, 'rain', .047)
    storm_start = start('c08_n1')
    storm_end = g.tw('c08_n16','stops')
    weather(storm_start, storm_end, 'rain', .081)
    weather(g.tw('c08_dad4','river'), end('c08_n16'), 'river', .078)
    crowd(storm_start, end('c08_n2'), .029)
    crowd(start('c08_n7'), end('c08_n7'), .063, True)
    for at in (g.tw('c08_n12','horn'), g.tw('c08_n12','horn') + .76):
        horn(at)
    for i, at in enumerate(np.arange(g.tw('c08_n13','passed'), end('c08_n14'), .49)):
        bag(at, .45*np.sin(i*.7))
    snap = g.tw('c08_n15','snaps')
    t = time(.40)
    mix.place(snap, bp(mix.noise(len(t)), 340, 3500)*np.exp(-t*14), .15, .22, .25)
    mix.thump(snap+.32, .125, 58)
    for beat in (start('c07_n6'), g.tw('c08_dad4','rising')):
        t = time(2.7)
        thunder = bp(mix.noise(len(t)), 29, 210)
        mix.place(beat, thunder*fade(t, .25, 1.6), .12, -.22, .10)
    at = g.tw('c09_n5', 'clapping')
    for delay in (0, .21, .43, .61):
        t = time(.10)
        slap = bp(mix.noise(len(t)), 440, 4100)*np.exp(-t*62)
        mix.place(at+delay, slap, .104, .16, .22)
    crowd(start('c10_n1'), g.tw('c10_n1','Grimsby'), .019)

    warm = [(50,57,64),(46,53,60),(53,60,65),(48,55,62)]
    sombre = [(45,52,60),(41,48,55),(48,55,62),(43,50,57)]
    chapter_starts = {}
    for line in g.G['lines']:
        chapter_starts.setdefault(line['ch'], line['t0'])
    chapter_starts['c01'] = 0
    bounds = list(chapter_starts.values()) + [g.G['total']-.75]
    for index, (a,b) in enumerate(zip(bounds,bounds[1:]), 1):
        if index == 8:
            b = min(b, g.tw('c08_n5','leaking'))
        subdued = 4 <= index <= 8
        mix.score(sombre if subdued else warm, bar=6.2 if subdued else 5.4,
                  gain=.012 if subdued else .018, start=a, end=b-.6, piano=index!=8)
    mix.render(str(ROOT / 'out/audio.wav'), music_gain=.80)


if __name__ == '__main__':
    if '--master-only' in sys.argv:
        master(ROOT / 'out/audio_premaster.wav', str(ROOT / 'out/audio.wav'))
    else:
        main()

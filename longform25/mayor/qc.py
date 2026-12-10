#!/usr/bin/env python3
"""Decode the full master and verify both streams, expected frame count and run time."""
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent / 'out'
VIDEO = ROOT / 'final.mp4'
expected = json.loads((ROOT / 'global.json').read_text())['total']
probe = subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-show_streams',
                        '-of', 'json', VIDEO], check=True, capture_output=True, text=True)
info = json.loads(probe.stdout)
video, = [s for s in info['streams'] if s['codec_type'] == 'video']
audio, = [s for s in info['streams'] if s['codec_type'] == 'audio']
if (video['width'], video['height'], video['r_frame_rate'], video['pix_fmt']) != (1920,1080,'30/1','yuv420p'):
    raise SystemExit('Unexpected video format')
if audio['channels'] != 2 or audio['sample_rate'] != '44100':
    raise SystemExit('Unexpected audio format')
frames = int(video['nb_frames'])
if abs(frames - int(expected*30)) > 1 or abs(float(info['format']['duration']) - expected) > .075:
    raise SystemExit('Master duration differs from narration timeline')
if abs(float(video['duration']) - float(audio['duration'])) > .075:
    raise SystemExit('Audio and video stream lengths differ')
subprocess.run(['ffmpeg', '-v', 'error', '-xerror', '-i', VIDEO,
                '-map', '0:v:0', '-map', '0:a:0', '-f', 'null', '-'], check=True)
analysis = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', VIDEO,
                           '-vf', 'blackdetect=d=0.2:pix_th=0.10', '-af',
                           'silencedetect=n=-50dB:d=1.5,ebur128=peak=true',
                           '-f', 'null', '-'], check=True, capture_output=True, text=True).stderr
findings = [line.strip() for line in analysis.splitlines()
            if 'black_start:' in line or 'silence_start:' in line or 'silence_end:' in line]
if any('black_start:' in line for line in findings):
    raise SystemExit('\n'.join(findings))
summary = analysis[analysis.rfind('Summary:'):]
print(f'QC passed full decode | 1920x1080, 30 fps, {frames} frames | {expected:.2f} s')
print('\n'.join(findings))
print(summary)

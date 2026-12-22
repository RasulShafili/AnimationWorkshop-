#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,r_frame_rate -of compact out/final.mp4 >out/d/probe.txt
ffmpeg -hide_banner -nostats -threads 2 -i out/final.mp4 -filter_threads 2 -vf 'blackframe=amount=98:threshold=24,freezedetect=n=-60dB:d=0.4' -af 'ebur128=peak=true:framelog=verbose' -f null - 2>out/d/master.log
cat out/d/probe.txt
grep -E 'freeze_(start|duration|end)|pblack:' out/d/master.log |head
tail -12 out/d/master.log

#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
ulimit -v 2500000
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
grep -q '58 shots, 5211 frames (stride 1), 0 hits' out/motionqa.txt
if grep -q "RENDER ERRORS" out/motionqa.txt; then exit 1; fi
python3 tools_c/fix4_rain.py >../../research/cx_cp4/rain.txt
test "$(grep -c ' OK$' ../../research/cx_cp4/rain.txt)" -eq 45
# Match Filmkit assemble settings and retain the actual limited AAC track from the approved master.
cd out
ffmpeg -v error -n -threads 2 -framerate 30 -i frames/%05d.jpg -i fix4_original.mp4 \
  -map 0:v:0 -map 1:a:0 -filter_threads 2 -vf format=yuv420p -c:v libx264 -threads 4 \
  -preset veryfast -crf 18 -c:a copy -movflags +faststart fix4_master.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames:format=duration -of compact fix4_master.mp4
for file in fix4_original.mp4 fix4_master.mp4; do
    ffprobe -v error -select_streams a -show_packets -show_data_hash sha256 -show_entries packet=pts,dts,duration,data_hash -of csv=p=0 "$file" > "$file.audio"
done
cmp fix4_original.mp4.audio fix4_master.mp4.audio
test "$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 fix4_master.mp4)" = 16994
ffmpeg -hide_banner -nostats -threads 2 -i fix4_master.mp4 -filter_threads 2 \
  -vf 'blackdetect=d=0.10:pix_th=0.10,freezedetect=n=-60dB:d=3' -af ebur128=peak=true:framelog=verbose -f null - 2>fix4qc.log
tail -14 fix4qc.log
if grep -E 'black_start|freeze_(start|end)' fix4qc.log; then exit 1; fi
ffmpeg -v error -y -threads 2 -i fix4_master.mp4 -filter_threads 2 -vf "select='not(mod(n,850))',scale=320:180,tile=5x4" -frames:v 1 -threads 1 -q:v 3 fix4_sheet.jpg
mv -f fix4_master.mp4 final.mp4
mv -f fix4_sheet.jpg final_sheet.jpg

#!/bin/bash
set -eu
cd "$(dirname "$0")/../out"
ulimit -v 2500000
grep -q '6 shots, .*0 hits' zoo_qa.log
if grep -q 'RENDER ERRORS' zoo_qa.log; then exit 1; fi
mkdir -p zoo_mux
cd zoo_mux
ff(){ nice -n 12 ffmpeg -nostdin -v error -y -filter_threads 1 -threads 1 "$@"; }
# The zoo sequence starts and ends on closed keyframes. Copy the other video packets.
ff -i ../final.mp4 -map 0:v -c copy -f segment -segment_frames 10284,10893 -reset_timestamps 1 part%d.mp4
ff -framerate 30 -start_number 10284 -i ../frames/%05d.jpg -frames:v 609 -vf format=yuv420p -c:v libx264 -threads 1 -preset veryfast -crf 18 zoo.mp4
printf "file 'part0.mp4'\nduration 342.800000\nfile 'zoo.mp4'\nduration 20.300000\nfile 'part2.mp4'\n" > list
ff -f concat -safe 0 -i list -i ../final.mp4 -map 0:v -map 1:a -c copy -movflags +faststart master.mp4
for f in ../final.mp4 master.mp4; do
  ffprobe -v error -select_streams a -show_packets -show_data_hash sha256 -show_entries packet=pts,dts,duration,data_hash -of csv=p=0 "$f" >"$(basename "$f").audio"
  ffprobe -v error -select_streams v -show_packets -show_entries packet=pts,dts,duration -of csv=p=0 "$f" |sort -n >"$(basename "$f").video"
done
cmp final.mp4.audio master.mp4.audio
cmp final.mp4.video master.mp4.video
ffprobe -v error -show_entries stream=nb_frames,duration:format=duration -of compact master.mp4
ff -i master.mp4 -map 0:a -af loudnorm=I=-14:TP=-1:print_format=json -loglevel info -nostats -f null - 2>loudness.log
grep input_ loudness.log
ff -i master.mp4 -vf "select='not(mod(n,850))',scale=320:180,tile=5x4" -frames:v 1 -threads 1 -q:v 3 sheet.jpg

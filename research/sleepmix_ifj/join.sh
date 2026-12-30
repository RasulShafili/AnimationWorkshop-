#!/bin/bash
cd /home/rasul/Desktop/Animations/research/sleepmix_ifj; O="$HOME/Desktop/YouTube_uzun_videolar/sleepmix_3h_ifjitsu/3 Hours of What If Videos to Fall Asleep To.mp4"
for i in $(seq -w 1 21); do echo "file 'seg/$i.wav'"; done > a.txt; for i in $(seq -w 1 21); do echo "file 'seg/$i.mp4'"; done > v.txt
[ $(ls seg/*.mp4.ok | wc -l) = 21 ] && [ $(ls seg/*.wav.ok | wc -l) = 21 ] || { echo "segments missing"; exit 1; }
need=$(du -sm seg/*.mp4 | awk '{s+=$1}END{print s+700}'); free=$(df -m --output=avail / | tail -1); echo "need $need MB, free $free MB"; [ $free -gt $need ] || { echo "no disk space"; exit 1; }
[ -f all.m4a.ok ] || { ffmpeg -nostdin -v error -y -f concat -i a.txt -c:a aac -b:a 192k all.m4a && touch all.m4a.ok; }
ffmpeg -nostdin -v error -y -f concat -i v.txt -i all.m4a -map 0:v -map 1:a -c copy -movflags +faststart "$O"
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration:format=duration,size -of csv=p=0 "$O"

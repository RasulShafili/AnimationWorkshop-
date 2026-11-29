#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/aura; mkdir -p vo16
declare -A TP=([c05_lily1]=0.88 [c13_lily2]=0.88 [c06_n3]=0.92 [c02_n2]=0.93)   # lines read too fast: [id]=atempo
for f in vo/c*.wav; do b=$(basename $f .wav); x=""; [ -n "${TP[$b]}" ] && x=",atempo=${TP[$b]}"
  ffmpeg -v error -y -i $f -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse$x" -ar 44100 -ac 1 -c:a pcm_s16le vo16/$b.wav
done; ls vo16 | wc -l

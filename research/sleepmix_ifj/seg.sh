#!/bin/bash
# one film -> seg/NN.wav (sleep-levelled) and seg/NN.mp4 (fades + 1 s black), equal length. usage: seg.sh NN path frames a|v
cd /home/rasul/Desktop/Animations/research/sleepmix_ifj; n="$1"; p="$2"; nf="$3"
read D FO AF T < <(python3 -c "d=$nf/30;print(d,d-.8,d-.4,d+1)")
if [ "$4" = a ]; then
[ -f seg/$n.wav.ok ] && exit
C="aresample=48000:async=1000:min_hard_comp=0.01:first_pts=0,atrim=0:$D,treble=g=-2.5:f=6500,acompressor=threshold=-24dB:ratio=3:attack=5:release=300:knee=6"
I=$(ffmpeg -nostdin -hide_banner -nostats -i "$p" -vn -af "$C,ebur128" -f null - 2>&1 | tail -12 | awk '/I:/{print $2;exit}')
G=$(python3 -c "print(-17-($I))")
ffmpeg -nostdin -v error -y -i "$p" -vn -af "$C,volume=${G}dB,alimiter=limit=0.45:attack=5:release=120:level=0,afade=t=in:d=0.4,afade=t=out:st=$AF:d=0.4,apad,atrim=0:$T" -c:a pcm_s16le -ar 48000 -ac 2 seg/$n.wav && touch seg/$n.wav.ok && echo "$n a I=$I"
else
[ -f seg/$n.mp4.ok ] || ffmpeg -nostdin -v error -y -threads 3 -i "$p" -an -vf "trim=end_frame=$nf,fade=t=in:d=0.5,fade=t=out:st=$FO:d=0.8,tpad=stop_duration=1:stop_mode=add:color=black,format=yuv420p" -r 30 -c:v libx264 -preset veryfast -crf 20 -g 60 -threads 5 -video_track_timescale 15360 seg/$n.mp4 && touch seg/$n.mp4.ok
echo "$n v $(date +%T)"
fi

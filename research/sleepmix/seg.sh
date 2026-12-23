#!/bin/bash
# one film -> seg/NN.mp4 (video, fades + 1 s black) and seg/NN.wav (sleep-levelled audio), equal length
cd /home/rasul/Desktop/Animations/research/sleepmix; n="$1"; p="$2"; nf="$3"
D=$(python3 -c "print($nf/30)"); FO=$(python3 -c "print($nf/30-0.8)"); AF=$(python3 -c "print($nf/30-0.6)"); T=$(python3 -c "print($nf/30+1)")
C="atrim=0:$D,aresample=48000,treble=g=-2.5:f=6500,acompressor=threshold=-24dB:ratio=3:attack=5:release=300:knee=6"
if [ "$4" = a ] && [ ! -f seg/$n.wav.ok ]; then
I=$(ffmpeg -nostdin -hide_banner -nostats -i "$p" -vn -af "$C,ebur128" -f null - 2>&1 | tail -12 | awk '/I:/{print $2;exit}')
G=$(python3 -c "print(-17-($I))")
ffmpeg -nostdin -v error -y -i "$p" -vn -af "$C,volume=${G}dB,alimiter=limit=0.45:attack=5:release=120:level=0,afade=t=in:d=0.4,afade=t=out:st=$AF:d=0.6,apad,atrim=0:$T" -c:a pcm_s16le -ar 48000 -ac 2 seg/$n.wav && touch seg/$n.wav.ok
fi
[ "$4" = a ] && exit
[ -f seg/$n.mp4.ok ] || ffmpeg -nostdin -v error -y -threads 4 -i "$p" -an -vf "fade=t=in:d=0.5,fade=t=out:st=$FO:d=0.8,tpad=stop_duration=1:stop_mode=add:color=black,format=yuv420p" -r 30 -c:v libx264 -preset veryfast -crf 17 -g 60 -threads 6 -video_track_timescale 15360 seg/$n.mp4 && touch seg/$n.mp4.ok
echo "$n done $(date +%T)"

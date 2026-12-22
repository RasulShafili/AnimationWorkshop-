#!/bin/bash
# full render (2 at a time), sound effects from the local CC0 library, encode, contact sheet
cd "$(dirname "$0")"; B=~/Applications/blender/blender; L=../sfx_library/loser
r(){ nice $B -b -P anim.py -- $1 > out/$1.log 2>&1; }
[ "$1" = audio ] || { (r tower; r rocket) & r gears & wait; }
f(){ ls $L/$1/*.mp3 | head -1; }
enc(){ n=$1; shift; ffmpeg -v error -y -framerate 24 -i out/$n/%04d.jpg "$@" -map 0:v -map "[a]" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -t 6 -movflags +faststart out/$n.mp4; }
rm -f out/*/t0*.jpg
T="$(f thump)"; IN=(); FX=""; MIX=""
for i in 0 1 2 3 4 5 6 7 8 9; do IN+=(-i "$T"); d=$(( (4 + i*11 + 9) * 1000 / 24 )); FX+="[$((i+1)):a]atrim=0:0.6,asetpts=PTS-STARTPTS,adelay=$d|$d,volume=0.8[t$i];"; MIX+="[t$i]"; done
enc tower "${IN[@]}" -i "$(f shimmer)" -i "$(f birds)" -filter_complex "${FX}[11:a]adelay=5000|5000,volume=.7[s];[12:a]volume=.25[b];${MIX}[s][b]amix=12:dropout_transition=1000,volume=12,apad,alimiter=limit=.8[a]"
enc gears -stream_loop -1 -i "$(f engine)" -i "$(f starter)" -filter_complex "[1:a]afade=in:st=0.4:d=1.2,volume=.35[e];[2:a]atrim=0:1.2,volume=.4[s];[e][s]amix=2:dropout_transition=1000,volume=2,apad,alimiter=limit=.8[a]"
enc rocket -stream_loop -1 -i "$(f waterfall)" -i "$(f whoosh)" -stream_loop -1 -i "$(f engine)" -filter_complex "[1:a]lowpass=f=700,volume='if(lt(t,.8),0,min(1,(t-.8)/.6)*max(.25,1-max(0,t-2.5)/4))*2.2':eval=frame[w];[2:a]adelay=1500|1500,volume=.7[o];[3:a]lowpass=f=300,afade=in:st=0.8:d=0.6,volume=.5[e];[w][o][e]amix=3:dropout_transition=1000,volume=3,apad,alimiter=limit=.8[a]"
for n in gears tower rocket; do echo "$n frames=$(ls out/$n/*.jpg | wc -l) $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/$n.mp4)s $(ffmpeg -hide_banner -i out/$n.mp4 -af volumedetect -f null - 2>&1 | grep -oE '(mean|max)_volume: [-0-9.]+' | tr '\n' ' ')"; grep -h 'Error' out/$n.log; done

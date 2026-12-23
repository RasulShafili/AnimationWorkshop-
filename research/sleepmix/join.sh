cd /home/rasul/Desktop/Animations/research/sleepmix; O="$HOME/Desktop/YouTube_uzun_videolar/sleepmix_2h/2 Hours of What If Videos to Fall Asleep To.mp4"
ffmpeg -nostdin -v error -y -f concat -i a.txt -c:a aac -b:a 192k all.m4a
until [ -f segs.done ]; do sleep 3; done
ls seg/*.mp4.ok | wc -l
ffmpeg -nostdin -v error -y -f concat -i v.txt -i all.m4a -map 0:v -map 1:a -c copy -movflags +faststart "$O"
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration:format=duration,size -of csv=p=0 "$O"

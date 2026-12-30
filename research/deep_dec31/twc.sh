cd ~/Desktop/Animations/research/deep_dec31; while read i; do [ -s twc/$i.mp4 ] || ffmpeg -nostdin -v error -t 125 -i "tw/$i.mp4" -vf scale=640:-2 -c:v libx264 -preset ultrafast -crf 26 -c:a aac "twc/$i.mp4"; done < twc/list.txt
sed 's#/small/\*.mp4#/twc/*.mp4#' measure_small.py > measure_twc.py; OPENBLAS_NUM_THREADS=2 nice ../../tools/whisper-venv/bin/python measure_twc.py 0 1; echo DONE

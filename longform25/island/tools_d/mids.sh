set -eu
mkdir -p out/d/mid
awk -F'[: ,]+' '/"start"/{s=$2}/"stop"/ {printf "file \047%s/out/frames/%05d.jpg\047\n",ENVIRON["PWD"],int((s+$2)/2)}' out/d/shots.json >out/d/mid.list
ffmpeg -y -v error -f concat -safe 0 -i out/d/mid.list -vf 'scale=640:360,tile=3x4' -vsync 0 -q:v 2 out/d/mid/%02d.jpg

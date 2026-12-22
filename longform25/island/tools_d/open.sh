set -eu
awk -F'[: ,]+' '/"start"/{s=$2}/"stop"/ && s<900 {printf "file \047%s/out/frames/%05d.jpg\047\n",ENVIRON["PWD"],int((s+$2)/2)}' out/d/shots.json >out/d/open.list
ffmpeg -y -v error -f concat -safe 0 -i out/d/open.list -vf 'scale=640:360,tile=2x3' -vsync 0 -q:v 2 out/d/open%d.jpg

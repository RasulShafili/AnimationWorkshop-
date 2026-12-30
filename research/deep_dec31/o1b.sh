export L=/home/rasul/Desktop/Animations/longform25
one(){ f=$1; p=$L/$f/out/recut/final.mp4; [ -f $p ] || p=$L/$f/out/final.mp4
 nice ffmpeg -v error -y -nostdin -t 130 -i $p -vf scale=480:-2 -r 12 -c:v libx264 -threads 2 -preset ultrafast -crf 28 -c:a aac -b:a 96k blind2/ours/$f.mp4
 nice ffmpeg -v error -y -nostdin -t 70 -i blind2/ours/$f.mp4 -vf "fps=1/2,scale=300:-2,tile=7x5" -frames:v 1 -q:v 4 blind2/ours/${f}_sheet.jpg; echo $f; }
export -f one
echo rankzero heavyhouse sayno nolook heavier sister giants midnight | tr ' ' '\n' | xargs -P2 -I{} bash -c 'one {}'; echo ALL

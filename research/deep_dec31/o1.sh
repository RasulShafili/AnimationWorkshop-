L=/home/rasul/Desktop/Animations/longform25
one(){ f=$1; p=$L/$f/out/recut/final.mp4; [ -f $p ] || p=$L/$f/out/final.mp4; [ -f $p ] || exit
 nice ffmpeg -v error -y -nostdin -t 70 -i $p -vf "fps=1/2,scale=300:-2,tile=7x5" -frames:v 1 -q:v 4 blind2/ours/${f}_sheet.jpg
 nice ffmpeg -v error -y -nostdin -t 130 -i $p -vf scale=640:-2 -c:v libx264 -preset ultrafast -crf 26 -c:a aac -b:a 96k blind2/ours/$f.mp4; echo $f; }
export -f one; export L
echo hidden lastplace nevermiss language loser youtuber rankzero heavyhouse sayno nolook heavier sister giants midnight | tr ' ' '\n' | xargs -P3 -I{} bash -c 'one {}'

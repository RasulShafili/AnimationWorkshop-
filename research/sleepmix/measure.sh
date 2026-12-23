k="$1"; p="$2"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$p")
v=$(ffprobe -v error -select_streams v -show_entries stream=profile,level,pix_fmt,color_space,color_range,time_base,has_b_frames,nb_frames,duration -of csv=p=0 "$p")
a=$(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 "$p")
l=$(ffmpeg -nostdin -hide_banner -nostats -i "$p" -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|LRA:|Peak:" | tr -s ' ' | tr '\n' ' ')
ffmpeg -v error -nostdin -y -ss 0.5 -i "$p" -frames:v 1 -vf scale=400:-1 fr_${k}_1.jpg
for x in 8 4 1; do s=$(python3 -c "print($d-$x)"); ffmpeg -v error -nostdin -y -ss $s -i "$p" -frames:v 1 -vf scale=400:-1 fr_${k}_e$x.jpg; done
echo "$k | $d | v $v | a $a | $l"

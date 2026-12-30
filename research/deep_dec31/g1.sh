# first 130 s of 44 small-channel films, one after another; stops at the first bot check
cd ~/Desktop/Animations/research/deep_dec31/small; T=$(mktemp -d)
for i in $(python3 -c "import json;L=json.load(open('../small_sample.json'));a=[l['id'] for l in L if l['kind']=='shit'];b=[l['id'] for l in L if l['kind']=='sflop'];print(' '.join(x for p in zip(a,b) for x in p))"); do
 [ -s $i.mp4 ] && continue
 timeout 170 yt-dlp -q --no-warnings --no-playlist -f "bv*[height<=360][vcodec^=avc1]+ba[ext=m4a]/18/b[height<=360]" --merge-output-format mp4 -o "$T/$i.%(ext)s" -- "$i" 2> $i.err
 grep -qiE "not a bot|429|captcha" $i.err && { echo "STOP bot check at $i"; exit 3; }
 [ -s $T/$i.mp4 ] && ffmpeg -v error -y -nostdin -i $T/$i.mp4 -t 130 -c:v libx264 -preset veryfast -crf 25 -c:a aac $i.mp4 && echo ok $i || echo "fail $i $(tail -1 $i.err | cut -c1-120)"
 rm -f $T/$i.mp4; sleep 2; done; echo DONE

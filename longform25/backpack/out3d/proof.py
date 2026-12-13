"""Local QA stills and IFN demo composition for backpack."""
import argparse
import io
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys

import cairo
from PIL import Image

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
sys.dont_write_bytecode = True
sys.path[:0] = [str(ROOT/'longform3d/hybrid/lib'),str(ROOT/'longform25/ifn'),str(OUT.parent)]

import acting
import autoqa
import bcast
import hybrid
import ifnlib as ifn


def cast(frame, x, y, scale, width, height, facing=1, fps=8, tagged=True):
    surface = ifn.surf(width,height)
    ctx = cairo.Context(surface)
    hs = 1.45*scale
    t = (frame-1)/fps
    yaw = .53
    blink = max(0,1-abs(t-1.65)*8)
    pose = acting._base(facing,yaw, emo='neutral', blink=blink,
                        reach={'l':(-.155,-.38),'r':(.153,-.58+.012*math.sin(t*2))},
                        look=(.45*facing,-.04))
    bcast.draw(ctx,'BEN',x,y,pose,scale=hs/bcast.HEIGHT['BEN'],tagged=tagged)
    buffer = io.BytesIO()
    surface.write_to_png(buffer)
    buffer.seek(0)
    return Image.open(buffer).convert('RGBA')


def stills():
    out = OUT/'stills'
    out.mkdir(exist_ok=True)
    archive = OUT/'previous_review'
    archive.mkdir(exist_ok=True)
    previous = archive/'stills'
    if not previous.exists():
        shutil.copytree(out,previous)
    for source in sorted((OUT/'review_plates').iterdir()):
        if 'demo' in source.name or source.name=='foreground_smoke':
            continue
        target = OUT/'scale_checks' if source.name.endswith('_scale_check') else out
        target.mkdir(exist_ok=True)
        for plate in sorted((source/'plate').glob('[0-9]*.png')):
            still = target/f'{source.name}_{plate.stem}.jpg'
            if still.exists() and still.stat().st_mtime >= plate.stat().st_mtime:
                continue
            with Image.open(plate) as image:
                hybrid.denoise_plate(image).save(still,quality=94)


def demo(room):
    source = OUT/'review_plates'/f'{room}_demo'
    meta = json.loads((source/'marks.json').read_text())
    width,height = meta['res']
    mark = 'pier_3' if room=='bridge' else 'rug_back'
    frames = [int(p.stem) for p in sorted((source/'plate').glob('[0-9]*.png'))]
    if len(frames)!=len(meta['frames']):
        raise RuntimeError(f'{room}: {len(frames)} of {len(meta["frames"])} plates')
    for frame in frames:
        point = meta['frames'][str(frame)][mark]
        x,y,scale = (point[key] for key in ('x','y','scale'))
        if not (.27*scale < x < width-.27*scale and 1.49*scale < y < height-3):
            raise AssertionError(f'{room} frame {frame}: cast clipped at {(x,y,scale)}')
    cleaned = source/'clean_plate'
    cleaned.mkdir(exist_ok=True)
    for frame in frames:
        name = f'{frame:04d}.png'
        clean = cleaned/name
        if not clean.exists():
            hybrid.denoise_plate(Image.open(source/'plate'/name)).save(clean)
    hybrid.composite(cleaned, source/'fg' if (source/'fg').exists() else None,
                     source/'marks.json',lambda f,x,y,s:cast(f,x,y,s,width,height,fps=meta['fps'],
                                                       tagged=room=='bridge'),
                     out=source/'comp',mark=mark,res=(width,height),frame_numbers=frames)
    path = OUT/f'demo_{room}.mp4'
    archive = OUT/'previous_review'
    archive.mkdir(exist_ok=True)
    if path.exists() and not (archive/path.name).exists():
        shutil.copy2(path,archive/path.name)
    pending = path.with_name(f'pending_{path.name}')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(meta['fps']),
                    '-start_number','1','-i',str(source/'comp'/'%04d.png'),
                    '-vf','fps=24','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',
                    '-threads','2','-movflags','+faststart',str(pending)],check=True)
    pending.replace(path)


def pose_check():
    autoqa.watch(ifn)
    sheet = Image.new('RGB',(800,540),'#d9ded9')
    faults = []
    for i,d in enumerate((-1,1)):
        for frame in range(1,33):
            autoqa.begin(f'{d}/{frame}',size=(400,540))
            image = cast(frame,200,502,290,400,540,d)
            faults.extend(item for item in autoqa.end() if item[0] in ('HANDS_LOW','ELBOW'))
            if frame==12:
                sheet.paste(image,(i*400,0),image)
    sheet.save(OUT/'pose_check.jpg',quality=93)
    print('HANDS_LOW and ELBOW:', faults)
    if faults:
        raise AssertionError(faults)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['stills','bedroom','bridge','pose'])
    mode = parser.parse_args().mode
    if mode=='stills':
        stills()
    elif mode=='pose':
        pose_check()
    else:
        demo(mode)

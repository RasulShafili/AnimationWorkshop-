"""Camera recipes for the backpack proof and Colab plates."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
PROFILES = {
    'bedroom': ((1.12,-3.96,4.39),(-.2,.38,3.79),(.00,-3.60,4.28),(-.14,.47,3.77)),
    'kitchen': ((1.38,-3.97,1.55),(-.10,.87,.91),(-.91,-3.66,1.63),(.04,.88,.92)),
    'bathroom': ((7.15,-3.83,1.71),(5.59,.66,.82),(5.00,-3.51,1.60),(5.64,.64,.78)),
    'garage': ((-4.4,-3.93,1.59),(-5.8,.40,.91),(-6.73,-3.55,1.41),(-5.76,.50,.85)),
    'bridge': ((-7.59,-3.17,5.91),(-1.9,-.37,5.05),(-6.89,-2.64,6.05),(-1.55,-.30,5.08)),
}
WIDE = ((-13,19,10.8),(0,1.4,3.56),(-15,-16,10.0),(0,1.2,3.8))
AERIAL = ((-7.8,11.1,12.6),(3.4,2.6,4.4),(12,16,14),(2.3,2.6,3.72))


def config(room, variant, tod, output, *, proof=None, qa_profile=None):
    start,target,end,target_end = qa_profile or PROFILES[room]
    options = dict(set=room,variant=variant,tod=tod,out=str(output),frames=120,
                   fps=30,res=[1920,1080],lens=30)
    if proof == 'stills':
        options.update(frames=4,res=[960,540],samples=10,ao=False,shadow_jitter=False)
    elif proof == 'demo':
        options.update(frames=32,fps=8,res=[960,540],samples=6,ao=False,shadow_jitter=False)
    end_frame = options['frames']
    options['camera_keys'] = [[1,start,target],[end_frame,end,target_end]]
    if room=='bridge' and proof=='demo':
        options['camera_keys'] = [[1,[-8.3,-3.1,5.95],[.1,1.2,5.42]],
                                  [end_frame,[-7.4,-2.28,6.30],[.45,1.58,5.42]]]
    if room=='bridge' and proof=='stills':
        options['camera_keys'] = [[1,*WIDE[:2]],[2,*WIDE[2:]],
                                  [3,*AERIAL[:2]],[4,[11.6,11.4,8.6],[3.5,4.15,4.75]]]
        options['focus'] = [1.0,0,4.6]
        options['out'] = str(OUT/'review_plates'/Path(output).name)
    if room=='bedroom' and variant=='broken' and proof=='stills':
        options['camera_keys'] = [[1,start,target],[2,end,target_end],
                                  [3,[1.03,-2.2,5.04],[0,.55,2.86]],
                                  [4,[-.88,-1.82,5.05],[0,.80,2.83]]]
    if room=='bathroom' and proof=='stills':
        options['camera_keys'] = [[1,start,target],[3,end,target_end],
                                  [4,[5.73,-1.12,.96],[5.72,-.43,.10]]]
        options['focus'] = [5.72,-.47,.10]
    return options


def write(name, data):
    path = OUT/'review_configs'/name
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data,indent=2)+'\n')


def main():
    for room,variants in (('bedroom',('normal','broken')),('kitchen',('normal','broken')),
                          ('bathroom',('normal',)),('garage',('normal',)),
                          ('bridge',('normal','hanging','fallen'))):
        for variant in variants:
            for tod in ('day','night'):
                name = f'{room}_{variant}_{tod}'
                data = config(room,variant,tod,OUT/'review_plates'/name,proof='stills')
                if name in ('bedroom_normal_day','bridge_hanging_day'):
                    data['shadow_jitter'] = True
                write(name+'.json',data)
    for room, variant in (('bedroom','normal'),('bridge','hanging')):
        write(f'{room}_demo.json',config(room,variant,'day',OUT/'review_plates'/f'{room}_demo',proof='demo'))
    for room, variant in (('bedroom','normal'),('kitchen','normal'),('bathroom','normal'),
                          ('garage','normal'),('bridge','hanging')):
        name = f'{room}_scale_check'
        data = config(room,variant,'day',OUT/'review_plates'/name,proof='stills')
        data.update(scale_markers=True,frame_numbers=[1])
        if room=='bridge':
            data['camera_keys'] = [[1,*PROFILES[room][:2]],[4,*PROFILES[room][2:]]]
        write(name+'.json',data)
    for name,room,variant,tod in (
        ('c01_hook','bridge','hanging','day'),('c02_bedroom','bedroom','normal','day'),
        ('c02_scale','bathroom','normal','day'),('c09_floor','bedroom','broken','night'),
        ('c09_table','kitchen','broken','night'),('c10_garage','garage','normal','night'),
        ('c11_bridge','bridge','hanging','day'),('c12_splash','bridge','fallen','day'),
        ('c13_scale','bathroom','normal','day')):
        qa_profile = None
        if name=='c01_hook':
            qa_profile = (*WIDE[:2],(-11.7,17.5,10.25),(1.4,1.6,3.86))
        if name=='c12_splash':
            qa_profile = (*AERIAL[:2],(-7.9,14.3,14.6),(3.4,3.5,3.1))
        if room=='bathroom':
            qa_profile = ((5.50,-1.30,1.01),(5.72,-.45,.10),(5.78,-1.06,.89),(5.72,-.46,.10))
        data = config(room,variant,tod,'/content/drive/MyDrive/colab3d/longform3d/hybrid/out/backpack/'+name,
                      qa_profile=qa_profile)
        if room=='bathroom':
            data['focus'] = [5.72,-.47,.10]
            data['scale_value'] = 10 if name=='c02_scale' else 0
        if name=='c12_splash':
            data['focus'] = [4.05,7.45,2.7]
        if name=='c01_hook':
            data['focus'] = [3.3,4.4,4.8]
        write('colab_'+name+'.json',data)
    fg = config('bedroom','normal','day',OUT/'review_plates'/'foreground_smoke')
    fg.update(res=[960,540],samples=12,frame_numbers=[1],
              foreground=['bed frame','mattress','quilt','pillow'])
    write('foreground_smoke.json',fg)


if __name__=='__main__':
    main()

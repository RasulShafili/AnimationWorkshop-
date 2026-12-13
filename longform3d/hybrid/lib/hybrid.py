"""Render Blender plates and composite projected IFN cast layers."""
import argparse
import json
import math
import os
from pathlib import Path
import sys

LIB = Path(__file__).resolve().parent
sys.dont_write_bytecode = True


def atomic_json(path, data):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(data, separators=(',', ':')))
    temp.replace(path)


def camera_pose(keys, frame):
    """Piecewise linear motion in world metres. Keys are (frame, eye, aim)."""
    for first, second in zip(keys, keys[1:]):
        if frame <= second[0]:
            weight = (frame-first[0])/(second[0]-first[0])
            return [(1-weight)*a+weight*b for p,q in zip(first[1:],second[1:])
                    for a,b in zip(p,q)]
    return [*keys[-1][1], *keys[-1][2]]


def shot(set, variant, tod, camera_keys, frames, fps=30, res=(1920,1080), *,
         out, focus='hero', foreground=(), lens=32, aperture=2.2, samples=48,
         frame_numbers=None, scale_markers=False, ao=True, shadow_jitter=True, animate=None, set_factory=None, frame_marks=None, **set_options):
    """Run inside Blender. Render full scenery and optional occluder RGBA."""
    sys.path[:0] = [str(LIB), str(LIB.parents[1])]
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    import lib3d as L
    from mathutils import Vector
    from set_tools import box
    import sets_bridge
    import sets_home

    if tod not in ('day','night') or not 28 <= lens <= 35 or aperture <= 0:
        raise ValueError('Use day/night, 28–35 mm lens and positive f-stop')
    keys = camera_keys
    if (len(keys)<2 or keys[0][0]!=1 or keys[-1][0]<frames
            or any(b[0]<=a[0] or a[1]==b[1] for a,b in zip(keys,keys[1:]))):
        raise ValueError('Provide moving eye keys with ascending frames covering the shot')
    out = Path(out)
    for directory in ('plate','fg') if foreground else ('plate',):
        (out/directory).mkdir(parents=True,exist_ok=True)
    L.fresh()
    scene = bpy.context.scene
    scene['toon'] = 1
    if set_factory:
        marks = set_factory(set,variant,tod,**set_options)
    elif set=='bridge':
        marks = sets_bridge.build(variant,tod,**set_options)
    else:
        marks = sets_home.build(set,variant,tod,**set_options)
    if scale_markers:
        for name,height,color in (('hero',1.45,'c48169'),('adult',1.75,'768d78')):
            x,y,z = marks[name]
            box(f'{height} m height rod',(.038,.038,height),(x,y,z+height/2),color,.005)
            for dz in (.0,height):
                box('height marker crossbar',(.20,.032,.023),(x,y,z+max(.012,dz-.012)),color,.004)
    for light in bpy.data.lights:
        if hasattr(light, 'use_shadow_jitter'):
            light.use_shadow_jitter = shadow_jitter
    L.setup('final',res=res,samples=samples,frames=(1,frames))
    scene.eevee.taa_render_samples = samples
    scene.render.fps = fps
    scene.view_settings.view_transform = 'Standard'
    scene.view_settings.look = 'None'
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    if hasattr(scene.eevee,'use_gtao'):
        scene.eevee.use_gtao = ao
    # Eevee Next uses screen-traced fast GI for ambient occlusion.
    if hasattr(scene.eevee,'use_fast_gi'):
        scene.eevee.use_raytracing = ao
        scene.eevee.use_fast_gi = ao
        scene.eevee.fast_gi_method = 'AMBIENT_OCCLUSION_ONLY'
        scene.eevee.fast_gi_distance = .75
        scene.eevee.fast_gi_quality = .25
        scene.eevee.ray_tracing_options.resolution_scale = '4'
    camera = L.camera('Hybrid camera', keys[0][1], keys[0][2], lens=lens)
    camera.constraints.clear()
    camera.data.sensor_fit = 'HORIZONTAL'
    camera.data.sensor_width = 36
    camera.data.clip_end = 240
    camera.data.dof.use_dof = True
    camera.data.dof.aperture_fstop = aperture
    scene.camera = camera
    holdout_layer = None
    if foreground:
        meshes = [o for o in scene.objects if o.type in ('MESH','CURVE','FONT')]
        matches = [o for o in meshes if any(o.name.startswith(p) for p in foreground)]
        if not matches:
            raise ValueError('No objects match foreground prefixes')
        holdouts = bpy.data.collections.new('Background holdouts')
        scene.collection.children.link(holdouts)
        for obj in meshes:
            if obj not in matches:
                for collection in tuple(obj.users_collection):
                    collection.objects.unlink(obj)
                holdouts.objects.link(obj)
        holdout_layer = scene.view_layers.new('Occluder RGBA')
        holdout_layer.layer_collection.children[holdouts.name].holdout = True
    plate_layer = scene.view_layers[0]
    width,height = res
    points = {k:Vector(v) for k,v in marks.items()}
    focus_point = points[focus]+Vector((0,0,.72)) if isinstance(focus,str) else Vector(focus)
    all_frames = {}
    cameras = {}
    for f in range(1,frames+1):
        eye_x,eye_y,eye_z,aim_x,aim_y,aim_z = camera_pose(keys,f)
        scene.frame_set(f)
        if animate:
            animate(scene, (f-1)/max(1, frames-1))
        camera.location = (eye_x,eye_y,eye_z)
        forward = (Vector((aim_x,aim_y,aim_z))-camera.location).normalized()
        camera.rotation_euler = forward.to_track_quat('-Z','Y').to_euler()
        camera.data.dof.focus_distance = max(.10,(focus_point-camera.location).dot(forward))
        bpy.context.view_layer.update()

        def project(point):
            view = world_to_camera_view(scene,camera,point)
            return view.x*width, (1-view.y)*height, view.z

        frame = {}
        positions = dict(points)
        if frame_marks:
            positions.update(frame_marks(scene))
        for name,point in positions.items():
            x,y,depth = project(point)
            horizontal = camera.matrix_world.to_3x3().col[0]
            metre = project(point+horizontal)[0]-x
            focus_distance = camera.data.dof.focus_distance
            focal = lens/1000
            blur = metre*focal*abs(depth-focus_distance)/(aperture*max(.01,focus_distance-focal))
            floor = [project(point+Vector((a,b,0)))[:2] for a,b in
                     ((-.26,0),(.26,0),(0,-.16),(0,.16))]
            frame[name] = dict(x=x,y=y,scale=metre,z=depth,blur=min(24,blur),floor=floor,world=tuple(point))
        all_frames[str(f)] = frame
        axes = camera.matrix_world.to_3x3().col
        cameras[str(f)] = dict(eye=tuple(camera.location), right=tuple(axes[0]),
                               up=tuple(axes[1]), forward=tuple(forward),
                               focal=width*lens/36, focus=camera.data.dof.focus_distance)

    metadata = dict(res=list(res),fps=fps,world_marks=marks,frames=all_frames,cameras=cameras)
    atomic_json(out/'marks.json',metadata)
    selected = sorted(range(1,frames+1) if frame_numbers is None else frame_numbers)
    if os.environ.get('ONLY_FRAMES'):
        low,high = map(int,os.environ['ONLY_FRAMES'].split('-'))
        selected = [f for f in selected if low<=f<=high]
    print('JOB_ENGINE',scene.render.engine,1,frames,flush=True)

    def write(layer, path, alpha):
        if path.exists() and path.stat().st_size:
            return
        path.unlink(missing_ok=True)
        pending = path.with_name('pending_'+path.name)
        scene.render.film_transparent = alpha
        scene.render.image_settings.color_mode = 'RGBA' if alpha else 'RGB'
        scene.render.filepath = str(pending)
        for view_layer in scene.view_layers:
            view_layer.use = view_layer == layer
        bpy.ops.render.render(layer=layer.name,write_still=True)
        pending.replace(path)

    for f in selected:
        values = camera_pose(keys,f)
        scene.frame_set(f)
        if animate:
            animate(scene, (f-1)/max(1, frames-1))
        camera.location = values[:3]
        forward = (Vector(values[3:])-camera.location).normalized()
        camera.rotation_euler = forward.to_track_quat('-Z','Y').to_euler()
        camera.data.dof.focus_distance = max(.10,(focus_point-camera.location).dot(forward))
        for directory, layer, alpha in [('plate',plate_layer,False),('fg',holdout_layer,True)]:
            if layer is not None:
                write(layer,out/directory/f'{f:04d}.png',alpha)
    return metadata


def denoise_plate(image):
    """Suppress isolated hotspots and average EEVEE noise along surface colours."""
    import numpy as np
    from PIL import Image, ImageFilter

    image = image.convert('RGB')
    rgb = np.asarray(image,dtype=np.float32)
    median = np.asarray(image.filter(ImageFilter.MedianFilter(3)),dtype=np.float32)
    outlier = np.max(np.abs(rgb-median),axis=-1)
    rgb = np.where((outlier > 23)[...,None], (rgb+median)*.5, rgb)
    gray = rgb @ np.array([.25,.5,.25],dtype=np.float32)
    w = 2
    height,width = gray.shape
    padded = np.pad(rgb,((w,w),(w,w),(0,0)),mode='edge')
    luminance = np.pad(gray,w,mode='edge')
    weighted = np.zeros_like(rgb)
    total = np.zeros_like(gray)
    for dy in range(-w,w+1):
        for dx in range(-w,w+1):
            patch = np.s_[w+dy:w+dy+height,w+dx:w+dx+width]
            delta = luminance[patch]-gray
            weight = np.exp(-(dx*dx+dy*dy)/4.8-delta*delta/1740.0)
            weighted += padded[patch]*weight[...,None]
            total += weight
    return Image.fromarray(np.clip(weighted/total[...,None],0,255).astype('uint8'))


def composite(plate, fg, marks_json, draw_cast, *, out, mark='hero',
              frame_numbers=None, res=(1920,1080), finish=True, denoise=False):
    """draw_cast(frame, x, y, pixels_per_metre) returns a full-frame RGBA PIL image.

    A mapping of mark names to callbacks draws multiple cast members in depth order.
    Callback coordinates, including scale, are given at the output resolution.
    """
    import numpy as np
    from PIL import Image, ImageFilter

    metadata = json.loads(Path(marks_json).read_text())
    out = Path(out)
    out.mkdir(parents=True,exist_ok=True)
    callbacks = draw_cast if isinstance(draw_cast,dict) else {mark:draw_cast}
    width,height = res
    sx,sy = width/metadata['res'][0],height/metadata['res'][1]
    if abs(sx-sy)>1e-6:
        raise ValueError('Use the same aspect ratio for plates and composite')
    frames = (map(int,metadata['frames']) if frame_numbers is None else frame_numbers)
    if finish:
        gy,gx = np.ogrid[-1:1:complex(height),-1:1:complex(width)]
        vignette = (1-.105*np.clip((gx*gx+gy*gy-.17)/1.83,0,1))[...,None]
    for f in frames:
        name = f'{f:04d}.png'
        with Image.open(Path(plate)/name) as source:
            background = denoise_plate(source) if denoise else source
            image = background.convert('RGBA').resize(res,Image.Resampling.LANCZOS)
        marks = metadata['frames'][str(f)]
        for key,callback in sorted(callbacks.items(),key=lambda item:-marks[item[0]]['z']):
            p = marks[key]
            if p['z']<=0:
                continue
            x,y,scale = p['x']*sx,p['y']*sy,p['scale']*sx
            pts = np.asarray(p['floor'])*[sx,sy]
            axis = np.column_stack(((pts[1]-pts[0])*.5,(pts[3]-pts[2])*.5))
            if abs(np.linalg.det(axis))>.001:
                radius = np.abs(axis).sum(axis=1)*1.3
                x0,y0 = np.maximum(0,np.floor([x,y]-radius)).astype(int)
                x1,y1 = np.minimum([width,height],np.ceil([x,y]+radius)).astype(int)
                if x1>x0 and y1>y0:
                    yy,xx = np.mgrid[y0:y1,x0:x1]
                    uv = np.linalg.inv(axis) @ np.array([xx.ravel()-x,yy.ravel()-y])
                    opacity = (42*np.maximum(0,1-(uv*uv).sum(axis=0))**1.6).reshape(xx.shape)
                    shadow = Image.new('RGBA',(x1-x0,y1-y0),(25,24,31))
                    shadow.putalpha(Image.fromarray(opacity.astype('uint8')))
                    image.alpha_composite(shadow,(x0,y0))
            cast = callback(f,x,y,scale)
            if cast.mode!='RGBA' or cast.size!=res:
                raise ValueError('Cast callback must return a full output-sized RGBA image')
            blur = p['blur']*sx/3
            if blur>.22:
                bands = [b.filter(ImageFilter.GaussianBlur(blur)) for b in cast.convert('RGBa').split()]
                cast = Image.merge('RGBa',bands).convert('RGBA')
            image.alpha_composite(cast)
        if fg is not None:
            image.alpha_composite(Image.open(Path(fg)/name).convert('RGBA').resize(res,Image.Resampling.LANCZOS))
        image = image.convert('RGB')
        if finish:
            grain = np.random.default_rng(f).normal(0,.78,(height,width,1))
            image = Image.fromarray(np.clip(np.asarray(image)*vignette+grain,0,255).astype('uint8'))
        target = out/name
        pending = out/('pending_'+name)
        image.save(pending)
        pending.replace(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config',type=Path)
    parser.add_argument('--out',type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else None)
    config = json.loads(args.config.read_text())
    if args.out:
        config['out'] = args.out
    shot(**config)


if __name__=='__main__':
    main()

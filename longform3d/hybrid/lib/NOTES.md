# IFN hybrid set library

Use Blender 4.5 LTS for the plate and Python with Pillow and NumPy for the composite. The Blender side uses `longform3d/lib3d.py` and `longform3d/sets3d.py`. No scene files or external assets are needed. Coordinates and prop dimensions are in metres, Z is up, and indoor cameras look in from −Y.

| Set | Variants | Named marks |
| --- | --- | --- |
| `bedroom` | `normal`, `broken` | `hero`, `adult`, `rug_back`, `desk_seat` |
| `kitchen` | `normal`, `broken` | `hero`, `adult`, `table_seat` |
| `bathroom` | `normal` | `hero`, `adult`, `scale` |
| `garage` | `normal` | `hero`, `adult`, `mat_seat` |
| `bridge` | `normal`, `hanging`, `fallen` | `hero`, `adult`, `pier_1` through `pier_4`, `crowd`, and `bumper_seat` when hanging |

Each set accepts `day` and `night`. The bedroom stands 2.85 m above the kitchen. Either set builds both stacked rooms and exports both prefixed mark groups, such as `bedroom_hero`. The `broken` state opens the same slab over Grandpa’s broken table. Bathroom options are `scale_value` and `scale_max` in lb. Supply a positive maximum and choose a range suitable for the shot. The `hanging` bridge accepts `tilt` from 0 to 20 degrees nose down, with 19 as the default. Use the low end for the settled rear-bumper pose. The rear axle bears on the deck while the chassis contacts the broken lip. `bumper_seat` follows the rear bumper in world space. The `fallen` splash is a single impact state intended for a cut or a short crane shot. Each band over the deck follows the axis of its corresponding stone pier.

## Plate

Run an authored JSON recipe from the workspace root.

```sh
blender -b --python-exit-code 1 -P longform3d/hybrid/lib/hybrid.py -- \
  longform25/backpack/out3d/review_configs/colab_c02_bedroom.json --out /path/to/shot
```

Or import and call `shot` from a Blender Python script.

```python
from hybrid import shot

shot(
    "bedroom", "normal", "day",
    [(1, (1.12, -3.96, 4.39), (-.2, .38, 3.79)),
     (120, (0, -3.60, 4.28), (-.14, .47, 3.77))],
    120, fps=30, res=(1920, 1080), out="bedroom_plate",
    focus="hero", lens=30, aperture=2.2,
)
```

Camera keys give the frame, eye and aim. A dolly changes eye-to-target distance, a truck offsets both eye and aim, a crane changes eye Z and an orbit follows several eye keys around the subject. Keys are linearly interpolated. Choose enough orbit keys to keep the desired distance. Aim and focus are independent. A focus mark uses a point 0.72 m above it, or pass an explicit `(x, y, z)` point for an insert. The lens range is 28–35 mm. Full-resolution renders default to 48 EEVEE samples with the Standard transform, soft shadow jitter, AO and a finite aperture. Use `frame_numbers=[1, 40, 80, 120]` for sparse stills. You can turn off AO and shadow jitter and lower `res` and `samples` for a lightweight check.

`plate/0001.png` and `marks.json` share a one-based frame index. Each mark has screen `x` and `y` in top-left pixels, projected `scale` in px/m, camera depth `z` in metres, blur diameter in pixels and four projected floor points for a contact ellipse. `world_marks` contains the original coordinates. Per-frame marks also carry their world coordinates, and `cameras` stores each camera basis, focal length in pixels and focus distance in metres. Blender-side callers can pass `animate(scene, progress)` and `frame_marks(scene)` to attach marks to animated props. `foreground=["railing", "rail stanchion"]` renders matching object name prefixes in `fg/0001.png`. All other meshes act as holdouts in this pass so parts of the foreground hidden by the set stay hidden. Use prefixes that select scenery intended to occlude the cast at the chosen mark throughout the shot. Use a new output directory when changing a recipe because existing PNGs are reused.

## Composite

```python
from hybrid import composite

composite(
    "bedroom_plate/plate", None, "bedroom_plate/marks.json",
    draw_cast, out="bedroom_composite", denoise=True,
)
```

`draw_cast(frame, x, y, scale)` returns a full-output-sized straight-alpha Pillow RGBA image. Pass the callback or a dictionary of callbacks keyed by mark. Default output is 1920×1080. Multiply 1.45 m or 1.75 m by `scale` when drawing the kid or the adult. For a seated rig, treat the screen coordinates as the seat contact and offset the rig’s own origin accordingly. The optional edge-aware plate denoiser reduces isolated highlights and sampling noise before the compositor draws the contact shadow, blurs the cast using the same focus distance and aperture as the plate, applies optional foreground RGBA, then adds a light vignette and grain. Camera movement comes from Blender and the cast callback receives the matching projection each frame. Ground motion can be authored by updating world marks and reprojecting them each frame before composition.

## Backpack handoff

`longform25/backpack/out3d/colab_upload.txt` maps local source files to Drive. `JOBS_backpack.txt` contains the job lines for the existing notebook. Only the Blender plate and mark projection run in Colab. Download each shot’s output into the film’s 3D folder and composite with the film’s IFN cast. The local proof uses the Backpack film’s Ben and canvas backpack through the existing IFN character rig. The bedroom uses the `rug_back` mark and the bridge uses `pier_3`. Scale rods appear only in the separate `scale_checks/` proof stills.

For a 7 GB local machine, use 960×540 proof recipes and open one Blender process per recipe. The runner locks the batch and waits for each Blender process to close before starting the next. For example, from the workspace root:

```sh
BLENDER_BIN=/path/to/blender bash longform25/backpack/out3d/render_review.sh bedroom_normal_day bridge_hanging_day
python3 longform25/backpack/out3d/proof.py stills
```

The `review_configs/` recipes render into `review_plates/`. The proof script denoises plates when preparing JPEGs and MP4s. For the motion checks, render `bedroom_demo` and `bridge_demo` with the same runner, then run `proof.py bedroom` and `proof.py bridge`. The demo recipes produce 32 plate samples over four seconds. Encoding at 24 fps holds each source sample for three video frames.

# Motion references

Source is `refs_watch/ifnation/hd_eLr.mp4`. Each folder contains a short consecutive sequence taken at the source's nominal 30 fps and scaled to 960×540. Frame numbers below are 1-based within each folder. Seek times are approximate. The upper row of each comparison shows the demo, and the lower row shows source frames sampled across the named window. Comparisons are cropped independently and are for pose and timing review.

| Folder | Seek (seconds) | Frames | What the frames show |
|---|---:|---:|---|
| walk | 108.34 | 25 | Follow camera. Alternating scissor and opposite arm swing. The reference study measured a 7-frame step, a 14-frame stride, and roughly 2 px of torso bob at 1080p. The torso remains near x=416 in the 960px sequence. |
| run | 105.57 | 26 | Wide track group. Feet and knees alternate within the pack, but the feet are too small or occluded to infer an individual profile run cycle or flight time. |
| sit_down | 144.16 | 42 | Hero approaches the sofa, settles at x≈442 by frame 31, and descends late in the window. The standing-to-seated change is visible around frames 36–42. |
| stand_up | 145.48 | 35 | Full front. Feet stay at the sofa as the torso starts rising at about frame 15. The main rise occupies about 7–9 frames, followed by a head turn. |
| pick_up | 225.49 | 38 | Bent reach toward the music stand followed by a closer shot with the violin already in hand. The hoodie centroid moves from about (426, 266) to (451, 276) over the first 17 frames as the body tilts. The shot change hides the full lift path. |
| put_down | 257.32 | 32 | The small basket moves downward with the arm. Lowering is visible around frames 13–16, followed by a low hold and a cut at frame 26. The next shot reframes and occludes the prop. |
| hand_off | 228.07 | 43 | Cut to a wide shot at frame 8 with the violin already extended. The receiver closes the gap and the transfer reads around frames 14–16. The receiver then draws the violin inward. |
| turn | 146.22 | 23 | The eyes move from the middle of the head toward screen left between approximately frames 4 and 8, and the head holds. This shows a head turn while the hoodie stays facing the camera. |
| jump | 1057.12 | 41 | Arms up by about frame 9, fast ascent around frames 10–20, reframing near the apex and a low arms-out pose at frame 24. By approximately frame 33 the shoulders and arms have settled. The study measured a 210 px rise in about 9 frames and about 10 recovery frames. |
| hug | 257.72 | 45 | Side embrace. The wider shot with the characters in contact starts around frame 14. The cut conceals most of the approach and the railing obscures the lower arms. |
| cry_shake | 1092.18 | 29 | Seated crier. Blue-white tears and open mouth dominate, with small changes in the shoulder contour. Camera drift and arm movement contribute to the purple-mask displacement. |
| wave | 1063.12 | 32 | Crowd raises and swings arms asynchronously. Props and moving neighbors occlude individual cycles. |
| point | 255.45 | 32 | Porch reach develops roughly halfway into the window, ending in a downward extension. The railing obscures part of the arm. |
| laugh_bounce | 12.16 | 25 | School crowd, with hands near the belly on several laughing characters. The motion study estimates a 3–4-frame bob. |

`frame_measurements.csv` records a color-mask centroid, pixel count and 3rd/97th percentile extent on each frame in a fixed subject region. Coordinates are in the extracted 960×540 frame. Mask extents can include sleeves, nearby clothing, and set colors. They are screen-space measurements and include camera motion. Abrupt whole-frame changes appear in `mean_rgb_change`. Centroids should only be compared within a single camera view.

Extraction command shape, with the time, frame count and folder from the table:

```sh
ffmpeg -v error -y -threads 2 -ss TIME -i refs_watch/ifnation/hd_eLr.mp4 -frames:v COUNT -vf scale=960:540 -threads 1 -q:v 2 'longform25/ifn/v3/ref/MOTION/%03d.jpg'
```

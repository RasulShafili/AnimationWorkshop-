---
name: colab-render
description: Colab T4 render path for longform3d (EEVEE) — Drive folder colab3d, notebook render3d.ipynb, owner only clicks Run all
metadata:
  type: project
---
2026-12-12: local EEVEE 3D toon render = ~5.2 s/frame at 720p (Intel iGPU) → 8-min film ≈ 17 h. Built Colab path:
Drive `MyDrive/colab3d/` holds a longform3d/ copy (lib3d, sets3d, stick3d, colab/run_job2.py, scene folders incl. vo/*.t.wav) + JOBS.txt (one "scene.py args" per line) + render3d.ipynb — ALWAYS the link https://colab.research.google.com/drive/1ELZ-OFkkBKVdAKS_e7BPvb3bvp1Q0b3E (overwrite it with rclone copyto, ID stays).
RESULT 2026-12-12: T4 EEVEE = 0.51 s/frame (10x local), cookie 240 frames in 2 min + ~2 min setup; colab output matched current lib3d look.
Gotchas: Blender EGL picks Mesa llvmpipe (150 s/frame) unless 10_nvidia.json + __EGL_VENDOR_LIBRARY_FILENAMES (libEGL_nvidia is in /usr/lib64-nvidia); upload every file the scene reads (vo wavs); killed runs leave 0-byte placeholder jpgs → notebook now deletes them; Blender python errors still exit rc=0.
Transfer: rclone remote `gdrive:` (~/.local/bin/rclone, owner authorised 2026-12-12) — rclone copy up/down. Make sources: longform3d/colab/make_nb.py. Owner is non-technical, Turkish Colab UI ("Tümünü çalıştır"); systemd-inhibit sleep during renders.
**Why:** 8-min 3D film was ~17 h locally, ~1.5–2 h on Colab. **How to apply:** upload scene + JOBS.txt via rclone, owner clicks Tümünü çalıştır, poll status.txt with rclone cat, download frames, check for 0-byte files. Related: [[toon3d-blender-pipeline]]

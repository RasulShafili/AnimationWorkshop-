---
name: disk-space
description: Disk was 97 % full on 2026-12-24; each film leaves 4-6 GB of work frames, delete them after upload with the owner's OK
metadata:
  type: project
---
On 2026-12-24 the disk (233 GB) had 7 GB free. With the owner's OK the work frames (`longform25/<film>/out/frames`) of loser, ninjavalley, island, hidden, nevermiss, heavyhouse, copypower (folder learnall) and rankzero, the rankzero test render in pipeline/out/t, and the npm and pip caches were deleted: 49 GB free. final.mp4, audio, code, packages stayed.
**Why:** one film = 16,000-25,000 pictures = 4-6 GB; the owner asked why it fills up, and wants skills and video quality untouched.
**How to apply:** after a film is public, name its out/frames folder and ask the owner before deleting (check that the package mp4 plays first). Next candidates: lastplace, nolook, then sayno, heavier, midnight once public; research/sleepmix/seg (4.7 GB) once the 2 h compilation is uploaded. Never touch: tools/, Chrome profiles, Codex/Claude session folders. Steam/Outlast (12 GB) and android-toolchain (3.8 GB) are the owner's choice. To change a film after that, run `fk <film> render` again.

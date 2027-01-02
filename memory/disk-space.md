---
name: disk-space
description: Disk nearly full again on 2026-12-30 (4 GB free); each film leaves 4-6 GB of work frames, delete them after upload with the owner's OK
metadata:
  type: project
---
On 2026-12-24 the disk (233 GB) had 7 GB free. With the owner's OK the work frames (`longform25/<film>/out/frames`) of loser, ninjavalley, island, hidden, nevermiss, heavyhouse, copypower (folder learnall) and rankzero, the rankzero test render in pipeline/out/t, and the npm and pip caches were deleted: 49 GB free. final.mp4, audio, code, packages stayed.
**Why:** one film = 16,000-25,000 pictures = 4-6 GB; the owner asked why it fills up, and wants skills and video quality untouched.
**How to apply:** after a film is public, name its out/frames folder and ask the owner before deleting (check that the package mp4 plays first). Next candidates: lastplace, nolook, then sayno, heavier, midnight once public; research/sleepmix/seg (4.7 GB) once the 2 h compilation is uploaded. Never touch: tools/, Chrome profiles, Codex/Claude session folders. Steam/Outlast (12 GB) and android-toolchain (3.8 GB) are the owner's choice. To change a film after that, run `fk <film> render` again.

**2026-12-29 cleanup:** free space 4.7 → 24 GB. Owner's rule: delete leftovers of films already PUBLIC, keep everything of films not yet public (scheduled counts as not public).
- Re-cut films hold the same frames twice as hardlinks: `out/frames` AND `out/recut/frames`. Space is freed only when both are deleted.
- Deletable after publishing: both frames folders, `out/segments`. Keep `vo/`, scripts, final mp4.
- 2026-12-30 04:15: 0.6 GB left in the night, so the frames + segments of sister (public) were deleted under this rule: about 4-5 GB free. Before a render check `df -h /home` (one film needs about 5 GB).
- Still there: frames of tensec, wrongkid, weakest, lend, believe (3-5 GB each), midnight (12-30 22:00), giants, lunchchef, gullrock, healer, drawn.
- Claude Desktop app was tried and removed the same day (owner works in the terminal, 7 GB RAM).
- 2027-01-01 16:30: gullrock frames + segments deleted (owner asked), film and code kept.
- 2027-01-01 19:50: lunchchef frames + segments deleted (public since 18:00), film and code kept.

- 2027-01-02 00:20: scared frames + segments deleted (public since 1 Jan 23:00, package file checked), film and code kept.
- 2027-01-02 15:15: bodyguard frames + segments deleted (owner's yes), film and code kept, 12 GB free.
